#!/usr/bin/env python3
"""Confere o responsividade.md e imprime o resultado pelos números e a linha de contagem.

Uso:
    python conferir_responsividade.py validacoes/230-referencia/r1-2026-10-28-victormsl/responsividade.md

Erro (sai com código 1): problema sem severidade válida ou sem campo obrigatório, item sem print, print citado
que não existe, status de checklist inválido, checklist citando RESP/VIS que não existe, e — com a rodada
ENCERRADA — Resultado ou Contagem diferentes do que os números dão.
Aviso: RESP/VIS que nenhuma linha do checklist cita.

Resultado: NÃO CONFORME com ao menos um problema (RESP) ou um ajuste visual (VIS) — os dois voltam o card desde
2026-11-03 (VictorMsL, card 221 r3); INCONCLUSIVO sem nenhum dos dois, mas com item NÃO VERIFICADO (ou checklist
vazio); CONFORME sem nada disso.
Só usa a biblioteca padrão.
"""

import re
import sys
from pathlib import Path

SEVERIDADES = ["ALTA", "MÉDIA", "BAIXA"]
CAMPOS = {
    "RESP": ["Severidade", "Tamanho", "Onde", "Como reproduzir", "Observado", "Esperado"],
    "VIS": ["Tamanho", "Onde", "Como reproduzir", "Observado", "Sugestão ao dev"],
}
SECAO = {"RESP": "Problemas", "VIS": "Ajustes visuais"}
STATUS = re.compile(r"^(CONFORME|PROBLEMA \((RESP-\d+)\)|AJUSTE VISUAL \((VIS-\d+)\)|NÃO VERIFICADO|FORA DO ESCOPO)$")
CAMPO = re.compile(r"^- \*\*(.+?):\*\*\s*(.*)$")
PRINT = re.compile(r"\]\((prints/[^)\s]+)\)")


def secoes(texto):
    partes = re.split(r"^## +(.+?)\s*$", texto, flags=re.MULTILINE)
    return {partes[i]: partes[i + 1] for i in range(1, len(partes) - 1, 2)}


def blocos(corpo, prefixo):
    return [b.strip() for b in re.split(r"^(?=### )", corpo or "", flags=re.MULTILINE) if b.startswith(f"### {prefixo}-")]


def campos_do_bloco(bloco):
    campos, atual = {}, None
    for linha in bloco.splitlines()[1:]:
        achado = CAMPO.match(linha)
        if achado:
            atual = achado.group(1)
            campos[atual] = achado.group(2).strip()
        elif atual and linha.startswith("  ") and linha.strip():
            campos[atual] += " " + linha.strip()
        else:
            atual = None
    return campos


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    arquivo = Path(sys.argv[1])
    if not arquivo.is_file():
        sys.exit(f"Arquivo não encontrado: {arquivo}")
    bruto = arquivo.read_text(encoding="utf-8")
    texto = re.sub(r"<!--.*?-->", "", bruto, flags=re.DOTALL)
    partes = secoes(texto)
    erros, avisos = [], []

    itens = {}
    for tipo in ("RESP", "VIS"):
        for bloco in blocos(partes.get(SECAO[tipo]), tipo):
            achado = re.match(rf"### ({tipo}-\d+)\s*—\s*(.+)", bloco)
            if not achado:
                erros.append(f"Título fora do formato \"### {tipo}-NN — título\": {bloco.splitlines()[0]}")
                continue
            ident = achado.group(1)
            campos = campos_do_bloco(bloco)
            for nome in CAMPOS[tipo]:
                if not campos.get(nome) or campos[nome].startswith("<"):
                    erros.append(f"{ident} sem \"{nome}\".")
            if tipo == "RESP" and campos.get("Severidade") not in SEVERIDADES:
                erros.append(f"{ident}: severidade \"{campos.get('Severidade', '')}\" — use ALTA, MÉDIA ou BAIXA.")
            if not PRINT.search(bloco):
                erros.append(f"{ident} sem print da homolog na tabela.")
            itens[ident] = (tipo, campos.get("Severidade"))

    for caminho in sorted(set(PRINT.findall(texto))):
        if not (arquivo.parent / caminho).is_file():
            erros.append(f"Print citado não existe: {caminho}")

    linhas = [l for l in (partes.get("Checklist") or "").splitlines() if l.startswith("|")][2:]
    citados, total, nao_verificados = set(), 0, 0
    for linha in linhas:
        celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
        status = celulas[-1] if celulas else ""
        achado = STATUS.match(status)
        if not achado:
            erros.append(f"Status inválido no checklist: \"{status}\" ({celulas[0] if celulas else linha})")
            continue
        ref = achado.group(2) or achado.group(3)
        if ref:
            citados.add(ref)
            if ref not in itens:
                erros.append(f"O checklist cita {ref}, que não existe.")
        if status != "FORA DO ESCOPO":
            total += 1
            nao_verificados += status == "NÃO VERIFICADO"
    for ident in itens:
        if ident not in citados:
            avisos.append(f"{ident} não aparece em nenhuma linha do checklist.")

    resp = [s for t, s in itens.values() if t == "RESP"]
    vis = sum(1 for t, _ in itens.values() if t == "VIS")
    por_sev = " · ".join(f"{s}: {resp.count(s)}" for s in SEVERIDADES)
    contagem = (f"{len(resp)} problema(s) ({por_sev}) · {vis} ajuste(s) visual(is) · "
                f"{total - nao_verificados} de {total} itens verificados")
    if resp or vis:
        resultado = "NÃO CONFORME"
    elif nao_verificados or not total:
        resultado = "INCONCLUSIVO"
    else:
        resultado = "CONFORME"

    status_rodada = re.search(r"^\|\s*Status\s*\|\s*(.*?)\s*\|", bruto, re.MULTILINE)
    if status_rodada and status_rodada.group(1).upper().startswith("ENCERRADA"):
        no_cabecalho = re.search(r"^\|\s*Resultado\s*\|\s*(.*?)\s*\|", bruto, re.MULTILINE)
        if not no_cabecalho or no_cabecalho.group(1) != resultado:
            erros.append(f"Resultado do cabeçalho difere dos números: devia ser {resultado}.")
        if f"**Contagem:** {contagem}" not in bruto:
            erros.append("A linha de contagem do Resumo difere da calculada (abaixo).")

    print(f"Resultado pelos números: {resultado}")
    print(f"**Contagem:** {contagem}")
    for titulo, lista in (("ERROS", erros), ("AVISOS", avisos)):
        if lista:
            print(f"\n{titulo} ({len(lista)}):")
            for item in lista:
                print(f"  - {item}")
    if erros:
        sys.exit(1)
    print("\nOK — nenhum erro." + (" Revise os avisos." if avisos else ""))


if __name__ == "__main__":
    main()
