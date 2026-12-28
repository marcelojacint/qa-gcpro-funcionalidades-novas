#!/usr/bin/env python3
"""Confere a consistência do relatório de uma funcionalidade nova antes de encerrar.

Uso:
    python .claude/skills/qa-funcionalidade-nova/scripts/conferir_relatorio.py validacoes/3101-aprovacao-de-pedido/r1-2026-12-10-fulano/relatorio.md

Calcula o resultado e a contagem a partir do corpo do relatório (cenários, falhas, pendências) e
imprime a linha exata para o Resumo. Lista ERROS (impedem encerrar) e AVISOS (revisar). Sai com código 1 quando há
erro. Aqui não há comparação de tela com a legado (é da qa-paridade-legado, no qa-gcpro): DIV, fonte "Legado" e
print PNN-legado são recusados. Só usa a biblioteca padrão.
"""

import argparse
import re
import sys
from pathlib import Path

SEVERIDADES = ["ALTA", "MÉDIA", "BAIXA"]
RESULTADOS = {"CONFORME", "NÃO CONFORME", "INCONCLUSIVO"}
CAMPOS = {
    "FAL": ["Severidade", "Cenário", "Fonte do esperado", "Onde", "Como reproduzir", "Esperado",
            "Homolog (observado)", "Outras ocorrências", "Para considerar corrigido"],
    "CONF": ["Onde", "Esperado", "Homolog", "Pergunta", "Decisão"],
    "PAD": ["Onde", "Padrão", "Homolog", "Card de padronização"],
    "OBS": ["Onde", "Como reproduzir", "Observado", "Sugestão ao dev"],
}
SECAO = {"FAL": "Falhas", "CONF": "A confirmar", "PAD": "Padronização", "OBS": "Observações"}
VAZIO = {"FAL": "Nenhuma falha registrada", "CONF": "Nada a confirmar",
         "PAD": "Nada para o card de padronização", "OBS": "Nenhuma observação"}
FONTE_FAL = re.compile(r"^(Card|Padrão|Testador|Modelo)\b")
DECISAO_CONF = re.compile(r"^(PENDENTE|ACEITO — só este card|ACEITO — todas as funcionalidades|VIROU (FAL-\d+))$")
STATUS_CENARIO = re.compile(
    r"^(CONFORME|FALHA \((FAL-\d+)\)|A CONFIRMAR \((CONF-\d+)\)|ACEITO \((CONF-\d+)\)"
    r"|PADRONIZAÇÃO \((PAD-\d+)\)|NÃO VERIFICADO)$"
)
SITUACAO_RETESTE = re.compile(
    r"^(CORRIGIDA|PERSISTE \((FAL-\d+)\)|PARCIAL \((FAL-\d+)\)|ACEITA \((CONF-\d+)\)"
    r"|NÃO VERIFICADA|PADRONIZAÇÃO \((PAD-\d+)\))( — .*)?$"
)
NOME_PRINT = re.compile(r"^P(\d{2,})-(homolog|padrao)-[a-z0-9-]+\.(png|jpe?g|webp|bmp)$")
SEM_LEGADO = ("aqui não há comparação de tela com a legado — comparação de tela é da qa-paridade-legado, no "
              "qa-gcpro")
# "r1 FAL-03" aponta para a rodada anterior e "222 DIV-08" (ou "245 r3 CONF-06") para outro card: não precisam
# existir neste relatório.
REFERENCIA = re.compile(
    r"(\b(?:card\s+)?\d{3,5}(?:\s+r\d+)?\s*\(?\s*|\br\d+\s*[:·-]?\s*)?\b((?:FAL|DIV|CONF|PAD|OBS)-\d+)\b")
EXTENSOES_PRINT = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}


def plural(n, singular, plural_):
    return f"{n} {singular if n == 1 else plural_}"


def separar_secoes(texto):
    partes = re.split(r"^## (.+)$", texto, flags=re.MULTILINE)
    return partes[0], {partes[i].strip(): partes[i + 1] for i in range(1, len(partes), 2)}


def blocos(secao, prefixo):
    encontrados, ordem = {}, []
    for parte in re.split(r"^### ", secao or "", flags=re.MULTILINE)[1:]:
        achado = re.match(rf"({prefixo}-\d+)\b", parte)
        if achado:
            ordem.append(achado.group(1))
            encontrados.setdefault(achado.group(1), []).append(parte)
    return encontrados, ordem


def campo(bloco, nome):
    achado = re.search(rf"^- \*\*{re.escape(nome)}:\*\*[ \t]*(.*)$", bloco, re.MULTILINE)
    return achado.group(1).strip() if achado else None


