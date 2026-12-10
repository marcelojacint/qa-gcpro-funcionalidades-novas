#!/usr/bin/env python3
"""Recorta e amplia um trecho de print para ler detalhe miúdo (asterisco, hífen, acento, máscara).

Uso:
    python recortar_print.py <print.png> <saida.png> --regiao 0.5,0,0.5,0.3 [--zoom 2]
    python recortar_print.py <print.png> <saida.png> --px 960,0,960,320 [--zoom 2]

--regiao usa frações da imagem (x, y, largura, altura, de 0 a 1) — o jeito prático quando você
só sabe "canto superior direito". --px usa pixels da imagem original.

Usa Pillow se estiver instalado; no Windows sem Pillow, o System.Drawing do PowerShell; nos demais
casos, decodifica o PNG só com a biblioteca padrão (mais lento em print grande; JPEG não suportado).
"""

import argparse
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path

CANAIS = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}


def ler_png(caminho):
    dados = Path(caminho).read_bytes()
    if dados[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("não é PNG (para JPEG, instale Pillow ou use o Windows)")
    pos, idat, extras, cabecalho = 8, [], [], None
    while pos < len(dados):
        tamanho, tipo = struct.unpack(">I4s", dados[pos:pos + 8])
        corpo = dados[pos + 8:pos + 8 + tamanho]
        if tipo == b"IHDR":
            cabecalho = struct.unpack(">IIBBBBB", corpo)
        elif tipo == b"IDAT":
            idat.append(corpo)
        elif tipo in (b"PLTE", b"tRNS"):
            extras.append((tipo, corpo))
        elif tipo == b"IEND":
            break
        pos += 12 + tamanho
    largura, altura, profundidade, cor, _, _, entrelacado = cabecalho
    if profundidade < 8 or entrelacado:
        raise ValueError("PNG com menos de 8 bits por canal ou entrelaçado não é suportado sem Pillow")
    return largura, altura, profundidade, cor, extras, zlib.decompress(b"".join(idat))


def desfiltrar(bruto, largura, bpp, ate_linha, ate_byte):
    """Desfaz os filtros do PNG só até onde o recorte precisa (linhas e bytes à esquerda dele)."""
    passo = largura * bpp
    anterior, linhas = bytearray(passo), []
    for y in range(ate_linha):
        inicio = y * (passo + 1)
        tipo, linha = bruto[inicio], bytearray(bruto[inicio + 1:inicio + 1 + passo])
        if tipo == 1:
            for i in range(bpp, ate_byte):
                linha[i] = (linha[i] + linha[i - bpp]) & 0xFF
        elif tipo == 2:
            for i in range(ate_byte):
                linha[i] = (linha[i] + anterior[i]) & 0xFF
        elif tipo == 3:
            for i in range(ate_byte):
                esquerda = linha[i - bpp] if i >= bpp else 0
                linha[i] = (linha[i] + ((esquerda + anterior[i]) >> 1)) & 0xFF
        elif tipo == 4:
            for i in range(ate_byte):
                a = linha[i - bpp] if i >= bpp else 0
                b = anterior[i]
                c = anterior[i - bpp] if i >= bpp else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                linha[i] = (linha[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 0xFF
        linhas.append(linha)
        anterior = linha
    return linhas


def gravar_png(caminho, largura, altura, profundidade, cor, extras, linhas):
    def bloco(tipo, corpo):
        return struct.pack(">I", len(corpo)) + tipo + corpo + struct.pack(">I", zlib.crc32(tipo + corpo) & 0xFFFFFFFF)

    cru = b"".join(b"\x00" + bytes(linha) for linha in linhas)
    saida = b"\x89PNG\r\n\x1a\n" + bloco(b"IHDR", struct.pack(">IIBBBBB", largura, altura, profundidade, cor, 0, 0, 0))
    for tipo, corpo in extras:
        saida += bloco(tipo, corpo)
    saida += bloco(b"IDAT", zlib.compress(cru, 6)) + bloco(b"IEND", b"")
    Path(caminho).write_bytes(saida)


def recortar_puro(origem, destino, caixa, zoom):
    largura, altura, profundidade, cor, extras, bruto = ler_png(origem)
    x, y, w, h = caixa(largura, altura)
    bpp = CANAIS[cor] * profundidade // 8
    linhas = desfiltrar(bruto, largura, bpp, y + h, (x + w) * bpp)
    saida = []
    for linha in linhas[y:y + h]:
        trecho = linha[x * bpp:(x + w) * bpp]
        if zoom > 1:
            trecho = b"".join(bytes(trecho[i:i + bpp]) * zoom for i in range(0, len(trecho), bpp))
        saida.extend([trecho] * zoom)
    gravar_png(destino, w * zoom, h * zoom, profundidade, cor, extras, saida)
    return largura, altura, (x, y, w, h)


def recortar_pillow(origem, destino, caixa, zoom):
    from PIL import Image

    with Image.open(origem) as imagem:
        largura, altura = imagem.size
        x, y, w, h = caixa(largura, altura)
        recorte = imagem.crop((x, y, x + w, y + h))
        if zoom > 1:
            recorte = recorte.resize((w * zoom, h * zoom), Image.NEAREST)
        recorte.save(destino, "PNG")
    return largura, altura, (x, y, w, h)


def recortar_powershell(origem, destino, caixa, zoom):
    def aspas(texto):
        return "'" + str(Path(texto).resolve()).replace("'", "''") + "'"

    def rodar(script):
        return subprocess.run(
            ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script],
            capture_output=True, text=True, check=True,
        ).stdout.strip()

    carregar = f"Add-Type -AssemblyName System.Drawing; $img = [System.Drawing.Image]::FromFile({aspas(origem)}); "
    largura, altura = map(int, rodar(carregar + "\"$($img.Width) $($img.Height)\"; $img.Dispose()").split())
    x, y, w, h = caixa(largura, altura)
    rodar(
        carregar
        + f"$bmp = New-Object System.Drawing.Bitmap {w * zoom}, {h * zoom}; "
        + "$g = [System.Drawing.Graphics]::FromImage($bmp); "
        + "$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::NearestNeighbor; "
        + "$g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::Half; "
        + f"$g.DrawImage($img, (New-Object System.Drawing.Rectangle 0, 0, {w * zoom}, {h * zoom}), "
        + f"(New-Object System.Drawing.Rectangle {x}, {y}, {w}, {h}), [System.Drawing.GraphicsUnit]::Pixel); "
        + f"$bmp.Save({aspas(destino)}, [System.Drawing.Imaging.ImageFormat]::Png); $g.Dispose(); $bmp.Dispose(); $img.Dispose()"
    )
    return largura, altura, (x, y, w, h)


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("origem")
    parser.add_argument("destino")
    grupo = parser.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--regiao", help="x,y,largura,altura em frações de 0 a 1")
    grupo.add_argument("--px", help="x,y,largura,altura em pixels")
    parser.add_argument("--zoom", type=int, default=2, help="Ampliação inteira (padrão 2)")
    args = parser.parse_args()

    valores = [float(v) for v in (args.regiao or args.px).split(",")]
    if len(valores) != 4:
        parser.error("informe 4 valores: x,y,largura,altura")

    def caixa(largura, altura):
        if args.regiao:
            x, y, w, h = valores[0] * largura, valores[1] * altura, valores[2] * largura, valores[3] * altura
        else:
            x, y, w, h = valores
        x, y = max(0, int(x)), max(0, int(y))
        w, h = max(1, min(int(w), largura - x)), max(1, min(int(h), altura - y))
        return x, y, w, h

    Path(args.destino).parent.mkdir(parents=True, exist_ok=True)
    try:
        import PIL  # noqa: F401
        motor = recortar_pillow
    except ImportError:
        motor = recortar_powershell if sys.platform == "win32" and shutil.which("powershell.exe") else recortar_puro

    largura, altura, (x, y, w, h) = motor(args.origem, args.destino, caixa, max(1, args.zoom))
    print(f"Original {largura}x{altura}; recorte x={x} y={y} {w}x{h}; zoom {args.zoom}x -> {args.destino}")


if __name__ == "__main__":
    main()
