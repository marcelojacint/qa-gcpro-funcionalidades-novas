#!/usr/bin/env python3
"""Gera o relatorio-dev.md — o que precisa de ajuste na funcionalidade nova, no formato do comentário para o dev.

Adaptado do gerar_relatorio_dev.py do qa-gcpro (qa-paridade-legado): o mesmo formato de comentário, com as falhas
(FAL — a entrega não faz o que o card ou um padrão decidido diz) no lugar das divergências. Aqui não há comparação
de tela com a legado; o código das DIV fica só para a cópia continuar fácil de sincronizar com o qa-gcpro (sem seção
"Divergências" no relatório, ele não gera nada).

Uso:
    python gerar_relatorio_dev.py validacoes/3101-aprovacao-de-pedido/r1-2026-12-10-fulano/relatorio.md \
        --dev "Nome do responsável pelo card" [--ordem "FAL-02,FAL-01+FAL-03"]

--ordem põe as falhas na ordem de uso da tela, em vez da gravidade; "+" junta numa só as do mesmo
elemento. O que ficar de fora vai no fim, na ordem de gravidade, com aviso. A correspondência ("Falha 01 = FAL-02…")
sai impressa e é gravada no Histórico do relatorio.md.

Formato:
    @<dev> Favor ajustar
    Falhas — Falha 01, 02… (da mais grave para a mais leve, ou na --ordem), com Onde, Como reproduzir, Fonte do
    esperado, Esperado e Homolog (observado), e os prints;
    Pendentes de confirmação — as CONF ainda pendentes —, com Onde, Esperado, Homolog e a Pergunta;
    Observações — as OBS —, com Onde, Como reproduzir, Observado, Atenção, Sugestão ao dev e os prints;
    Responsividade e Ajustes visuais — do responsividade.md da qa-responsividade, se houver.
A numeração é uma só, em sequência (Falha 01–02, Confirmação 03, Observação 04…): a página de correções usa o número.
Os PAD (padrão do card de padronização, hoje o #2078) não viram item numerado: entram logo depois do "@", no bloco
"Ajustar também conforme o card de padronização", com o par de prints de cada um.
Card aprovado (nenhum item a ajustar nem PAD): "@<dev> Card aprovado, não há nada a ajustar.", com o "O que foi
corrigido" da rodada anterior em ☑.
Reteste (CAND-021, promovida em 2026-12-30): com checklist-dev.json na rodada anterior, o "O que foi corrigido" sai
dele, um ponto por ajuste, ☑ só no que a tabela "Rodada anterior" dá como CORRIGIDA ou ACEITA e ☐ "(conferir)" no
que ela não confirma; o status de cenário é lido na última célula. Barra escapada ("\|") dentro de célula e do
texto alternativo é texto, e print citado num item que não foi para anexos-dev/ gera aviso (CAND-025).
"Como reproduzir" começa no nome da tela (sai o caminho de menu e o contexto antes dele). Os prints entram como
"Tela homologação:" e "Padrão a seguir:"; o texto do card na coluna Esperado de uma falha não se
repete (já está no campo Esperado). O que está conforme ou aceito não entra; referências internas (P07, CEN-05,
relato do testador) saem, e FAL-NN / CONF-NN / OBS-NN citados no texto viram a numeração do dev. Os prints
são copiados para anexos-dev/ com o número do item, na ordem do texto. Rode depois do conferir_relatorio.py sair sem
erro. Só usa a biblioteca padrão.
"""

import argparse
import datetime
import re
import shutil
import sys
from pathlib import Path

DECISAO_PENDENTE = re.compile(r"^- \*\*Decisão:\*\* PENDENTE\s*$", re.MULTILINE)
CAMPO = re.compile(r"^- \*\*(.+?):\*\*\s*(.*)$")
IMAGEM = re.compile(r"!\[((?:[^\]\\]|\\.)*)\]\(prints/([^)\s]+)\)")
# Barra vertical escapada ("\|") é texto dentro da célula, não separador (CAND-025, promovida em 2026-12-30).
SEPARADOR_CELULA = re.compile(r"(?<!\\)\|")


def celulas_da_linha(linha):
    return [c.strip().replace("\\|", "|") for c in SEPARADOR_CELULA.split(linha.strip().strip("|"))]
