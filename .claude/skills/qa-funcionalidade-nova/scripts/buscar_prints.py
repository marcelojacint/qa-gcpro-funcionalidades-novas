#!/usr/bin/env python3
"""Lista os prints recentes que o testador pode ter tirado para a validação.

Uso:
    python buscar_prints.py                       # últimos 60 minutos
    python buscar_prints.py --minutos 15
    python buscar_prints.py --desde "2026-10-20 14:05" --ate "2026-10-20 14:30"
    python buscar_prints.py --so-entrada          # só entrada/ (e as --pasta), sem pastas pessoais
    python buscar_prints.py --pasta "D:/prints"   # pasta extra (pode repetir)
    python buscar_prints.py --json

Procura em:
  - entrada/ na raiz do repositório (onde o testador pode arrastar arquivos);
  - pasta de capturas do sistema (Windows: a que o Win+Shift+S usa, inclusive
    redirecionada para o OneDrive; macOS: local do screencapture; Linux: Imagens);
  - Área de Trabalho e Downloads.

Quando o nome do arquivo traz a hora da captura ("Captura de tela 2026-10-20 101502",
"Screenshot 2026-10-20 at 10.15.02"), ela é mostrada e usada na ordenação: copiar ou baixar o
arquivo muda a data de modificação, mas não o nome.

Só lista: não copia, não move, não apaga. Só usa a biblioteca padrão.
"""

import argparse
import json
import os
import re
import struct
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

EXTENSOES = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}
DIR_SKILL = Path(__file__).resolve().parent.parent
HORA_NO_NOME = re.compile(r"(\d{4})-(\d{2})-(\d{2})\D{1,6}?(\d{2})[.:h]?(\d{2})[.:m]?(\d{2})")


def raiz_repo():
    # <raiz>/.claude/skills/qa-funcionalidade-nova: a raiz é sempre três níveis acima da skill.
    return DIR_SKILL.parents[2]


def pastas_windows():
    pastas = []
    try:
        import winreg

        chave = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders"
        )
        for nome, sufixo in (
            ("{B7BEDE81-DF94-4682-A7D8-57A52620B86F}", ""),  # pasta "Capturas de Tela" conhecida
            ("My Pictures", "Screenshots"),
            ("My Pictures", "Capturas de Tela"),
            ("Desktop", ""),
            ("{374DE290-123F-4565-9164-39C4925E467B}", ""),  # Downloads
        ):
            try:
                valor, _ = winreg.QueryValueEx(chave, nome)
                pastas.append(Path(os.path.expandvars(valor)) / sufixo)
            except OSError:
                pass
    except ImportError:
        pass
    return pastas


def pastas_macos():
    pastas = []
    try:
        local = subprocess.run(
            ["defaults", "read", "com.apple.screencapture", "location"], capture_output=True, text=True, check=True
        ).stdout.strip()
        if local:
            pastas.append(Path(os.path.expanduser(local)))
    except (OSError, subprocess.CalledProcessError):
        pass
    return pastas


def pastas_linux():
    """Imagens e Área de Trabalho do ~/.config/user-dirs.dirs, com o nome no idioma do sistema.

    No Fedora em português o GNOME grava em "Imagens/Capturas de tela" (t minúsculo); o Linux
    diferencia maiúsculas, então os nomes fixos da lista geral não bastam.
    """
    pastas = []
    try:
        conteudo = (Path.home() / ".config" / "user-dirs.dirs").read_text(encoding="utf-8")
    except OSError:
        return pastas
    for chave, valor in re.findall(r'^XDG_(PICTURES|DESKTOP)_DIR="(.+)"$', conteudo, re.MULTILINE):
        pasta = Path(valor.replace("$HOME", str(Path.home())))
        if chave == "PICTURES":
            pastas += [pasta / "Capturas de tela", pasta / "Screenshots", pasta]
        else:
            pastas.append(pasta)
    return pastas


def pastas_candidatas(extras, so_entrada):
    casa = Path.home()
    pastas = [raiz_repo() / "entrada", *map(Path, extras)]
    if so_entrada:
        return [p for p in pastas if p.is_dir()]
    if sys.platform == "win32":
        pastas += pastas_windows()
    elif sys.platform == "darwin":
        pastas += pastas_macos()
    else:
        pastas += pastas_linux()
    for base in [casa, *casa.glob("OneDrive*")]:
        for relativo in (
            "Pictures/Screenshots", "Imagens/Screenshots", "Imagens/Capturas de Tela", "Pictures/Capturas de Tela",
            "Desktop", "Área de Trabalho", "Downloads",
        ):
            pastas.append(base / relativo)
    vistas, unicas = set(), []
    for pasta in pastas:
        try:
            chave = pasta.resolve()
        except OSError:
            continue
        if chave not in vistas and pasta.is_dir():
            vistas.add(chave)
            unicas.append(pasta)
    return unicas