def tabelas(secao):
    """Tabelas Markdown da seção como (cabeçalho, linhas), sem a linha separadora."""
    resultado, atual = [], []
    for linha in (secao or "").splitlines() + [""]:
        linha = linha.strip()
        if linha.startswith("|"):
            celulas = [c.strip() for c in re.split(r"(?<!\\)\|", linha)[1:-1]]
            if not all(re.fullmatch(r":?-{3,}:?", c) for c in celulas):
                atual.append(celulas)
        elif atual:
            resultado.append((atual[0], atual[1:]))
            atual = []
    return resultado


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("relatorio", help="Caminho do relatorio.md")
    args = parser.parse_args()

    caminho = Path(args.relatorio)
    pasta = caminho.parent
    texto = re.sub(r"<!--.*?-->", "", caminho.read_text(encoding="utf-8"), flags=re.DOTALL)
    cabecalho, secoes = separar_secoes(texto)
    erros, avisos = [], []

    def cabecalho_campo(nome):
        achado = re.search(rf"^\|\s*{nome}\s*\|\s*(.*?)\s*\|\s*$", cabecalho, re.MULTILINE)
        return achado.group(1) if achado else ""

    status = cabecalho_campo("Status")
    resultado_declarado = cabecalho_campo("Resultado")
    correlacao = cabecalho_campo("Correlação com a legado").upper()
    encerrada = status.upper() == "ENCERRADA"
    if status.upper() not in {"EM ANDAMENTO", "ENCERRADA"}:
        erros.append(f'Status do cabeçalho deve ser "EM ANDAMENTO" ou "ENCERRADA" (está "{status}").')
    if not correlacao.startswith(("MISTA", "NOVA")):
        erros.append(f'"Correlação com a legado" deve ser MISTA ou NOVA (está "{correlacao}"): é o que a triagem '
                     "confirmou. PARIDADE não tem relatório aqui — vai para o qa-gcpro.")

    for nome in ("Resumo", *SECAO.values(), "Cenários", "Evidências", "Histórico"):
        if nome not in secoes:
            erros.append(f'Seção "## {nome}" não encontrada.')
    if "Divergências" in secoes or re.search(r"^### DIV-\d+", texto, re.MULTILINE):
        erros.append(f"Há seção Divergências ou bloco DIV: {SEM_LEGADO}. Troque por FAL (com fonte no card ou num "
                     "padrão) ou CONF, ou leve a parte para a paridade.")

    triagem = pasta / "triagem.md"
    if not triagem.is_file():
        erros.append("triagem.md não encontrada na pasta da rodada: a validação começa pela triagem.")
    else:
        texto_tri = triagem.read_text(encoding="utf-8")
        status_tri = re.search(r"^\|\s*Status\s*\|\s*(.*?)\s*\|\s*$", texto_tri, re.MULTILINE)
        if not status_tri or not status_tri.group(1).upper().startswith("CONFIRMADA"):
            (erros if encerrada else avisos).append("A triagem.md não está CONFIRMADA pelo testador.")

    # Links e imagens precisam existir.
    referenciados = set()
    for alvo in re.findall(r"!?\[[^\]]*\]\(([^)\s]+)\)", texto):
        if re.match(r"^[a-z]+://|^#|^mailto:", alvo):
            continue
        arquivo = (pasta / alvo).resolve()
        referenciados.add(arquivo)
        if not arquivo.exists():
            erros.append(f"Arquivo citado não existe: {alvo}")

    # Prints: nome padronizado e todos citados. Print da legado só na triagem (TNN-legado), nunca como PNN.
    dir_prints = pasta / "prints"
    lados_por_numero = {}
    if dir_prints.is_dir():
        for arquivo in sorted(dir_prints.iterdir()):
            if arquivo.suffix.lower() not in EXTENSOES_PRINT or re.match(r"^[RT]\d+-", arquivo.name):
                continue  # R...: da qa-responsividade; T...: da triagem (citados na triagem.md)
            nome_ok = NOME_PRINT.match(arquivo.name)
            if re.match(r"^P\d+-legado-", arquivo.name):
                erros.append(f"prints/{arquivo.name}: {SEM_LEGADO}. Print da legado só na triagem, como TNN-legado-….")
                continue
            if not nome_ok:
                avisos.append(f"Print fora do padrão PNN-homolog|padrao-estado: prints/{arquivo.name}")
            else:
                lados_por_numero.setdefault(nome_ok.group(1), set()).add(nome_ok.group(2))
            if arquivo.resolve() not in referenciados:
                avisos.append(f"Print não citado no relatório: prints/{arquivo.name}")

    # Medição dentro de comentário <!-- -->: evidência num lugar que o conferidor não lê, e que um
    # script de atualização em massa sobrescreve sem avisar (CAND-005, promovida em 2026-12-28).
    bruto = caminho.read_text(encoding="utf-8")  # texto já vem sem os comentários
    for comentario in re.findall(r"<!--.*?-->", bruto, re.DOTALL):
        for linha in comentario.split("\n"):
            celulas = [c.strip() for c in linha.split("|")]
            if (len(celulas) > 3 and re.match(r"^CEN-\d+$", celulas[1]) and celulas[-2]
                    and "(exemplo)" not in linha):
                avisos.append(
                    f'Medição dentro de um comentário <!-- -->: a linha "| {celulas[1]} | …" tem Status '
                    f'"{celulas[-2]}" e não é lida pelo conferidor. Se for evidência de verdade, mova-a para a '
                    f"tabela da seção; se for exemplo, troque o ID por CEN-NN.")

    # Blocos.
    definidos, ordens = {}, {}
    for prefixo, secao in SECAO.items():
        achados, ordem = blocos(secoes.get(secao), prefixo)
        definidos[prefixo], ordens[prefixo] = achados, ordem
        for ident, ocorrencias in achados.items():
            if len(ocorrencias) > 1:
                erros.append(f"{ident} definido {len(ocorrencias)} vezes.")
            bloco = ocorrencias[0]
            for nome in CAMPOS[prefixo]:
                if not campo(bloco, nome):
                    erros.append(f'{ident} sem o campo "{nome}".')
        if achados and VAZIO[prefixo] in (secoes.get(secao) or ""):
            erros.append(f'Apague a frase "{VAZIO[prefixo]}." da seção {secao}.')

    definidos["DIV"] = {}  # não existe aqui; a chave só evita erro ao citar "DIV-NN" de outro card
    por_severidade = {"FAL": {s: 0 for s in SEVERIDADES}}
    for prefixo in ("FAL",):
        indices = []
        for ident in ordens[prefixo]:
            bloco = definidos[prefixo][ident][0]
            severidade = (campo(bloco, "Severidade") or "").upper()
            if severidade in SEVERIDADES:
                por_severidade[prefixo][severidade] += 1
                indices.append(SEVERIDADES.index(severidade))
            else:
                erros.append(f'{ident}: severidade "{severidade}" inválida (use ALTA, MÉDIA ou BAIXA).')
            if "![" not in bloco:
                erros.append(f"{ident} sem print de evidência no bloco.")
        if indices != sorted(indices):
            avisos.append(f"{SECAO[prefixo]} fora da ordem de severidade (ALTA, depois MÉDIA, depois BAIXA).")

    for ident, ocorrencias in definidos["FAL"].items():
        fonte = campo(ocorrencias[0], "Fonte do esperado") or ""
        if fonte.startswith("Legado"):
            erros.append(f"{ident}: o esperado não pode vir da legado — {SEM_LEGADO}.")
        elif fonte and not FONTE_FAL.match(fonte):
            erros.append(f'{ident}: "Fonte do esperado" precisa ser Card, Padrão, Testador ou Modelo (está "{fonte}"). '
                         "Sem fonte, a diferença é CONF.")
    for ident, ocorrencias in definidos["PAD"].items():
        if "![" not in ocorrencias[0]:
            erros.append(f"{ident} sem print de evidência no bloco.")

    decisoes = {}
    for ident, ocorrencias in definidos["CONF"].items():
        decisao = campo(ocorrencias[0], "Decisão") or ""
        valida = DECISAO_CONF.match(decisao)
        if not valida:
            erros.append(f'{ident}: decisão "{decisao}" inválida.')
        elif valida.group(2) and valida.group(2) not in definidos["FAL"]:
            erros.append(f"{ident} diz {decisao}, mas {valida.group(2)} não existe.")
        decisoes[ident] = decisao
    conf_pendentes = sum(1 for d in decisoes.values() if d == "PENDENTE")

    # Toda referência desta rodada precisa existir (fora do Histórico, que guarda também o que saiu do relatório).
    for prefixo_rodada, ref in REFERENCIA.findall(texto.replace(secoes.get("Histórico") or "", "")):
        if not prefixo_rodada and ref not in definidos[ref.split("-")[0]]:
            erros.append(f"{ref} é citado mas não está definido.")

    # Cenários.
    ids, total, nao_verificados, citados = set(), 0, 0, set()
    for cab, linhas in tabelas(secoes.get("Cenários")):
        if not cab or cab[-1] != "Status":
            continue
        faltam = [c for c in ("ID", "Cenário", "Fonte", "Esperado") if c not in cab]
        if faltam:
            erros.append(f"Tabela de cenários sem a(s) coluna(s): {', '.join(faltam)}.")
            continue
        col = {nome: cab.index(nome) for nome in cab}
        for linha in linhas:
            if len(linha) != len(cab):
                erros.append(f'Cenários: "{linha[0]}" tem {len(linha)} colunas e o cabeçalho tem {len(cab)} '
                             '(barra no texto se escreve "\\|").')
                continue
            ident, situacao = linha[col["ID"]], linha[-1]
            if not re.fullmatch(r"CEN-\d{2,}", ident):
                erros.append(f'Cenários: ID "{ident}" fora do padrão CEN-NN.')
            elif ident in ids:
                erros.append(f"Cenários: {ident} aparece mais de uma vez.")
            ids.add(ident)
            valido = STATUS_CENARIO.match(situacao)
            if not valido:
                erros.append(f'Status inválido em {ident}: "{situacao}".')
                continue
            total += 1
            esperado, fonte = linha[col["Esperado"]], linha[col["Fonte"]]
            if not fonte:
                erros.append(f"{ident} sem fonte do esperado.")
            elif fonte.startswith("Legado"):
                erros.append(f"{ident}: fonte \"Legado\" — {SEM_LEGADO}.")
            if situacao == "NÃO VERIFICADO":
                nao_verificados += 1
                if "Homolog" in col and not linha[col["Homolog"]]:
                    (erros if encerrada else avisos).append(
                        f"{ident} NÃO VERIFICADO sem o motivo na coluna Homolog.")
                continue
            if esperado in {"", "—", "-"}:
                if fonte.startswith("Sem fonte"):
                    avisos.append(f"{ident} (sem fonte) sem a hipótese no Esperado: escreva o que se esperava, com "
                                  "\"(hipótese)\", antes de executar.")
                else:
                    erros.append(f"{ident} foi executado sem o esperado escrito (o esperado vem antes da execução).")
            if "Evidência" in col and not linha[col["Evidência"]]:
                avisos.append(f"{ident} está {situacao} sem evidência (cite o print, ou \"relato do testador\").")
            for numero in re.findall(r"\bP(\d{2,})\b", linha[col["Evidência"]] if "Evidência" in col else ""):
                if numero not in lados_por_numero:
                    erros.append(f"{ident} cita P{numero}, mas não há print P{numero} em prints/.")
            if valido.group(2):
                citados.add(valido.group(2))
                if fonte.startswith("Sem fonte"):
                    erros.append(f"{ident}: falha sem fonte do esperado — é CONF.")
            elif valido.group(3) and decisoes.get(valido.group(3), "PENDENTE") != "PENDENTE":
                (erros if encerrada else avisos).append(
                    f"{ident} ainda está A CONFIRMAR, mas {valido.group(3)} já foi decidida ({decisoes[valido.group(3)]}).")
            elif valido.group(4) and not decisoes.get(valido.group(4), "").startswith("ACEITO"):
                erros.append(f"{ident} marcado ACEITO, mas {valido.group(4)} não foi aceita.")
            elif valido.group(5):
                citados.add(valido.group(5))
    for ident in [*definidos["FAL"], *definidos["PAD"]]:
        if ident not in citados:
            avisos.append(f"{ident} não aparece no Status de nenhum cenário.")

    # Rodada anterior: todo item antigo tem situação; o que persiste mantém o número; o novo continua a numeração.
    antigos, persistentes = {"FAL": set()}, set()
    for _, linhas in tabelas(secoes.get("Rodada anterior")):
        for linha in linhas:
            origem = re.match(r"r\d+\s+((FAL|CONF)-\d+)", linha[0])
            if not origem or len(linha) < 2:
                continue
            antigo, tipo, situacao = origem.group(1), origem.group(2), linha[1]
            if situacao == "A PREENCHER":
                (erros if encerrada else avisos).append(f'Rodada anterior: situação de "{linha[0]}" não preenchida.')
                continue
            if tipo in antigos:
                antigos[tipo].add(antigo)
                valida = SITUACAO_RETESTE.match(situacao)
                if not valida:
                    erros.append(f'Rodada anterior: situação "{situacao}" inválida para {antigo}.')
                elif valida.group(2) or valida.group(3):
                    atual = valida.group(2) or valida.group(3)
                    persistentes.add(atual)
                    if atual != antigo:
                        erros.append(f"Rodada anterior: {antigo} persiste, mas aponta para {atual} (mantenha o número).")
                elif valida.group(4) and not decisoes.get(valida.group(4), "").startswith("ACEITO"):
                    erros.append(f"Rodada anterior: {antigo} ACEITA por {valida.group(4)}, que não existe ou não foi aceita.")
                elif valida.group(5) and valida.group(5) not in definidos["PAD"]:
                    erros.append(f"Rodada anterior: {antigo} foi para a padronização como {valida.group(5)}, que não existe.")
            else:
                valida = re.match(r"^REAPRESENTADA \((CONF-\d+)\)( — .*)?$", situacao)
                if not valida:
                    erros.append(f'Rodada anterior: {antigo} pendente deve ficar "REAPRESENTADA ({antigo})".')
                elif valida.group(1) != antigo:
                    erros.append(f"Rodada anterior: {antigo} reapresentada como {valida.group(1)} (mantenha o número).")
    for tipo in ("FAL",):
        if not antigos[tipo]:
            continue
        maior = max(int(i.split("-")[1]) for i in antigos[tipo])
        for ident in definidos[tipo]:
            if ident in antigos[tipo] and ident not in persistentes:
                erros.append(f"{ident} usa o número de um item da rodada anterior que não está como PERSISTE/PARCIAL.")
            elif ident not in antigos[tipo] and int(ident.split("-")[1]) <= maior:
                erros.append(f"{ident} é novo: continue a numeração depois de {tipo}-{maior:02d}.")

    total_fal = len(definidos["FAL"])
    if total_fal:
        esperado_resultado = "NÃO CONFORME"
    elif conf_pendentes or nao_verificados:
        esperado_resultado = "INCONCLUSIVO"
    else:
        esperado_resultado = "CONFORME"

    def por(prefixo):
        s = por_severidade[prefixo]
        return f"(ALTA: {s['ALTA']} · MÉDIA: {s['MÉDIA']} · BAIXA: {s['BAIXA']})"

    partes = [f"{plural(total_fal, 'falha', 'falhas')} {por('FAL')}"]
    partes.append(plural(conf_pendentes, "item a confirmar pendente", "itens a confirmar pendentes"))
    partes.append(f"{total - nao_verificados} de {plural(total, 'cenário verificado', 'cenários verificados')}")
    linha_contagem = "**Contagem:** " + " · ".join(partes)

    if encerrada:
        if resultado_declarado not in RESULTADOS:
            erros.append(f'Resultado do cabeçalho inválido: "{resultado_declarado}".')
        elif resultado_declarado != esperado_resultado:
            erros.append(f"Resultado declarado {resultado_declarado}, mas os números indicam {esperado_resultado}.")
        resumo = secoes.get("Resumo") or ""
        if f"**Resultado:** {esperado_resultado}" not in resumo:
            erros.append(f'O Resumo precisa abrir com "**Resultado:** {esperado_resultado} — <frase>".')
        if linha_contagem not in resumo:
            erros.append("A linha de contagem do Resumo não bate com o corpo do relatório (use a linha abaixo).")
        for prefixo in ("FAL",):
            for ident in ordens[prefixo]:
                severidade = (campo(definidos[prefixo][ident][0], "Severidade") or "").upper()
                if f"{ident} ({severidade})" not in resumo:
                    erros.append(f'O Resumo precisa listar "{ident} ({severidade}) — <título>".')
        for ident, decisao in decisoes.items():
            if decisao == "PENDENTE" and ident not in resumo:
                erros.append(f"O Resumo precisa citar {ident}, que ficou pendente de decisão.")
        if "Responsividade:" not in resumo:
            avisos.append('O Resumo não tem a linha "Responsividade: …" (ou "Responsividade: NÃO VERIFICADA").')
        if "A PREENCHER" in texto:
            erros.append('Ainda há "A PREENCHER" no relatório.')
        if not total:
            erros.append("Nenhum cenário com Status na seção Cenários.")

    print(f"Relatório: {caminho}")
    print(f"Status: {status or '?'} · Resultado declarado: {resultado_declarado or '?'} · "
          f"Resultado pelos números: {esperado_resultado}")
    print("\nLinha para o Resumo:")
    print(linha_contagem)
    erros = list(dict.fromkeys(erros))
    if erros:
        print(f"\nERROS ({len(erros)}):")
        for erro in erros:
            print(f"  - {erro}")
    if avisos:
        print(f"\nAVISOS ({len(avisos)}):")
        for aviso in dict.fromkeys(avisos):
            print(f"  - {aviso}")
    if not erros:
        print("\nOK — nenhum erro." + (" Revise os avisos." if avisos else ""))
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