SEVERIDADES = ["ALTA", "MÉDIA", "BAIXA"]
PASTA_ANEXOS = "anexos-dev"
EXTENSOES_PRINT = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}
# Só fazem sentido para quem validou: "(evidência P07)", "(P03)", "(relato do testador)"…
REFERENCIAS_INTERNAS = [
    re.compile(r"\s*\((?:evidências?|detalhe em|relato do testador)\b[^()]*\)"),
    re.compile(r"\s*\(P\d{2}\b[^()]*\)"),
    re.compile(r"\s*\(CEN-\d+[^()]*\)"),
    re.compile(r"\s*Confirmado pelo testador[^.]*\."),
]
RELATO_NO_INICIO = re.compile(r"^relato do testador(?:\s*\([^)]*\))?\s*:\s*", re.IGNORECASE)
CELULA_VAZIA = {"", "—", "-"}
TIPOS = {
    "FAL": ("Falha", "falha", ["Onde", "Como reproduzir", "Fonte do esperado", "Esperado", "Homolog (observado)"]),
    "DIV": ("Divergência", "divergencia", ["Onde", "Como reproduzir", "Legado (padrão esperado)",
                                            "Homolog (observado)"]),
    "CONF": ("Confirmação", "confirmacao", ["Onde", "Esperado", "Homolog", "Pergunta"]),
    "OBS": ("Observação", "observacao", ["Onde", "Como reproduzir", "Observado", "Atenção", "Sugestão ao dev"]),
    "RESP": ("Responsividade", "responsividade", ["Tamanho", "Onde", "Como reproduzir", "Observado", "Esperado"]),
    "VIS": ("Ajuste visual", "ajuste-visual", ["Tamanho", "Onde", "Como reproduzir", "Observado",
                                                "Sugestão ao dev"]),
}
SECAO_DO_TIPO = {"FAL": "Falhas", "DIV": "Divergências da legado", "CONF": "Pendentes de confirmação", "OBS": "Observações",
                 "RESP": "Responsividade (janela menor, tablet e celular)",
                 "VIS": "Ajustes visuais (janela menor, tablet e celular)"}


def separar_secoes(texto):
    """Devolve (texto antes da primeira seção ##, {título: corpo})."""
    partes = re.split(r"^## +(.+?)\s*$", texto, flags=re.MULTILINE)
    return partes[0], {partes[i]: partes[i + 1] for i in range(1, len(partes) - 1, 2)}


def blocos(corpo, prefixo):
    """Blocos ### cujo título começa com o prefixo (DIV-, CONF-, OBS-), na ordem do relatório."""
    return [b.strip() for b in re.split(r"^(?=### )", corpo or "", flags=re.MULTILINE)
            if b.startswith(f"### {prefixo}")]


def ler_bloco(bloco):
    """Identificador, título, campos ("- **Campo:** valor" + continuação) e evidências
    [(cabeçalho, arquivo, texto, detalhe)] — arquivo para print (detalhe: o que vem depois de "—" no texto
    alternativo da imagem), texto para célula só com descrição."""
    linhas = bloco.splitlines()
    ident, titulo = re.match(r"### ((?:FAL|DIV|CONF|OBS|PAD|RESP|VIS)-\d+)\s*—\s*(.+)", linhas[0]).groups()
    campos, atual, tabela = {}, None, []
    for linha in linhas[1:]:
        achado = CAMPO.match(linha)
        if achado:
            atual = achado.group(1)
            campos[atual] = achado.group(2).strip()
        elif atual and linha.startswith("  ") and linha.strip():
            campos[atual] += " " + linha.strip()
        else:
            atual = None
            if linha.startswith("|"):
                tabela.append(celulas_da_linha(linha))
    evidencias = []
    for linha in tabela[2:]:
        for cabecalho, celula in zip(tabela[0], linha):
            imagens = IMAGEM.findall(celula)
            if imagens:
                evidencias += [(cabecalho, arquivo, None, alt.split("—", 1)[1].strip() if "—" in alt else "")
                               for alt, arquivo in imagens]
            elif celula not in CELULA_VAZIA:
                evidencias.append((cabecalho, None, RELATO_NO_INICIO.sub("", celula), ""))
    return ident, titulo, campos, evidencias


