#!/usr/bin/env python3
"""Deixa um print pronto para colar num comentário do Azure DevOps.

Importado por gerar_pagina_dev.py, gerar_pagina_padronizacao.py e preparar_entrega_dev.py.

O limite de 1 MB do comentário não é o único: colado em base64, o print acima de ~64 KB chega vazio (`<img>` sem
`src`), sem aviso nenhum. Por isso o print se reduz até caber na META, na ordem que menos prejudica a leitura: menos
cores, depois 1280 px de largura. Não desce de 32 cores: com 8, o valor da divergência ficou ilegível (2078 r2), e
aí o certo é recortar o print no ponto. O vermelho do contorno é repintado, para não sumir com a paleta menor. Só a
cópia embutida muda: os originais em anexos-dev/ e prints/ continuam como estão. (C24)
"""
import base64
import io
from pathlib import Path

META = 45 * 1024  # caracteres em base64; folga para o limite abaixo
LIMITE = 64 * 1024  # acima disto, o Azure descarta o print colado
LARGURA = 1280
TENTATIVAS = ((None, 256), (None, 128), (LARGURA, 256), (LARGURA, 128),
              (None, 64), (LARGURA, 64), (None, 32), (LARGURA, 32))
VERMELHO = (224, 0, 0)


def _em_base64(dados):
    return len(dados) * 4 // 3 + 4


def _png_reduzido(im, largura, cores, Image, ImageChops):
    """PNG com a paleta de `cores`, reservando uma cor para o vermelho do contorno, quando há."""
    if largura and im.width > largura:
        im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
    canais = im.split()
    mascara = ImageChops.multiply(
        ImageChops.multiply(canais[0].point(lambda v: 255 if v >= 180 else 0),
                            canais[1].point(lambda v: 255 if v <= 50 else 0)),
        canais[2].point(lambda v: 255 if v <= 50 else 0))
    tem_vermelho = mascara.getbbox() is not None
    paleta = im.quantize(cores - 1 if tem_vermelho else cores, method=Image.Quantize.MEDIANCUT)
    if tem_vermelho:
        cor = paleta.getpalette()
        indice = len(cor) // 3
        paleta.putpalette(cor + list(VERMELHO))
        paleta.paste(indice, mask=mascara)
    buf = io.BytesIO()
    paleta.save(buf, "PNG", optimize=True)
    return buf.getvalue()


def print_para_colar(caminho, largura_max=None, originais=False):
    """Devolve (data URI, aviso). O aviso é None quando o print cabe sem perda que mereça conferir."""
    caminho = Path(caminho)
    bruto = caminho.read_bytes()
    tipo = "jpeg" if caminho.suffix.lower() in (".jpg", ".jpeg") else "png"
    try:
        from PIL import Image, ImageChops
    except ImportError:
        Image = ImageChops = None

    dados, passo = bruto, "o original"
    if Image and not originais:
        with Image.open(caminho) as aberto:
            im = aberto.convert("RGB")
        if largura_max and im.width > largura_max:
            im = im.resize((largura_max, round(im.height * largura_max / im.width)), Image.LANCZOS)
        feitas = set()
        for largura, cores in TENTATIVAS:
            efetiva = largura if largura and im.width > largura else None
            if (efetiva, cores) in feitas:
                continue
            feitas.add((efetiva, cores))
            novo = _png_reduzido(im, efetiva, cores, Image, ImageChops)
            passo_novo = f"{efetiva} px e {cores} cores" if efetiva else f"{cores} cores"
            # O original fica só se for menor que a paleta de 256 e couber na meta
            if cores == 256 and efetiva is None and tipo == "png" and len(bruto) <= len(novo) \
                    and _em_base64(bruto) <= META:
                break
            dados, tipo, passo = novo, "png", passo_novo
            if _em_base64(dados) <= META:
                break

    tamanho = _em_base64(dados)
    kb = tamanho // 1024
    if tamanho > LIMITE:
        aviso = (f"ATENÇÃO: {caminho.name} fica com {kb} KB em base64 usando {passo}, e o Azure descarta print colado "
                 f"acima de ~{LIMITE // 1024} KB: recorte-o no ponto e gere de novo.")
    elif tamanho > META:
        aviso = (f"ATENÇÃO: {caminho.name} fica com {kb} KB em base64 usando {passo}, perto do limite de "
                 f"~{LIMITE // 1024} KB do Azure: prefira recortá-lo no ponto.")
    elif Image and not originais and passo not in ("o original", "256 cores"):
        if largura_max and passo == f"{largura_max} px e 256 cores":
            aviso = None
        else:
            aviso = f"{caminho.name}: reduzido a {passo} ({kb} KB em base64) para caber no Azure; confira se continua legível."
    else:
        aviso = None
    return f"data:image/{tipo};base64," + base64.b64encode(dados).decode("ascii"), aviso
