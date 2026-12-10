#!/usr/bin/env python3
"""Cria, retoma ou reabre a rodada de validação de uma funcionalidade nova do GCPro.

Uso (a partir da raiz do repositório):
    # triagem (qa-triagem-legado): cria a rodada com a triagem.md
    python .claude/skills/qa-funcionalidade-nova/scripts/iniciar_validacao.py --card 3101 --funcionalidade "Aprovação de pedido"
    # triagem confirmada como MISTA ou NOVA: cria o relatorio.md na mesma rodada
    python .claude/skills/qa-funcionalidade-nova/scripts/iniciar_validacao.py --card 3101 --funcionalidade "Aprovação de pedido" --relatorio
    # complementar a última rodada encerrada (print que faltou, decisão que chegou depois)
    python .claude/skills/qa-funcionalidade-nova/scripts/iniciar_validacao.py --card 3101 --funcionalidade "Aprovação de pedido" --reabrir

A rodada fica em validacoes/<card>-<funcionalidade>/r<N>-<data>-<testador>/, com triagem.md, relatorio.md (depois da
triagem) e prints/. Imprime um JSON com os caminhos e o contexto a ler antes de começar.

Reteste (o card voltou do dev): a rodada nova copia a triagem da anterior (ela vale enquanto o card não mudar) e, se
a anterior foi confirmada como MISTA ou NOVA, já cria o relatorio.md com os cenários dela para reconferir — Homolog e
Evidência vazios, Status NÃO VERIFICADO e o status antigo na coluna "Antes" (é ela que mostra a regressão) —, a tabela
"Rodada anterior" com cada FAL e DIV de lá, as CONF aceitas e os PAD.

Só usa a biblioteca padrão: cada pessoa do time roda sem instalar nada.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata
from datetime import date
from pathlib import Path

DIR_SKILL = Path(__file__).resolve().parent.parent
RAIZ = DIR_SKILL.parents[2]
MODELO_RELATORIO = DIR_SKILL / "assets" / "modelo-relatorio.md"
MODELO_TRIAGEM = RAIZ / ".claude" / "skills" / "qa-triagem-legado" / "assets" / "modelo-triagem.md"
PREFIXOS = ("FAL", "DIV", "CONF", "PAD", "OBS", "CEN")


def slug(texto):
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-zA-Z0-9]+", "-", texto).strip("-").lower()


def git(*args):
    # O git devolve UTF-8; sem encoding explícito o Python no Windows lê como cp1252 e corrompe acentos.
    try:
        resultado = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, encoding="utf-8",
                                   errors="replace", check=True)
        return resultado.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def achar_qa_gcpro():
    for candidato in (os.environ.get("QA_GCPRO_DIR"), RAIZ.parent / "qa-gcpro"):
        if candidato and (Path(candidato) / "padroes-legado").is_dir():
            return Path(candidato).resolve()
    return None


def campo_tabela(texto, chave):
    achado = re.search(rf"^\|\s*{re.escape(chave)}\s*\|\s*(.*?)\s*\|\s*$", texto, re.MULTILINE)
    return achado.group(1) if achado else ""


def trocar_campo(texto, chave, valor):
    return re.sub(rf"^(\|\s*{re.escape(chave)}\s*\|\s*).*?(\s*\|\s*)$", lambda m: f"{m.group(1)}{valor}{m.group(2)}",
                  texto, count=1, flags=re.MULTILINE)


def ler(arquivo):
    try:
        return arquivo.read_text(encoding="utf-8")
    except OSError:
        return ""


def numero_rodada(pasta):
    achado = re.match(r"r(\d+)-", pasta.name)
    return int(achado.group(1)) if achado else 0


def descrever_rodada(pasta):
    """Situação da rodada: a do relatorio.md, ou a da triagem.md enquanto o relatório não existe."""
    relatorio, triagem = pasta / "relatorio.md", pasta / "triagem.md"
    texto_rel, texto_tri = ler(relatorio), ler(triagem)
    if not texto_rel and not texto_tri:
        return None
    info = {
        "pasta": str(pasta),
        "triagem": str(triagem) if texto_tri else None,
        "relatorio": str(relatorio) if texto_rel else None,
        "classificacao": campo_tabela(texto_tri, "Classificação") or None,
        "triagem_status": campo_tabela(texto_tri, "Status") or None,
    }
    if texto_rel:
        info["status"] = campo_tabela(texto_rel, "Status")
        info["resultado"] = campo_tabela(texto_rel, "Resultado")
    else:
        situacao = (info["triagem_status"] or "").upper()
        info["status"] = "ENCERRADA" if situacao.startswith("ENCAMINHADA") else "EM ANDAMENTO"
        info["resultado"] = "ENCAMINHADA AO QA-GCPRO" if situacao.startswith("ENCAMINHADA") else "EM TRIAGEM"
    return info


def listar_rodadas(pasta_card):
    if not pasta_card.is_dir():
        return []
    pastas = sorted((p for p in pasta_card.iterdir() if p.is_dir()), key=lambda p: (numero_rodada(p), p.name))
    return [r for r in (descrever_rodada(p) for p in pastas) if r]


def sem_comentarios(texto):
    return re.sub(r"<!--.*?-->", "", texto, flags=re.DOTALL)


def celulas(linha):
    # "\|" é barra dentro do texto da célula, não separador.
    return [c.strip() for c in re.split(r"(?<!\\)\|", linha.strip())[1:-1]]


def ler_rodada_anterior(relatorio, numero):
    """Linhas da tabela de reteste, os maiores números já usados, as CONF aceitas e os PAD da rodada anterior.

    Os itens antigos aparecem como "r1 FAL-03": o prefixo da rodada distingue a linha da tabela de um item desta
    rodada (o conferir_relatorio.py segue a convenção). A CONF aceita vem inteira, com o mesmo número: a decisão
    não se pergunta de novo enquanto a diferença for a mesma. A CONF que ficou pendente também vem inteira, com o
    mesmo número, para ser perguntada de novo (REAPRESENTADA na tabela). O PAD também vem inteiro.
    """
    conteudo = sem_comentarios(ler(Path(relatorio)))
    linhas, maior, aceitas, pads = [], {p: 0 for p in PREFIXOS}, [], []
    for bloco in re.split(r"^### ", conteudo, flags=re.MULTILINE)[1:]:
        titulo = bloco.splitlines()[0].strip()
        achado = re.match(r"(FAL|DIV|CONF|PAD|OBS)-(\d+)", titulo)
        if not achado:
            continue
        tipo = achado.group(1)
        maior[tipo] = max(maior[tipo], int(achado.group(2)))
        corpo = re.split(r"^## ", bloco, flags=re.MULTILINE)[0].rstrip()
        if tipo in ("FAL", "DIV"):
            severidade = re.search(r"^- \*\*Severidade:\*\*\s*(.+)$", bloco, re.MULTILINE)
            rotulo = f"r{numero} {titulo}" + (f" ({severidade.group(1).strip()})" if severidade else "")
            linhas.append(f"| {rotulo} | A PREENCHER | |")
        elif tipo == "PAD":
            pads.append(f"### {corpo}\n- **Registrado na:** r{numero} — confira se o desvio continua nesta rodada.")
        elif tipo == "CONF":
            if re.search(r"^- \*\*Decisão:\*\*\s*PENDENTE\s*$", bloco, re.MULTILINE):
                linhas.append(f"| r{numero} {titulo} (a confirmar, ficou pendente) | A PREENCHER | |")
                aceitas.append(f"### {corpo}\n- **Reapresentada da:** r{numero} — ficou pendente; pergunte de novo.")
            elif re.search(r"^- \*\*Decisão:\*\*\s*ACEITO\b", bloco, re.MULTILINE):
                aceitas.append(f"### {corpo}\n- **Decidida na:** r{numero} — vale nesta rodada enquanto a "
                               "diferença for a mesma.")
    # Números citados só na tabela "Rodada anterior" (itens corrigidos lá) também contam: a numeração não recomeça.
    for tipo, antigo in re.findall(r"^\|\s*r\d+\s+(FAL|DIV|CONF|PAD)-(\d+)", conteudo, flags=re.MULTILINE):
        maior[tipo] = max(maior[tipo], int(antigo))
    for antigo in re.findall(r"^\|\s*CEN-(\d+)\s*\|", conteudo, flags=re.MULTILINE):
        maior["CEN"] = max(maior["CEN"], int(antigo))
    return linhas, maior, aceitas, pads


def secao_rodada_anterior(pasta_anterior, linhas):
    if not pasta_anterior:
        return ""
    nome = Path(pasta_anterior).name
    if not linhas:
        linhas = ["| (a rodada anterior não registrou falha, divergência nem pendência) | — | |"]
    return (
        "\n## Rodada anterior\n\n"
        f"Reteste de [`{nome}`](../{nome}/relatorio.md). Cada falha e divergência de lá é conferida nesta rodada.\n\n"
        "<!-- Situação de FAL e DIV: CORRIGIDA · PERSISTE (FAL-NN | DIV-NN) · PARCIAL (FAL-NN | DIV-NN) ·\n"
        "     ACEITA (CONF-NN) · PADRONIZAÇÃO (PAD-NN) · NÃO VERIFICADA. O que persiste mantém o número.\n"
        "     A confirmar que ficou pendente: REAPRESENTADA (CONF-NN), com o mesmo número.\n"
        "     Evidência: os prints desta rodada que provam (P01, P03). Comentário curto depois de \" — \". -->\n\n"
        "| Item anterior | Situação nesta rodada | Evidência |\n"
        "|---|---|---|\n" + "\n".join(linhas) + "\n"
    )


def cenarios_anteriores(relatorio, numero):
    """Os cenários da rodada anterior prontos para reconferir: Homolog e Evidência vazios, Status NÃO VERIFICADO e
    o status antigo na coluna "Antes" ("FALHA (FAL-02)" vira "FALHA (r1 FAL-02)")."""
    conteudo = sem_comentarios(ler(Path(relatorio)))
    secao = re.search(r"^## Cenários\s*$(.*?)(?=^## )", conteudo, re.MULTILINE | re.DOTALL)
    if not secao:
        return ""
    saida, cabecalho = [], None
    for linha in secao.group(1).splitlines():
        if not linha.strip().startswith("|"):
            cabecalho = None if linha.strip() else cabecalho
            if linha.strip().startswith("### "):
                saida += ["", linha.strip()]
            continue
        partes = celulas(linha)
        if all(re.fullmatch(r":?-{3,}:?", c) for c in partes):
            continue
        if cabecalho is None:
            cabecalho = partes
            if cabecalho and cabecalho[-1] == "Status":
                saida += ["", "| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |",
                          "|---|---|---|---|---|---|---|---|"]
            continue
        if cabecalho[-1] != "Status" or len(partes) != len(cabecalho):
            continue
        valor = dict(zip(cabecalho, partes))
        antes = re.sub(r"\b((?:FAL|DIV|CONF|PAD)-\d+)", rf"r{numero} \1", valor.get("Status", ""))
        saida.append(f"| {valor.get('ID', '')} | {valor.get('Cenário', '')} | {valor.get('Fonte', '')} | "
                     f"{valor.get('Esperado', '')} | | | {antes} | NÃO VERIFICADO |")
    return "\n".join(saida).strip() + "\n" if saida else ""


def preencher(modelo, valores):
    texto = modelo.read_text(encoding="utf-8")
    for chave, valor in valores.items():
        texto = texto.replace("{{" + chave + "}}", valor)
    return texto


def criar_relatorio(pasta, rodada, args, testador_nome, anterior):
    """relatorio.md da rodada, a partir do modelo; em reteste, com o que vem da rodada anterior."""
    triagem = ler(pasta / "triagem.md")
    correlacao = campo_tabela(triagem, "Classificação") or "A PREENCHER"
    hoje = date.today().isoformat()
    rel_anterior = anterior["relatorio"] if anterior else None
    numero_anterior = numero_rodada(Path(anterior["pasta"])) if anterior else 0
    linhas, maior, aceitas, pads = (ler_rodada_anterior(rel_anterior, numero_anterior) if rel_anterior
                                    else ([], {p: 0 for p in PREFIXOS}, [], []))
    legado = args.legado or ("não se aplica (sem par na legado)" if correlacao.upper().startswith("NOVA")
                             else "não informado")
    texto = preencher(MODELO_RELATORIO, {
        "card": args.card_num,
        "funcionalidade": args.funcionalidade,
        "tela": args.tela or campo_tabela(triagem, "Tela") or args.funcionalidade,
        "correlacao": correlacao,
        "testador": testador_nome,
        "data": hoje,
        "rodada": f"r{rodada}" + (f" (anterior: `{Path(anterior['pasta']).relative_to(RAIZ).as_posix()}`)"
                                  if anterior else ""),
        "homolog": args.homolog or "https://homolog.gcpro.com.br/",
        "legado": legado,
        "secao_rodada_anterior": secao_rodada_anterior(anterior["pasta"] if rel_anterior else None, linhas),
        "cenarios": cenarios_anteriores(rel_anterior, numero_anterior) if rel_anterior else "",
    })
    if aceitas:
        texto = texto.replace("Nada a confirmar.", "\n\n".join(aceitas), 1)
    if pads:
        texto = texto.replace("Nada para o card de padronização.", "\n\n".join(pads), 1)
    (pasta / "relatorio.md").write_text(texto, encoding="utf-8")
    return {
        "proximo_cen": f"CEN-{maior['CEN'] + 1:02d}",
        "proxima_fal": f"FAL-{maior['FAL'] + 1:02d}",
        "proxima_div": f"DIV-{maior['DIV'] + 1:02d}",
        "proxima_conf": f"CONF-{maior['CONF'] + 1:02d}",
        "proximo_pad": f"PAD-{maior['PAD'] + 1:02d}",
        "proxima_obs": f"OBS-{maior['OBS'] + 1:02d}",
        "confs_copiadas": [re.match(r"### (CONF-\d+)", c).group(1) for c in aceitas],
        "pads_copiados": [re.match(r"### (PAD-\d+)", c).group(1) for c in pads],
    }


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--card", required=True, help="Número do card (ex.: 3101)")
    parser.add_argument("--funcionalidade", required=True, help='Nome curto da funcionalidade (ex.: "Aprovação de pedido")')
    parser.add_argument("--tela", default="", help="Tela onde a funcionalidade fica, se o nome dela for outro")
    parser.add_argument("--homolog", default="", help="URL da homolog (padrão: https://homolog.gcpro.com.br/)")
    parser.add_argument("--legado", default="", help="URL ou tela da legado, quando há par")
    parser.add_argument("--testador", default="", help="Sobrescreve o nome vindo do git config user.name")
    parser.add_argument("--relatorio", action="store_true", help="Triagem confirmada (MISTA ou NOVA): cria o relatorio.md")
    parser.add_argument("--nova", action="store_true", help="Abre uma rodada nova mesmo havendo uma em andamento")
    parser.add_argument("--reabrir", action="store_true", help="Reabre a sua última rodada encerrada, para complementar")
    args = parser.parse_args()

    args.card_num = re.sub(r"\D", "", args.card) or slug(args.card)
    nome_slug = slug(args.funcionalidade)
    if not nome_slug:
        parser.error("nome da funcionalidade vazio depois da normalização")

    testador_nome = (args.testador or git("config", "user.name") or os.environ.get("USERNAME")
                     or os.environ.get("USER") or "testador")
    testador = slug(testador_nome) or "testador"
    dir_validacoes = RAIZ / "validacoes"
    pasta_card = dir_validacoes / f"{args.card_num}-{nome_slug}"
    rodadas = listar_rodadas(pasta_card)
    do_testador = re.compile(rf"-{re.escape(testador)}(-\d+)?$")
    qa_gcpro = achar_qa_gcpro()
    catalogo = RAIZ / "conhecimento" / "funcionalidades" / f"{nome_slug}.md"

    contexto = {
        "card": args.card_num,
        "funcionalidade": args.funcionalidade,
        "funcionalidade_slug": nome_slug,
        "testador": testador,
        "testador_nome": testador_nome,
        "conhecimento_geral": str(RAIZ / "conhecimento" / "_geral.md"),
        "achados_conhecidos": str(RAIZ / "conhecimento" / "achados-conhecidos.md"),
        "catalogo": str(catalogo) if catalogo.is_file() else None,
        "catalogo_a_criar": None if catalogo.is_file() else str(catalogo),
        "modelos_de_teste": str(RAIZ / "modelos-de-teste"),
        "qa_gcpro": str(qa_gcpro) if qa_gcpro else None,
        "qa_gcpro_geral": str(qa_gcpro / "padroes-legado" / "_geral.md") if qa_gcpro else None,
        "qa_gcpro_padronizacao": str(qa_gcpro / "padroes-legado" / "padronizacao.md") if qa_gcpro else None,
        "outros_nomes_do_card": sorted(str(p) for p in dir_validacoes.glob(f"{args.card_num}-*")
                                       if p.is_dir() and p != pasta_card) if dir_validacoes.is_dir() else [],
    }

    def responder(acao, rodada_info, numero, extra=None):
        pasta = Path(rodada_info["pasta"])
        print(json.dumps({
            "acao": acao,
            "pasta": str(pasta),
            "triagem": str(pasta / "triagem.md"),
            "relatorio": str(pasta / "relatorio.md") if (pasta / "relatorio.md").is_file() else None,
            "prints": str(pasta / "prints"),
            "rodada": numero,
            "rodadas_anteriores": [r for r in rodadas if r["pasta"] != str(pasta)],
            **(extra or {}),
            **contexto,
        }, ensure_ascii=False, indent=2))

    if args.reabrir:
        if not rodadas or not do_testador.search(Path(rodadas[-1]["pasta"]).name):
            parser.error("a última rodada deste card não é sua (ou não existe); não há o que reabrir")
        alvo = Path(rodadas[-1]["pasta"])
        arquivo = alvo / ("relatorio.md" if (alvo / "relatorio.md").is_file() else "triagem.md")
        texto = trocar_campo(ler(arquivo), "Status",
                             "EM ANDAMENTO" if arquivo.name == "relatorio.md" else "EM TRIAGEM")
        texto = texto.rstrip("\n") + f"\n- {date.today().isoformat()} — reaberta por {testador_nome} para complementar.\n"
        arquivo.write_text(texto, encoding="utf-8")
        rodadas[-1] = descrever_rodada(alvo)
        responder("reaberta", rodadas[-1], numero_rodada(alvo))
        return

    em_andamento = [r for r in rodadas if r.get("status", "").upper().startswith("EM ANDAMENTO")
                    and do_testador.search(Path(r["pasta"]).name)]
    if em_andamento and not args.nova:
        atual = em_andamento[-1]
        pasta = Path(atual["pasta"])
        if args.relatorio and not (pasta / "relatorio.md").is_file():
            triagem = ler(pasta / "triagem.md")
            classificacao = campo_tabela(triagem, "Classificação").upper()
            if not classificacao.startswith(("MISTA", "NOVA")):
                parser.error(f'a triagem de {pasta.name} não está confirmada como MISTA ou NOVA '
                             f'(Classificação: "{classificacao or "vazia"}"): termine a triagem antes')
            anterior = next((r for r in reversed(rodadas) if r["relatorio"] and r["pasta"] != str(pasta)), None)
            extra = criar_relatorio(pasta, numero_rodada(pasta), args, testador_nome, anterior)
            responder("relatorio_criado", descrever_rodada(pasta), numero_rodada(pasta), extra)
            return
        responder("retomada", atual, numero_rodada(pasta))
        return

    hoje = date.today().isoformat()
    rodada = (numero_rodada(Path(rodadas[-1]["pasta"])) if rodadas else 0) + 1
    pasta = pasta_card / f"r{rodada}-{hoje}-{testador}"
    sufixo = 2
    while pasta.exists():
        pasta = pasta_card / f"r{rodada}-{hoje}-{testador}-{sufixo}"
        sufixo += 1
    (pasta / "prints").mkdir(parents=True)

    # A triagem vale entre rodadas enquanto o card não mudar: no reteste ela vem copiada da última rodada que a tem.
    triagem_anterior = next((r for r in reversed(rodadas) if r["triagem"]), None)
    rodada_txt = f"r{rodada}"
    if triagem_anterior:
        texto = ler(Path(triagem_anterior["triagem"]))
        for chave, valor in (("Testador", testador_nome), ("Data", hoje), ("Rodada", rodada_txt)):
            texto = trocar_campo(texto, chave, valor)
        texto = texto.rstrip("\n") + (f"\n- {hoje} — copiada da {Path(triagem_anterior['pasta']).name} para a "
                                      f"{rodada_txt}: rever só se o card mudou (critério novo, escopo do dev).\n")
    else:
        texto = preencher(MODELO_TRIAGEM, {
            "card": args.card_num, "funcionalidade": args.funcionalidade,
            "tela": args.tela or args.funcionalidade, "testador": testador_nome, "data": hoje, "rodada": rodada_txt,
        })
    (pasta / "triagem.md").write_text(texto, encoding="utf-8")

    extra = {"triagem_copiada_de": triagem_anterior["pasta"] if triagem_anterior else None}
    classificacao = campo_tabela(texto, "Classificação").upper()
    confirmada = campo_tabela(texto, "Status").upper().startswith("CONFIRMADA")
    if (args.relatorio or triagem_anterior) and confirmada and classificacao.startswith(("MISTA", "NOVA")):
        anterior = next((r for r in reversed(rodadas) if r["relatorio"]), None)
        extra.update(criar_relatorio(pasta, rodada, args, testador_nome, anterior))
        extra["prints_rodada_anterior"] = (sorted(p.name for p in (Path(anterior["pasta"]) / "prints").glob("*"))
                                           if anterior else [])
    elif args.relatorio:
        extra["aviso"] = "triagem nova: confirme a classificação (MISTA ou NOVA) antes de criar o relatório"
    responder("criada", descrever_rodada(pasta), rodada, extra)


if __name__ == "__main__":
    main()