def legenda(cabecalho):
    if cabecalho == "Legado":
        return "Tela legado"
    if cabecalho == "Homolog":
        return "Tela homologação"
    if cabecalho == "Padrão":
        return "Padrão a seguir"
    if cabecalho == "Esperado":
        return "Esperado"
    return f"Print {cabecalho[:1].lower()}{cabecalho[1:]}"


def encurtar_roteiro(texto):
    """'Como reproduzir' a partir do nome da tela: tira o contexto antes do caminho de menu e o caminho."""
    passos = [passo.strip() for passo in texto.split("→")]
    for indice, passo in enumerate(passos):
        if " > " in passo:
            return " → ".join([passo.split(" > ")[-1]] + passos[indice + 1:])
    return texto


def limpar(texto, numeracao):
    for padrao in REFERENCIAS_INTERNAS:
        texto = padrao.sub("", texto)
    # "222 DIV-08" é de outro card (C66): fica como está, sem virar a numeração deste relatório.
    texto = re.sub(r"(\b(?:card\s+)?\d{3,5}(?:\s+r\d+)?\s*\(?\s*)?\b((?:FAL|DIV|CONF|OBS|RESP|VIS)-\d+)\b",
                   lambda achado: achado.group(0) if achado.group(1) else numeracao.get(achado.group(2), achado.group(2)),
                   texto)
    return re.sub(r"\s+([.,;:])", r"\1", re.sub(r" {2,}", " ", texto)).strip()


def juntar(grupo):
    """Une itens do mesmo elemento: título "t1; t2", campos emendados (sem repetir valor igual), prints somados."""
    tipo, ident, titulo, campos, prints = grupo[0]
    campos = dict(campos)
    for _, _, outro_titulo, outros_campos, outros_prints in grupo[1:]:
        titulo = f"{titulo}; {outro_titulo}"
        for nome, valor in outros_campos.items():
            atual = campos.get(nome, "")
            if nome == "Como reproduzir":
                atual, valor = encurtar_roteiro(atual), encurtar_roteiro(valor)
            if not atual:
                campos[nome] = valor
            elif valor and valor != atual:
                campos[nome] = f"{atual.rstrip('.;')}; {valor}"
        # O mesmo print nas duas divergências entra uma vez só no item juntado.
        prints = prints + [p for p in outros_prints if not p[1] or p[1] not in {q[1] for q in prints}]
    return (tipo, ident, titulo, campos, prints)


def ordenar(divs, ordem):
    """Aplica a --ordem: "DIV-02,DIV-01,DIV-05+DIV-06". Devolve (itens, {ident juntado: ident do item})."""
    por_id = {item[1]: item for item in divs}
    itens, usados, apelidos = [], set(), {}
    for grupo in [g.strip() for g in ordem.split(",") if g.strip()]:
        idents = [i.strip().upper() for i in grupo.split("+")]
        faltam = [i for i in idents if i not in por_id]
        if faltam:
            sys.exit(f"--ordem cita o que não é falha nem divergência do relatório: {', '.join(faltam)}")
        repetidos = [i for i in idents if i in usados]
        if repetidos:
            sys.exit(f"--ordem repete: {', '.join(repetidos)}")
        usados.update(idents)
        itens.append(juntar([por_id[i] for i in idents]))
        for i in idents[1:]:
            apelidos[i] = idents[0]
    sobra = [item for item in divs if item[1] not in usados]
    if sobra:
        print("Aviso: fora da --ordem, vão no fim: " + ", ".join(item[1] for item in sobra), file=sys.stderr)
    return itens + sobra, apelidos


AJUSTE_ANTERIOR = re.compile(r"^\d{2}/\d{2}\s*\[[ xX]\]\s*(\S+)\s*—\s*(.+)$")


