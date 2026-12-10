#!/usr/bin/env python3
"""Diz se a manutenção das skills e dos modelos de teste está devida — a linha que todo encerramento mostra.

Uso (a partir da raiz do repositório):
    python .claude/skills/qa-manutencao/scripts/manutencao_devida.py
    python .claude/skills/qa-manutencao/scripts/manutencao_devida.py --json

Gatilhos (evolucao/README.md):
  - 5 ou mais rodadas (linhas MISTA ou NOVA em evolucao/metricas.md) desde a "Última auditoria" de candidatos.md;
  - candidato CONFIRMADO esperando a manutenção;
  - dimensão do débito de cobertura (aprendizados.md) com 3 ou mais rodadas sem medir;
  - item em aberto ("- [ ]") num plano de evolucao/planos/;
  - cópia do qa-gcpro com mudança na origem desde a base (conferir_sincronia.py; só se o qa-gcpro estiver clonado).
Imprime uma linha por gatilho aceso e uma linha final; sem gatilho, "nada devido". Só lê. Só usa a biblioteca padrão.
"""

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conferir_sincronia  # noqa: E402

RAIZ = Path(__file__).resolve().parents[4]
EVOLUCAO = RAIZ / "evolucao"
LIMITE_RODADAS = 5
LIMITE_DEBITO = 3


def ler(arquivo):
    try:
        return arquivo.read_text(encoding="utf-8")
    except OSError:
        return ""


def linhas_tabela(texto):
    for linha in texto.splitlines():
        if linha.startswith("|"):
            celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
            if celulas and not re.fullmatch(r":?-{3,}:?", celulas[0]):
                yield celulas


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--json", action="store_true", help="Saída em JSON")
    args = parser.parse_args()

    # Os blocos de código (o modelo de candidato) não contam.
    candidatos = re.sub(r"```.*?```", "", ler(EVOLUCAO / "candidatos.md"), flags=re.DOTALL)
    auditoria = re.search(r"^Última auditoria:\s*(\d{4}-\d{2}-\d{2})", candidatos, re.MULTILINE)
    data_auditoria = date.fromisoformat(auditoria.group(1)) if auditoria else None
    confirmados = re.findall(r"^### (CAND-\d+).*\n(?:(?!### ).*\n)*?- \*\*Estado:\*\*\s*CONFIRMADO", candidatos,
                             re.MULTILINE)
    ativos = len(re.findall(r"^- \*\*Estado:\*\*\s*CANDIDATO", candidatos, re.MULTILINE))

    rodadas = 0
    for celulas in linhas_tabela(ler(EVOLUCAO / "metricas.md")):
        if len(celulas) < 5 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", celulas[0]):
            continue
        if not celulas[4].upper().startswith(("MISTA", "NOVA")):
            continue
        if data_auditoria is None or date.fromisoformat(celulas[0]) > data_auditoria:
            rodadas += 1

    debito = []
    secao = re.search(r"^## Débito de cobertura\s*$(.*?)(?=^## |\Z)", ler(EVOLUCAO / "aprendizados.md"),
                      re.MULTILINE | re.DOTALL)
    for celulas in linhas_tabela(secao.group(1) if secao else ""):
        if len(celulas) >= 3:
            numero = re.match(r"\**(\d+)", celulas[2])
            if numero and int(numero.group(1)) >= LIMITE_DEBITO:
                debito.append(f"{celulas[0]} ({numero.group(1)} rodadas)")

    planos = {}
    for plano in sorted((EVOLUCAO / "planos").glob("PLANO-*.md")):
        abertos = re.findall(r"^\s*- \[ \]\s*(.+)$", ler(plano), re.MULTILINE)
        if abertos:
            planos[plano.name] = abertos

    sincronia = None
    if conferir_sincronia.achar_qa_gcpro():
        qa = conferir_sincronia.achar_qa_gcpro()
        mudaram = []
        for copia in conferir_sincronia.ler_copias():
            codigo, saida, _ = conferir_sincronia.git(qa, "log", "--oneline", f"{copia['base']}..HEAD", "--",
                                                       copia["origem"].rstrip("/"))
            if codigo != 0 or saida:
                mudaram.append(copia["origem"])
        sincronia = mudaram

    gatilhos = []
    if rodadas >= LIMITE_RODADAS:
        desde = f"desde a auditoria de {data_auditoria}" if data_auditoria else "e nenhuma auditoria ainda"
        gatilhos.append(f"{rodadas} rodadas registradas {desde} → auditoria dos candidatos")
    if confirmados:
        gatilhos.append(f"candidato(s) CONFIRMADO(s) esperando promoção: {', '.join(confirmados)}")
    if debito:
        gatilhos.append("débito de cobertura vencido: " + "; ".join(debito))
    for nome, abertos in planos.items():
        gatilhos.append(f"{nome}: {len(abertos)} item(ns) em aberto — {abertos[0]}")
    if sincronia:
        gatilhos.append(f"{len(sincronia)} cópia(s) do qa-gcpro com mudança na origem: {', '.join(sincronia)}")

    if args.json:
        print(json.dumps({"rodadas_desde_auditoria": rodadas, "ultima_auditoria": str(data_auditoria or ""),
                          "candidatos_ativos": ativos, "confirmados": confirmados, "debito_vencido": debito,
                          "planos_abertos": planos, "copias_desatualizadas": sincronia,
                          "gatilhos": gatilhos}, ensure_ascii=False, indent=2))
        return
    for gatilho in gatilhos:
        print(f"- {gatilho}")
    if gatilhos:
        print(f"Manutenção devida ({len(gatilhos)} gatilho(s)) — peça \"manutenção das skills\" quando puder.")
    else:
        situacao = "qa-gcpro não clonado: sincronia não conferida" if sincronia is None else "cópias em dia"
        print(f"Manutenção: nada devido ({rodadas} rodada(s) desde a última auditoria, {ativos} candidato(s) "
              f"ativo(s), {situacao}).")


if __name__ == "__main__":
    main()
