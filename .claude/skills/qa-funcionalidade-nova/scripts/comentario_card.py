#!/usr/bin/env python3
"""Monta o comentário de resultado que o agente publica no card do Azure DevOps no fim da rodada.

Uso (a partir da raiz do repositório, depois do gerar_relatorio_dev.py e do preparar_entrega_dev.py --sempre-pdf):
    python .claude/skills/qa-funcionalidade-nova/scripts/comentario_card.py validacoes/3101-aprovacao-de-pedido/r1-2026-12-10-fulano/relatorio.md

Grava comentario-card.md na pasta da rodada: na primeira linha, o resultado — APROVADO, REPROVADO ou INCONCLUSIVO,
somando a validação e a responsividade (o card volta se qualquer uma sair NÃO CONFORME) —; depois, o texto do
relatorio-dev.md, que na reprovação detalha cada item (onde, como reproduzir, esperado, observado). O MCP do Azure
publica só texto: cada print vira a referência ao arquivo dentro do PDF da rodada (card-<N>-<data>-R<rodada>.pdf),
que o testador anexa ao card. Imprime o caminho, o resultado e o tamanho. Só usa a biblioteca padrão.
"""

import argparse
import re
import sys
from pathlib import Path

RESULTADO_NO_CARD = {"CONFORME": "APROVADO", "NÃO CONFORME": "REPROVADO", "INCONCLUSIVO": "INCONCLUSIVO"}
IMAGEM = re.compile(r"^!\[[^\]]*\]\((?:anexos-dev/)?([^)]+)\)\s*$")


def campo(texto, nome):
    achado = re.search(rf"^\|\s*{re.escape(nome)}\s*\|\s*(.*?)\s*\|\s*$", texto, re.MULTILINE)
    return achado.group(1).strip() if achado else ""


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("relatorio", help="Caminho do relatorio.md da rodada")
    args = parser.parse_args()

    relatorio = Path(args.relatorio)
    pasta = relatorio.parent
    texto = relatorio.read_text(encoding="utf-8")
    if campo(texto, "Status").upper() != "ENCERRADA":
        sys.exit("O relatório não está ENCERRADA: rode o conferir_relatorio.py e encerre antes de publicar.")
    dev = pasta / "relatorio-dev.md"
    if not dev.is_file():
        sys.exit("relatorio-dev.md não encontrado: rode o gerar_relatorio_dev.py antes.")

    resultados = [campo(texto, "Resultado").upper()]
    responsividade = pasta / "responsividade.md"
    if responsividade.is_file():
        resultados.append(campo(responsividade.read_text(encoding="utf-8"), "Resultado").upper())
    if "NÃO CONFORME" in resultados:
        resultado = "REPROVADO"
    elif "INCONCLUSIVO" in resultados or any(r not in RESULTADO_NO_CARD for r in resultados):
        resultado = "INCONCLUSIVO"
    else:
        resultado = "APROVADO"

    pdfs = sorted(pasta.glob("card-*-R*.pdf"), key=lambda p: p.stat().st_mtime)
    pdf = pdfs[-1].name if pdfs else None
    linhas = []
    for linha in dev.read_text(encoding="utf-8").splitlines():
        imagem = IMAGEM.match(linha.strip())
        if imagem:
            onde = f"no PDF anexo {pdf}" if pdf else "nos anexos da rodada"
            linhas.append(f"_(print {imagem.group(1)} — {onde})_")
        else:
            linhas.append(linha)

    card, nome = campo(texto, "Card"), campo(texto, "Funcionalidade") or campo(texto, "Tela")
    rodada = (campo(texto, "Rodada") or "r1").split(" ")[0]
    cabeca = f"**QA — card {card} · {nome} · rodada {rodada}: {resultado}**"
    saida = pasta / "comentario-card.md"
    saida.write_text(cabeca + "\n\n" + "\n".join(linhas).strip() + "\n", encoding="utf-8")
    tamanho = len(saida.read_text(encoding="utf-8"))
    print(f"Gerado: {saida}")
    print(f"Resultado no card: {resultado} · {tamanho:,} caracteres".replace(",", "."))
    if not pdf and resultado != "APROVADO":
        print("AVISO: nenhum card-*-R*.pdf na pasta — rode o preparar_entrega_dev.py --sempre-pdf para os prints "
              "irem no anexo.")


if __name__ == "__main__":
    main()