def retorno_qa_anterior(checklist, numeracao):
    """O retorno dos ajustes do QA anterior (C15): a área "### Ajustes já apontados no card (QA anterior: …)"
    do Checklist, uma linha por ajuste ("06/10 [ ] 1 — texto"), com ☑ no corrigido ou aceito e ☐ no resto,
    apontando o item do relatório que trata dele. Sem a área, devolve None."""
    achado = re.search(r"^### +(Ajustes já apontados no card[^\n]*)\n(.*?)(?=^### |\Z)", checklist or "",
                       re.MULTILINE | re.DOTALL)
    if not achado:
        return None
    titulo, corpo = achado.groups()
    linhas, resolvidos = [], 0
    for linha in corpo.splitlines():
        if not linha.startswith("|"):
            continue
        celulas = celulas_da_linha(linha)
        ajuste = AJUSTE_ANTERIOR.match(celulas[0])
        if not ajuste:
            continue
        numero, texto = ajuste.groups()
        status = celulas[-1]
        ref = re.search(r"\b((?:FAL|DIV|CONF)-\d+)\b", status)
        if status.startswith(("CONFORME", "ACEITO")):
            marca, nota = "☑", " (fica como está)" if status.startswith("ACEITO") else ""
            resolvidos += 1
        elif ref:
            marca, nota = "☐", f" — ver {numeracao.get(ref.group(1), ref.group(1))}"
        elif status.startswith("PADRONIZAÇÃO"):
            marca, nota = "☐", " — ver o aviso do card de padronização, abaixo"
        elif status.startswith("FORA DO ESCOPO"):
            marca, nota = "☐", " (fora do escopo desta rodada)"
        else:
            marca, nota = "☐", " (não verificado nesta rodada)"
        linhas.append(f"- {marca} {numero} — {limpar(texto, numeracao)}{nota}")
    if not linhas:
        return None
    quem = re.search(r"\((QA anterior[^)]*)\)", titulo)
    cabeca = (f"**Retorno dos ajustes já apontados no card{f' ({quem.group(1)})' if quem else ''}** — "
              f"{resolvidos} de {len(linhas)} resolvidos:")
    return "\n".join([cabeca] + linhas)


ENCERRAMENTO_LIVRE = re.compile(r"^- (\d{4})-(\d{2})-(\d{2}) — .*?encerrada", re.MULTILINE)
MAPA_ORDEM = re.compile(r"relatório do dev na ordem de uso \(--ordem\): (.+?)\.\s*$", re.MULTILINE)


