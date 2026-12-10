#!/usr/bin/env python3
"""Lista o que mudou no qa-gcpro desde a base de cada cópia registrada em evolucao/sincronia-qa-gcpro.md.

Uso (a partir da raiz do repositório):
    python .claude/skills/qa-manutencao/scripts/conferir_sincronia.py
    python .claude/skills/qa-manutencao/scripts/conferir_sincronia.py --diff     # mostra também o diff de cada origem
    python .claude/skills/qa-manutencao/scripts/conferir_sincronia.py --json

Para cada linha da tabela "Cópias", roda `git log <base>..HEAD -- <origem>` no clone do qa-gcpro (QA_GCPRO_DIR ou
../qa-gcpro). Rode `git -C <qa-gcpro> fetch` e atualize o clone antes: o script não acessa a rede nem altera nada.
Só usa a biblioteca padrão.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]
ARQUIVO = RAIZ / "evolucao" / "sincronia-qa-gcpro.md"


def achar_qa_gcpro():
    for candidato in (os.environ.get("QA_GCPRO_DIR"), RAIZ.parent / "qa-gcpro"):
        if candidato and (Path(candidato) / "padroes-legado").is_dir():
            return Path(candidato).resolve()
    return None


def git(pasta, *args):
    resultado = subprocess.run(["git", "-C", str(pasta), *args], capture_output=True, encoding="utf-8",
                               errors="replace")
    return resultado.returncode, resultado.stdout.strip(), resultado.stderr.strip()


def ler_copias():
    texto = ARQUIVO.read_text(encoding="utf-8")
    secao = re.search(r"^## Cópias\s*$(.*?)(?=^## |\Z)", texto, re.MULTILINE | re.DOTALL)
    copias = []
    for linha in (secao.group(1) if secao else "").splitlines():
        if not linha.startswith("|"):
            continue
        celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
        if len(celulas) < 3 or celulas[0].startswith(("Origem", "---")):
            continue
        origem, copia, base = (c.strip("` ") for c in celulas[:3])
        copias.append({"origem": origem, "copia": copia, "base": base})
    return copias


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--diff", action="store_true", help="Mostra o diff de cada origem desde a base")
    parser.add_argument("--json", action="store_true", help="Saída em JSON")
    args = parser.parse_args()

    qa_gcpro = achar_qa_gcpro()
    if not qa_gcpro:
        sys.exit("qa-gcpro não encontrado: clone ao lado deste repositório ou defina QA_GCPRO_DIR.")
    head = git(qa_gcpro, "rev-parse", "--short", "HEAD")[1]
    resultado = []
    for copia in ler_copias():
        origem = copia["origem"].rstrip("/")
        codigo, saida, erro = git(qa_gcpro, "log", "--format=%h %ad %an — %s", "--date=short",
                                  f"{copia['base']}..HEAD", "--", origem)
        item = {**copia, "commits": saida.splitlines() if codigo == 0 and saida else [],
                "erro": erro if codigo != 0 else None}
        if args.diff and item["commits"]:
            item["diff"] = git(qa_gcpro, "diff", f"{copia['base']}..HEAD", "--", origem)[1]
        resultado.append(item)

    if args.json:
        print(json.dumps({"qa_gcpro": str(qa_gcpro), "head": head, "copias": resultado}, ensure_ascii=False,
                         indent=2))
        return
    print(f"qa-gcpro: {qa_gcpro} (HEAD {head})")
    desatualizadas = [r for r in resultado if r["commits"] or r["erro"]]
    for r in resultado:
        if r["erro"]:
            print(f"\n[ERRO] {r['origem']} — base {r['base']}: {r['erro']}")
        elif r["commits"]:
            print(f"\n[MUDOU] {r['origem']} → {r['copia']} — {len(r['commits'])} commit(s) desde {r['base']}:")
            for linha in r["commits"]:
                print(f"    {linha}")
            if args.diff:
                print(r["diff"])
    if not desatualizadas:
        print("Nenhuma origem mudou desde a base: as cópias estão em dia.")
    else:
        print(f"\n{len(desatualizadas)} de {len(resultado)} cópia(s) com mudança na origem. Decida com o testador o que "
              "trazer; trazido, atualize a Base; não trazido, registre em \"Decisões\".")


if __name__ == "__main__":
    main()
