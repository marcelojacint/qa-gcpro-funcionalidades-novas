#!/usr/bin/env python3
"""Cria ou retoma o responsividade.md de uma rodada de validação.

Uso:
    # chamada pela qa-funcionalidade-nova, na pasta da rodada que já existe:
    python iniciar_responsividade.py --pasta validacoes/230-referencia/r1-2026-10-28-victormsl

    # sozinha: usa a rodada mais recente do testador para o card e a tela (ou cria a r1, se não houver):
    python iniciar_responsividade.py --card 230 --tela "Referência" [--homolog "https://homolog..."]

Card, tela, rodada e homolog vêm do cabeçalho do relatorio.md da validação, quando ele existe. Imprime um JSON
com a ação ("criada", "retomada" ou "encerrada"), os caminhos e a responsividade da rodada anterior do card,
se houver (reteste). Só usa a biblioteca padrão.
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
MODELO = DIR_SKILL / "assets" / "modelo-responsividade.md"
RAIZ = DIR_SKILL.parents[2]


def slug(texto):
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-zA-Z0-9]+", "-", texto).strip("-").lower()


def git(*args):
    try:
        return subprocess.run(["git", *args], cwd=DIR_SKILL, capture_output=True, encoding="utf-8",
                              errors="replace", check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def cabecalho(arquivo):
    campos = {}
    if arquivo.is_file():
        texto = arquivo.read_text(encoding="utf-8")
        for chave in ("Card", "Tela", "Testador", "Data", "Rodada", "Homolog", "Status"):
            achado = re.search(rf"^\|\s*{chave}\s*\|\s*(.*?)\s*\|\s*$", texto, re.MULTILINE)
            if achado:
                campos[chave] = achado.group(1)
    return campos


def numero_rodada(pasta):
    achado = re.match(r"r(\d+)-", pasta.name)
    return int(achado.group(1)) if achado else 0


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pasta", help="Pasta da rodada (a da validação, quando chamada por ela)")
    parser.add_argument("--card", help="Número do card, quando não há --pasta")
    parser.add_argument("--tela", help="Nome da tela, quando não há --pasta")
    parser.add_argument("--homolog", default="", help="URL da homolog, se o relatorio.md não tiver")
    parser.add_argument("--testador", default="", help="Sobrescreve o nome vindo do git config user.name")
    args = parser.parse_args()

    testador_nome = (args.testador or git("config", "user.name") or os.environ.get("USERNAME")
                     or os.environ.get("USER") or "testador")
    testador = slug(testador_nome) or "testador"
    hoje = date.today().isoformat()

    if args.pasta:
        pasta = Path(args.pasta)
        if not pasta.is_absolute():
            pasta = RAIZ / pasta
    else:
        if not (args.card and args.tela):
            parser.error("informe --pasta, ou --card e --tela")
        card = re.sub(r"\D", "", args.card) or slug(args.card)
        pasta_card = RAIZ / "validacoes" / f"{card}-{slug(args.tela)}"
        do_testador = re.compile(rf"-{re.escape(testador)}(-\d+)?$")
        rodadas = sorted((p for p in pasta_card.glob("r*-*") if p.is_dir()), key=numero_rodada)
        minhas = [p for p in rodadas if do_testador.search(p.name)]
        if minhas:
            pasta = minhas[-1]
        else:
            proxima = (numero_rodada(rodadas[-1]) + 1) if rodadas else 1
            pasta = pasta_card / f"r{proxima}-{hoje}-{testador}"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "prints").mkdir(exist_ok=True)

    arquivo = pasta / "responsividade.md"
    paridade = cabecalho(pasta / "relatorio.md")
    anteriores = sorted((p for p in pasta.parent.glob("r*-*") if p.is_dir() and numero_rodada(p) < numero_rodada(pasta)
                         and (p / "responsividade.md").is_file()), key=numero_rodada)
    contexto = {
        "pasta": str(pasta),
        "responsividade": str(arquivo),
        "prints": str(pasta / "prints"),
        "relatorio_validacao": str(pasta / "relatorio.md") if paridade else None,
        "rodada_anterior": str(anteriores[-1] / "responsividade.md") if anteriores else None,
        "testador_nome": testador_nome,
    }

    if arquivo.is_file():
        status = cabecalho(arquivo).get("Status", "")
        acao = "retomada" if status.upper().startswith("EM ANDAMENTO") else "encerrada"
        print(json.dumps({"acao": acao, "status": status, **contexto}, ensure_ascii=False, indent=2))
        return

    rodada = paridade.get("Rodada") or f"r{numero_rodada(pasta) or 1}"
    valores = {
        "CARD": paridade.get("Card") or (re.sub(r"\D", "", args.card or "") or "?"),
        "TELA": paridade.get("Tela") or args.tela or "?",
        "TESTADOR": testador_nome,
        "DATA": hoje,
        "RODADA": rodada,
        "HOMOLOG": paridade.get("Homolog") or args.homolog,
    }
    texto = MODELO.read_text(encoding="utf-8")
    for chave, valor in valores.items():
        texto = texto.replace("{{" + chave + "}}", valor)
    arquivo.write_text(texto, encoding="utf-8")
    print(json.dumps({"acao": "criada", **contexto}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