def corrigido_do_checklist(origem, numeracao):
    """"O que foi corrigido" do reteste (CAND-021, promovida em 2026-12-30): um ponto por ajuste do
    checklist-dev.json da rodada anterior, com o mesmo texto. O ponto chega ao item do relatório anterior pelo
    número ("01" = Falha 01 = FAL-01, pela correspondência gravada no Histórico de lá) e a situação vem da tabela
    "Rodada anterior" do relatório atual: CORRIGIDA ou ACEITA → ☑; PERSISTE ou PARCIAL → ☐ com o item novo;
    sem situação → ☐ "(conferir)". Nunca ☑ por omissão: o que o relatório não confirma, a revisão confirma.
    Devolve (linhas, resolvidos, total) ou None quando não há checklist anterior."""
    import json
    texto = origem.read_text(encoding="utf-8") if origem.is_file() else ""
    anterior = re.search(r"\(anterior: `([^`]+)`\)", texto)
    if not anterior:
        return None
    pasta_anterior = origem.parent.parent / Path(anterior.group(1)).name
    arquivo = pasta_anterior / "checklist-dev.json"
    if not arquivo.is_file():
        return None
    try:
        checklist = json.loads(arquivo.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return None
    rel_anterior = pasta_anterior / "relatorio.md"
    bruto_ant = rel_anterior.read_text(encoding="utf-8") if rel_anterior.is_file() else ""
    numero_para_ident = {}
    mapa = MAPA_ORDEM.findall(bruto_ant)
    if mapa:
        for par in mapa[-1].split(", "):
            rotulo, _, idents = par.partition(" = ")
            numero_para_ident[rotulo.split()[-1]] = [i.strip() for i in idents.split("+")]
    situacao = {}
    corpo = re.search(r"^## Rodada anterior\s*$(.*?)(?=^## |\Z)", re.sub(r"<!--.*?-->", "", texto, flags=re.DOTALL),
                      re.MULTILINE | re.DOTALL)
    for linha in (corpo.group(1).splitlines() if corpo else []):
        if not linha.startswith("|"):
            continue
        celulas = celulas_da_linha(linha)
        item = re.match(r"r\d+ ((?:FAL|DIV|CONF|OBS|PAD)-\d+)", celulas[0])
        if item and len(celulas) > 1:
            situacao[item.group(1)] = celulas[1]
    datas = ENCERRAMENTO_LIVRE.findall(bruto_ant)
    quando = f"checklist de {datas[-1][2]}/{datas[-1][1]}" if datas else f"checklist da {pasta_anterior.name[:2]}"
    linhas, resolvidos, total = [], 0, 0
    for numero, ajustes in checklist.items():
        estados = [situacao.get(i, "") for i in numero_para_ident.get(numero, [])]
        estado = next((e for e in estados if e), "")
        ref = re.search(r"\b((?:FAL|DIV|CONF)-\d+)\b", estado)
        for ajuste in ajustes:
            texto_ajuste = ajuste[1] if isinstance(ajuste, (list, tuple)) and len(ajuste) > 1 else str(ajuste)
            total += 1
            if estado.startswith("CORRIGIDA"):
                marca, nota = "☑", " — corrigido"
            elif estado.startswith("ACEITA"):
                marca, nota = "☑", " — aceito, fica como está"
            elif estado.startswith(("PERSISTE", "PARCIAL")) and ref:
                marca, nota = "☐", f" — ver {numeracao.get(ref.group(1), ref.group(1))}"
            elif estado.startswith("NÃO VERIFICADA"):
                marca, nota = "☐", " (não verificado nesta rodada)"
            else:
                marca, nota = "☐", " (conferir)"
            resolvidos += marca == "☑"
            linhas.append(f"- {marca} {texto_ajuste}{nota}")
    if not linhas:
        return None
    cabeca = f"**O que foi corrigido ({quando}, {total} ponto{'s' if total != 1 else ''})**"
    return [cabeca, ""] + linhas, resolvidos, total


TITULO_ITEM_DEV = re.compile(
    r"^\*\*((?:Falha|Divergência|Confirmação|Observação|Responsividade|Ajuste visual) \d{2}): (.+?)\*\*$",
    re.MULTILINE)
ENCERRADA = re.compile(r"^- (\d{4})-(\d{2})-(\d{2}) — encerrada", re.MULTILINE)


def card_aprovado(origem, retorno):
    """Card aprovado (C46): sem item a ajustar, o retorno diz "Card aprovado" e marca com ☑ cada item do relatório
    do dev da rodada anterior (o comentário que voltou corrigido). O que se viu em cada ☑ e o que ficou fora do teste
    o testador acrescenta à mão, na revisão."""
    saida = [""]
    if retorno:
        saida += [retorno, ""]
    texto = origem.read_text(encoding="utf-8") if origem.is_file() else ""
    anterior = re.search(r"\(anterior: `([^`]+)`\)", texto)
    pasta_anterior = origem.parent.parent / Path(anterior.group(1)).name if anterior else None
    dev_anterior = pasta_anterior / "relatorio-dev.md" if pasta_anterior else None
    do_checklist = corrigido_do_checklist(origem, {})
    if do_checklist:
        linhas, resolvidos, total = do_checklist
        saida += linhas + ["", f"{resolvidos} dos {total} pontos estão resolvidos.", ""]
    elif dev_anterior and dev_anterior.is_file():
        itens = TITULO_ITEM_DEV.findall(dev_anterior.read_text(encoding="utf-8"))
        rel_anterior = pasta_anterior / "relatorio.md"
        datas = ENCERRADA.findall(rel_anterior.read_text(encoding="utf-8")) if rel_anterior.is_file() else []
        quando = f"comentário de {datas[-1][2]}/{datas[-1][1]}" if datas else f"rodada {pasta_anterior.name[:2]}"
        if itens:
            pontos = f"{len(itens)} ponto{'s' if len(itens) > 1 else ''}"
            saida += [f"**O que foi corrigido ({quando}, {pontos})**", ""]
            saida += [f"- ☑ {numero} {titulo} — corrigido." for numero, titulo in itens]
            saida += [""]
    alcance = "Os cenários do card e a responsividade não apontaram" if origem.is_file() else \
        "A conferência da responsividade não apontou"
    saida += [f"{alcance} mais nada."]
    return saida


def gravidade(item):
    severidade = item[3].get("Severidade", "")
    return SEVERIDADES.index(severidade) if severidade in SEVERIDADES else len(SEVERIDADES)


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("relatorio", help="Caminho do relatorio.md (ou do responsividade.md, quando ela foi conferida sozinha)")
    parser.add_argument("--dev", default="<responsável pelo card>", help="Nome do dev para o @ da primeira linha")
    parser.add_argument("--ordem", help='Ordem das divergências, com "+" para juntar: "DIV-02,DIV-01,DIV-05+DIV-06"')
    args = parser.parse_args()

    entrada = Path(args.relatorio)
    if entrada.name == "responsividade.md":
        origem, arquivo_resp = entrada.with_name("relatorio.md"), entrada
    else:
        origem, arquivo_resp = entrada, entrada.with_name("responsividade.md")
    if not origem.is_file() and not arquivo_resp.is_file():
        sys.exit(f"Arquivo não encontrado: {entrada}")

    def ler(arquivo):
        if not arquivo.is_file():
            return {}
        return separar_secoes(re.sub(r"<!--.*?-->", "", arquivo.read_text(encoding="utf-8"), flags=re.DOTALL))[1]

    secoes, secoes_resp = ler(origem), ler(arquivo_resp)

    fals = sorted((("FAL", *ler_bloco(b)) for b in blocos(secoes.get("Falhas"), "FAL-")), key=gravidade)
    divs = sorted((("DIV", *ler_bloco(b)) for b in blocos(secoes.get("Divergências"), "DIV-")), key=gravidade)
    confs = [("CONF", *ler_bloco(b)) for b in blocos(secoes.get("A confirmar"), "CONF-") if DECISAO_PENDENTE.search(b)]
    obs = [("OBS", *ler_bloco(b)) for b in blocos(secoes.get("Observações"), "OBS-")]
    pads = [ler_bloco(b) for b in blocos(secoes.get("Padronização"), "PAD-")]
    resps = sorted((("RESP", *ler_bloco(b)) for b in blocos(secoes_resp.get("Problemas"), "RESP-")), key=gravidade)
    viss = [("VIS", *ler_bloco(b)) for b in blocos(secoes_resp.get("Ajustes visuais"), "VIS-")]
    apelidos = {}
    principais = fals + divs
    if args.ordem:
        principais, apelidos = ordenar(principais, args.ordem)
    itens = principais + confs + obs + resps + viss

    # Uma numeração só, em sequência (Divergência 01–05, Observação 06…): a página de correções usa o número.
    numeracao = {}
    for posicao, (tipo, ident, *_) in enumerate(itens, start=1):
        numeracao[ident] = f"{TIPOS[tipo][0]} {posicao:02d}"
    for juntado, principal in apelidos.items():
        numeracao[juntado] = numeracao[principal]

    pasta = origem.parent / PASTA_ANEXOS
    pasta.mkdir(exist_ok=True)
    for antigo in pasta.iterdir():
        if antigo.suffix.lower() in EXTENSOES_PRINT:
            antigo.unlink()

    saida, anexos, tipo_anterior, ja_mostrado = [f"@{args.dev} Favor ajustar"], [], None, {}

    def mostrar(cabecalho, arquivo, ident, prefixo, rotulo):
        """Copia o print para anexos-dev/ (na ordem do texto) e devolve as linhas. Print já mostrado num item
        anterior entra de novo, com o mesmo anexo: o testador só copia, e cada parte vai num comentário."""
        original = origem.parent / "prints" / arquivo
        if not original.is_file():
            sys.exit(f"Print citado no {ident} não existe: {original}")
        if arquivo not in ja_mostrado:
            novo = f"{len(anexos) + 1:02d}-{prefixo}-{re.sub(r'^[PR]\d+-', '', arquivo)}"
            shutil.copy2(original, pasta / novo)
            anexos.append(novo)
            ja_mostrado[arquivo] = novo
        novo = ja_mostrado[arquivo]
        return ["", f"{rotulo}:", "", f"![{novo}]({PASTA_ANEXOS}/{novo})"]

    retorno = retorno_qa_anterior(secoes.get("Checklist"), numeracao)
    if not itens and not pads:
        # Zero item encontrado e zero cenário pendente são estados diferentes: só o CONFORME é aprovação
        # (CAND-017, promovida em 2026-12-28). O Resultado do cabeçalho manda.
        bruto = origem.read_text(encoding="utf-8") if origem.is_file() else ""
        bruto = re.sub(r"<!--.*?-->", "", bruto, flags=re.DOTALL)  # exemplos do modelo não são cenários
        declarado = re.search(r"^\| Resultado \| (.+?) \|", bruto, re.MULTILINE)
        resultado = declarado.group(1).strip() if declarado else ""
        # O status é a última célula (como no conferir_relatorio.py): a coluna "Antes" do reteste também pode dizer
        # NÃO VERIFICADO (CAND-021, promovida em 2026-12-30).
        linhas_cen = {}
        for linha in bruto.splitlines():
            if re.match(r"^\| CEN-\d+ \|", linha):
                celulas = celulas_da_linha(linha)
                linhas_cen[celulas[0]] = celulas
        nao_verificados = [ident for ident, celulas in linhas_cen.items() if celulas[-1] == "NÃO VERIFICADO"]
        if resultado.startswith("NÃO CONFORME"):
            sys.exit('O cabeçalho diz Resultado "NÃO CONFORME", mas não há nenhum item a ajustar no relatório. '
                     "Os números e o Resultado não batem: corrija um dos dois antes de gerar o retorno ao dev.")
        if resultado.startswith("INCONCLUSIVO"):
            quantos = len(nao_verificados)
            abertura = (f"@{args.dev} Nada a ajustar nos cenários verificados — **a rodada não fecha como "
                        f"aprovada**: {quantos} cenário{'s' if quantos != 1 else ''} não p"
                        f"{'uderam' if quantos != 1 else 'ôde'} ser verificado"
                        f"{'s' if quantos != 1 else ''}.")
            saida = [abertura]
            if nao_verificados:
                saida += ["", "Ficou sem verificar:", ""]
                for ident in nao_verificados:
                    coluna = linhas_cen[ident][1] if len(linhas_cen[ident]) > 1 else ""
                    saida.append(f"- {ident} — {coluna}")
            saida += card_aprovado(origem, retorno)
        else:
            # Card aprovado (C46): nada a ajustar, então nada de "Favor ajustar" nem de anexos-dev/.
            saida = [f"@{args.dev} Card aprovado, não há nada a ajustar."] + card_aprovado(origem, retorno)
        if not any(pasta.iterdir()):
            pasta.rmdir()
        destino = origem.with_name("relatorio-dev.md")
        destino.write_text("\n".join(saida).rstrip() + "\n", encoding="utf-8")
        print(f"Gerado: {destino}")
        if resultado.startswith("INCONCLUSIVO"):
            print(f"Nenhum item a ajustar, mas o Resultado é INCONCLUSIVO ({len(nao_verificados)} cenário(s) não "
                  "verificado(s)): o retorno NÃO diz \"card aprovado\". Revise o relatorio-dev.md e diga, em cada "
                  "cenário da lista, o que faltaria para medi-lo.")
        else:
            print("Card aprovado: nenhuma falha, divergência, confirmação pendente, observação, padronização nem "
                  "item de responsividade. Revise o relatorio-dev.md: diga em cada ☑ o que se viu (no lugar de "
                  "\"corrigido.\") e, na última frase, o que ficou fora do teste.")
        return
    if retorno:
        saida += ["", retorno]
        if pads or itens:
            saida += ["", "Abaixo, o que ainda precisa de ajuste."]
    else:
        do_checklist = corrigido_do_checklist(origem, numeracao)
        if do_checklist:
            linhas, resolvidos, total = do_checklist
            a_ajustar = len(itens)
            saida += [""] + linhas + ["", f"{resolvidos} dos {total} pontos estão resolvidos.", "",
                                      f"**O que precisa ser ajustado ({a_ajustar} ponto{'s' if a_ajustar != 1 else ''})**"]
    if pads:
        # Um bloco só (sem linha em branco no meio): a página de correções e o PDF o mantêm antes dos itens.
        saida += ["", "\n".join(
            ["**Ajustar também conforme o card de padronização** — o mesmo desvio aparece em outras telas; o "
             "padrão a seguir está documentado no item indicado:"]
            + [f"- {limpar(titulo, numeracao)} → {limpar(campos.get('Card de padronização', ''), numeracao)}"
               for _, titulo, campos, _ in pads])]
        # O par de prints de cada PAD logo abaixo do aviso, para o dev entender o ponto sem abrir o #2078 (C19).
        for ident, titulo, _, prints in pads:
            for cabecalho, arquivo, descricao, _ in prints:
                rotulo = legenda(cabecalho) + (f" — {limpar(titulo, numeracao)}" if len(pads) > 1 else "")
                if descricao is not None:
                    saida += ["", f"{rotulo}: {limpar(descricao, numeracao)}"]
                else:
                    saida += mostrar(cabecalho, arquivo, ident, "padronizacao", rotulo)
    for tipo, ident, titulo, campos, prints in itens:
        if tipo != tipo_anterior:
            saida += ["", f"**{SECAO_DO_TIPO[tipo]}**"]
            tipo_anterior = tipo
        saida += ["", f"**{numeracao[ident]}: {limpar(titulo, numeracao)}**"]
        for nome_campo in TIPOS[tipo][2]:
            valor = campos.get(nome_campo)
            if not valor:
                continue
            if nome_campo == "Pergunta":
                valor = re.match(r"[^?]*\??", valor).group(0)
            if nome_campo == "Como reproduzir":
                valor = encurtar_roteiro(valor)
            saida += ["", f"**{nome_campo}:** {limpar(valor, numeracao)}"]
        numero_item = numeracao[ident].split()[-1]
        por_lado = {}
        for cabecalho, arquivo, *_ in prints:
            if arquivo:
                por_lado[cabecalho] = por_lado.get(cabecalho, 0) + 1
        for cabecalho, arquivo, descricao, detalhe in prints:
            if descricao is not None and tipo == "FAL" and cabecalho == "Esperado":
                continue  # o texto do card já está no campo Esperado
            if descricao is not None:
                saida += ["", f"{legenda(cabecalho)}: {limpar(descricao, numeracao)}"]
                continue
            com_legenda = detalhe and por_lado[cabecalho] > 1
            rotulo = legenda(cabecalho) + (f" — {limpar(detalhe, numeracao)}" if com_legenda else "")
            saida += mostrar(cabecalho, arquivo, ident, f"{TIPOS[tipo][1]}-{numero_item}", rotulo)

    destino = origem.with_name("relatorio-dev.md")
    destino.write_text("\n".join(saida).rstrip() + "\n", encoding="utf-8")
    print(f"Gerado: {destino}")
    # Print citado num item que não foi parar em anexos-dev/ (texto alternativo que o leitor não entendeu, por
    # exemplo) iria ao dev como imagem quebrada, sem aviso (CAND-025, promovida em 2026-12-30).
    citados = set()
    for secao, prefixo in (("Falhas", "FAL-"), ("Divergências", "DIV-"), ("A confirmar", "CONF-"),
                           ("Observações", "OBS-"), ("Padronização", "PAD-")):
        for bloco in blocos(secoes.get(secao), prefixo):
            if prefixo == "CONF-" and not DECISAO_PENDENTE.search(bloco):
                continue
            citados.update(re.findall(r"\]\(prints/([^)\s]+)\)", bloco))
    for secao, prefixo in (("Problemas", "RESP-"), ("Ajustes visuais", "VIS-")):
        for bloco in blocos(secoes_resp.get(secao), prefixo):
            citados.update(re.findall(r"\]\(prints/([^)\s]+)\)", bloco))
    faltando = sorted(citados - set(ja_mostrado))
    for arquivo in faltando:
        print(f"ATENÇÃO: o print {arquivo} é citado num item, mas não foi para {PASTA_ANEXOS}/ — confira o texto "
              "alternativo da imagem (barra, colchete) antes de mandar ao dev.", file=sys.stderr)
    print(f"{len(fals)} falha(s) · {len(confs)} pendente(s) de confirmação · {len(obs)} observação(ões)"
          f" · {len(pads)} para o card de padronização · {len(resps)} de responsividade"
          f" · {len(viss)} ajuste(s) visual(is)")
    print(f"{len(anexos)} anexo(s) em {pasta}:")
    for nome in anexos:
        print(f"  {nome}")
    if args.ordem and origem.is_file():
        pares = {}
        for ident, rotulo in numeracao.items():
            pares.setdefault(rotulo, []).append(ident)
        mapa = ", ".join(f"{rotulo} = {' + '.join(sorted(ids))}" for rotulo, ids in
                         sorted(pares.items(), key=lambda par: par[0].split()[-1]))
        linha = f"relatório do dev na ordem de uso (--ordem): {mapa}."
        print(linha)
        bruto = origem.read_text(encoding="utf-8")
        if linha not in bruto:
            data = datetime.date.today().isoformat()
            origem.write_text(bruto.rstrip("\n") + f"\n- {data} — {linha}\n", encoding="utf-8")
            print("Gravado no Histórico do relatorio.md.")


if __name__ == "__main__":
    main()