def dimensoes(caminho):
    """Largura x altura de PNG e JPEG lendo só o cabeçalho; None para outros formatos."""
    try:
        with open(caminho, "rb") as arquivo:
            cabecalho = arquivo.read(26)
            if cabecalho[:8] == b"\x89PNG\r\n\x1a\n":
                return struct.unpack(">II", cabecalho[16:24])
            if cabecalho[:2] == b"\xff\xd8":
                arquivo.seek(2)
                while True:
                    marcador = arquivo.read(2)
                    if len(marcador) < 2 or marcador[0] != 0xFF:
                        return None
                    tamanho = struct.unpack(">H", arquivo.read(2))[0]
                    if 0xC0 <= marcador[1] <= 0xCF and marcador[1] not in (0xC4, 0xC8, 0xCC):
                        altura, largura = struct.unpack(">xHH", arquivo.read(5))
                        return largura, altura
                    arquivo.seek(tamanho - 2, 1)
    except (OSError, struct.error):
        return None
    return None


def hora_no_nome(nome):
    achado = HORA_NO_NOME.search(nome)
    if not achado:
        return None
    try:
        return datetime(*map(int, achado.groups()))
    except ValueError:
        return None


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--desde", help='Data/hora inicial, "AAAA-MM-DD HH:MM"')
    parser.add_argument("--ate", help='Data/hora final, "AAAA-MM-DD HH:MM" (padrão: agora)')
    parser.add_argument("--minutos", type=int, default=60, help="Janela em minutos quando --desde não é informado")
    parser.add_argument("--pasta", action="append", default=[], help="Pasta extra para procurar")
    parser.add_argument("--so-entrada", action="store_true", help="Procura só em entrada/ e nas --pasta")
    parser.add_argument("--json", action="store_true", help="Saída em JSON")
    args = parser.parse_args()

    inicio = datetime.strptime(args.desde, "%Y-%m-%d %H:%M") if args.desde else datetime.now() - timedelta(minutes=args.minutos)
    fim = datetime.strptime(args.ate, "%Y-%m-%d %H:%M") + timedelta(seconds=59) if args.ate else datetime.now()
    pastas = pastas_candidatas(args.pasta, args.so_entrada)

    achados = []
    for pasta in pastas:
        for arquivo in pasta.iterdir():
            if arquivo.suffix.lower() not in EXTENSOES or not arquivo.is_file():
                continue
            modificado = datetime.fromtimestamp(arquivo.stat().st_mtime)
            capturado = hora_no_nome(arquivo.name)
            referencia = capturado or modificado
            if inicio <= referencia <= fim or inicio <= modificado <= fim:
                tamanho = dimensoes(arquivo)
                achados.append({
                    "arquivo": str(arquivo),
                    "hora_no_nome": capturado.strftime("%Y-%m-%d %H:%M:%S") if capturado else None,
                    "modificado": modificado.strftime("%Y-%m-%d %H:%M:%S"),
                    "kb": round(arquivo.stat().st_size / 1024),
                    "dimensoes": f"{tamanho[0]}x{tamanho[1]}" if tamanho else None,
                    "_ordem": referencia,
                })
    achados.sort(key=lambda item: item.pop("_ordem"))

    if args.json:
        print(json.dumps({
            "desde": inicio.isoformat(timespec="minutes"), "ate": fim.isoformat(timespec="minutes"),
            "pastas": [str(p) for p in pastas], "prints": achados,
        }, ensure_ascii=False, indent=2))
        return

    print(f"De {inicio:%Y-%m-%d %H:%M} a {fim:%Y-%m-%d %H:%M} em {len(pastas)} pasta(s):")
    for pasta in pastas:
        print(f"  - {pasta}")
    if not achados:
        print("Nenhuma imagem encontrada na janela.")
        return
    print(f"\n{len(achados)} imagem(ns), em ordem de captura (hora do nome; sem ela, data de modificação):")
    for item in achados:
        hora = item["hora_no_nome"] or f"{item['modificado']}*"
        print(f"  {hora:<20} {item['dimensoes'] or '?':>10}  {item['kb']:>5} KB  {item['arquivo']}")
    if any(not item["hora_no_nome"] for item in achados):
        print("\n* sem hora no nome: vale a data de modificação, que muda se o arquivo foi copiado ou baixado.")


if __name__ == "__main__":
    main()
