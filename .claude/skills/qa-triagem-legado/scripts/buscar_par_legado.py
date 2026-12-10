#!/usr/bin/env python3
"""Procura se uma parte da funcionalidade nova tem correlação com a legado — no catálogo do qa-gcpro e no local.

Uso (a partir da raiz do repositório):
    python .claude/skills/qa-triagem-legado/scripts/buscar_par_legado.py --onde
    python .claude/skills/qa-triagem-legado/scripts/buscar_par_legado.py --termos "comissão,vendedor,prazo"
    python .claude/skills/qa-triagem-legado/scripts/buscar_par_legado.py --telas
    python .claude/skills/qa-triagem-legado/scripts/buscar_par_legado.py --termos "inventário" --json

--onde   diz onde está o qa-gcpro e se o clone local está atrás do remoto (pelas referências já buscadas: rode
         `git -C <qa-gcpro> fetch` antes, o script não acessa a rede).
--termos procura cada termo (sem diferenciar maiúsculas nem acentos) em:
           - qa-gcpro/padroes-legado/*.md — o que a legado tem e faz, confirmado em validações;
           - os nomes das validações do qa-gcpro (validacoes/<card>-<tela>/) — telas que já tiveram paridade;
           - conhecimento/funcionalidades/*.md e validacoes/ deste repositório — funcionalidades novas já testadas.
         Devolve os arquivos em ordem de quantos termos casaram, com linha e trecho. É ponto de partida: a correlação
         só vale depois de ler o trecho inteiro (e, na dúvida, de confirmar com o testador ou na legado). Só diz se há
         correlação — não compara nada.
--telas  lista as telas que o catálogo da legado já conhece, com o título de cada arquivo.

O qa-gcpro é procurado em --qa-gcpro, depois na variável QA_GCPRO_DIR, depois ao lado deste repositório
(../qa-gcpro). Só lê: não altera nada em nenhum dos dois repositórios. Só usa a biblioteca padrão.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]
MAX_TRECHOS = 4


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return texto.casefold()


def git(pasta, *args):
    try:
        resultado = subprocess.run(["git", "-C", str(pasta), *args], capture_output=True, encoding="utf-8",
                                   errors="replace", check=True)
        return resultado.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def achar_qa_gcpro(explicito):
    candidatos = [explicito, os.environ.get("QA_GCPRO_DIR"), RAIZ.parent / "qa-gcpro"]
    for candidato in candidatos:
        if candidato and (Path(candidato) / "padroes-legado").is_dir():
            return Path(candidato).resolve()
    return None


def situacao_git(pasta):
    ramo = git(pasta, "rev-parse", "--abbrev-ref", "HEAD")
    atras = git(pasta, "rev-list", "--count", f"HEAD..origin/{ramo}") if ramo else ""
    adiante = git(pasta, "rev-list", "--count", f"origin/{ramo}..HEAD") if ramo else ""
    return {
        "branch": ramo or None,
        "head": git(pasta, "rev-parse", "--short", "HEAD") or None,
        "ultimo_commit": git(pasta, "log", "-1", "--format=%ci — %an — %s") or None,
        "atras_do_remoto": int(atras) if atras.isdigit() else None,
        "adiante_do_remoto": int(adiante) if adiante.isdigit() else None,
        "alteracoes_locais": bool(git(pasta, "status", "--porcelain")),
    }


def titulo_do_arquivo(arquivo):
    for linha in arquivo.read_text(encoding="utf-8", errors="replace").splitlines():
        if linha.startswith("# "):
            return linha[2:].strip()
    return arquivo.stem


def procurar(arquivos, termos, origem, raiz_relativa):
    resultados = []
    for arquivo in arquivos:
        linhas = arquivo.read_text(encoding="utf-8", errors="replace").splitlines()
        casados, trechos = set(), []
        nome = normalizar(arquivo.stem.replace("-", " "))
        for termo in termos:
            if termo in nome:
                casados.add(termo)
        for numero, linha in enumerate(linhas, start=1):
            norm = normalizar(linha)
            aqui = [t for t in termos if t in norm]
            if aqui:
                casados.update(aqui)
                if len(trechos) < MAX_TRECHOS:
                    trecho = re.sub(r"\s+", " ", linha.strip())
                    trechos.append({"linha": numero, "trecho": trecho[:220]})
        if casados:
            resultados.append({
                "origem": origem,
                "arquivo": arquivo.relative_to(raiz_relativa).as_posix(),
                "titulo": titulo_do_arquivo(arquivo),
                "termos": sorted(casados),
                "trechos": trechos,
            })
    return resultados


def procurar_nomes(pastas, termos, origem, raiz_relativa):
    resultados = []
    for pasta in pastas:
        nome = normalizar(pasta.name.replace("-", " "))
        casados = [t for t in termos if t in nome]
        if casados:
            resultados.append({"origem": origem, "arquivo": pasta.relative_to(raiz_relativa).as_posix() + "/",
                               "titulo": pasta.name, "termos": sorted(casados), "trechos": []})
    return resultados


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--qa-gcpro", help="Caminho do clone do qa-gcpro (padrão: QA_GCPRO_DIR ou ../qa-gcpro)")
    parser.add_argument("--onde", action="store_true", help="Só diz onde está o qa-gcpro e a situação do clone")
    parser.add_argument("--termos", help='Termos separados por vírgula: "comissão,vendedor"')
    parser.add_argument("--telas", action="store_true", help="Lista as telas do catálogo da legado")
    parser.add_argument("--json", action="store_true", help="Saída em JSON")
    args = parser.parse_args()

    qa_gcpro = achar_qa_gcpro(args.qa_gcpro)

    if args.onde or not (args.termos or args.telas):
        saida = {"qa_gcpro": str(qa_gcpro) if qa_gcpro else None}
        if qa_gcpro:
            saida.update(situacao_git(qa_gcpro))
            saida["geral"] = str(qa_gcpro / "padroes-legado" / "_geral.md")
            saida["padronizacao"] = str(qa_gcpro / "padroes-legado" / "padronizacao.md")
        else:
            saida["aviso"] = ("qa-gcpro não encontrado: clone ao lado deste repositório "
                              "(git clone git@github.com:MsLVictor/qa-gcpro.git) ou defina QA_GCPRO_DIR.")
        print(json.dumps(saida, ensure_ascii=False, indent=2))
        return

    if args.telas:
        if not qa_gcpro:
            sys.exit("qa-gcpro não encontrado (rode com --onde).")
        telas = [{"arquivo": f"padroes-legado/{a.name}", "titulo": titulo_do_arquivo(a)}
                 for a in sorted((qa_gcpro / "padroes-legado").glob("*.md"))]
        if args.json:
            print(json.dumps(telas, ensure_ascii=False, indent=2))
        else:
            for tela in telas:
                print(f"{tela['arquivo']}: {tela['titulo']}")
        return

    termos = [normalizar(t.strip()) for t in args.termos.split(",") if t.strip()]
    if not termos:
        parser.error("--termos vazio")

    resultados = []
    if qa_gcpro:
        resultados += procurar(sorted((qa_gcpro / "padroes-legado").glob("*.md")), termos, "qa-gcpro", qa_gcpro)
        validacoes = qa_gcpro / "validacoes"
        if validacoes.is_dir():
            resultados += procurar_nomes(sorted(p for p in validacoes.iterdir() if p.is_dir()), termos,
                                         "qa-gcpro (validação de paridade)", qa_gcpro)
    locais = RAIZ / "conhecimento" / "funcionalidades"
    if locais.is_dir():
        resultados += procurar(sorted(p for p in locais.glob("*.md") if p.name != "README.md"), termos,
                               "este repositório (catálogo)", RAIZ)
    validacoes_locais = RAIZ / "validacoes"
    if validacoes_locais.is_dir():
        resultados += procurar_nomes(sorted(p for p in validacoes_locais.iterdir() if p.is_dir()), termos,
                                     "este repositório (validação)", RAIZ)

    resultados.sort(key=lambda r: (-len(r["termos"]), r["origem"], r["arquivo"]))
    if args.json:
        print(json.dumps({"qa_gcpro": str(qa_gcpro) if qa_gcpro else None, "termos": termos,
                          "resultados": resultados}, ensure_ascii=False, indent=2))
        return

    if not qa_gcpro:
        print("AVISO: qa-gcpro não encontrado — só o catálogo local foi consultado (rode com --onde).\n")
    if not resultados:
        print(f"Nenhum resultado para: {', '.join(termos)}. Sem nada no catálogo não prova que a legado não tem: "
              "pergunte ao testador ou, com o OK dele, olhe a legado.")
        return
    for r in resultados:
        print(f"[{r['origem']}] {r['arquivo']} — {r['titulo']} (termos: {', '.join(r['termos'])})")
        for t in r["trechos"]:
            print(f"    {t['linha']}: {t['trecho']}")
    print("\nLeia o trecho inteiro de cada arquivo antes de dar a parte como COM CORRELAÇÃO ou TROCA DE TELA.")


if __name__ == "__main__":
    main()
