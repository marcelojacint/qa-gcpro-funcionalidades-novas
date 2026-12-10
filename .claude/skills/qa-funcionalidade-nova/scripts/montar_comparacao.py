#!/usr/bin/env python3
"""Monta a imagem de comparação de um achado: legado e homolog lado a lado, recortadas no ponto, com título em cada parte.

Uso (a partir da raiz do repositório):
    python .claude/skills/qa-funcionalidade-nova/scripts/montar_comparacao.py <saida.png> --titulo "Achado 1 — ..." \
        --legado <print> --recorte-legado 353,340,1553,525 --homolog <print> --recorte-homolog 590,585,1590,745 --abrir

Com mais de uma linha (janela, carrinho, modo lista), ou no #2078, use --config <arquivo.json>:
    {"titulo": "Achado 1 — ...", "linhas": [
      {"rotulo": "Janela do produto 147043 — digitar 5",
       "legado":  {"print": "prints/P29-legado-x.png",  "recorte": [353, 340, 1553, 525]},
       "homolog": {"print": "prints/P29-homolog-x.png", "recorte": [590, 585, 1590, 745],
                   "contornos": [[1306, 624, 1574, 674]], "legenda": "falta a máscara"}}]}

Grave em comparacoes/ da pasta da validação. Cada lado de uma linha é "legado", "padrao" (o lado do padrão no #2078) ou
"homolog"; vale um lado só. "recorte" e "contornos" são [x0, y0, x1, y1] em pixels do print; sem "recorte", vai o print
inteiro. "legenda" diz o que falta e onde. "empilhado": true põe um lado sobre o outro (recorte muito largo). Deixe no
recorte o que identifica a tela e o registro (título, código): o testador precisa ver que é a mesma tela.

Painéis — o estilo padrão do achado (marcelojacint, 2026-11-04, card 248): telas lado a lado no tamanho real, cada uma com
título, explicação curta e moldura vermelha (o problema) ou verde (o modelo a seguir):
    {"titulo": "Achado 1 — ...", "paineis": [
      {"titulo": "1. Depois de arrastar", "texto": "A tela inteira foi junto.", "tipo": "problema",
       "print": "prints/R16-homolog-x.png", "recorte": [0, 72, 390, 844], "contornos": [[...]], "zoom": 1.5},
      {"titulo": "2. Pesquisa", "texto": "Só a tabela deslizou. É o pedido.", "tipo": "modelo", "print": "prints/R03-homolog-y.png"}]}
"tipo" é "problema", "modelo" ou "neutro". Use "linhas" quando o recorte for largo demais para ficar lado a lado.

--abrir abre a imagem no editor (`code -r`): no chat da extensão do VS Code, a imagem embutida com ![...](...) não
aparece para o testador. Precisa do Pillow. (C30)
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

LARGURA = 900
MARGEM = 16
NOMES = {"legado": ("LEGADO", (190, 0, 0)), "padrao": ("PADRÃO", (190, 0, 0)), "homolog": ("HOMOLOG", (0, 90, 170))}
VERMELHO = (224, 0, 0)
FONTES = ("segoeui.ttf", "arial.ttf", "DejaVuSans.ttf", "LiberationSans-Regular.ttf",
          "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf",
          "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
          "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", "/Library/Fonts/Arial.ttf")


def fonte(ImageFont, tamanho):
    """Fonte com acentos e seta. A fonte embutida do Pillow não tem: o título sairia com quadradinhos."""
    candidatas = list(FONTES)
    if shutil.which("fc-match"):
        achada = subprocess.run(["fc-match", "-f", "%{file}", "sans"], capture_output=True, text=True).stdout.strip()
        if achada:
            candidatas.append(achada)
    for nome in candidatas:
        try:
            return ImageFont.truetype(nome, tamanho)
        except OSError:
            continue
    print("Aviso: nenhuma fonte com acentos encontrada; os títulos podem sair sem acento.")
    return ImageFont.load_default()


def caixa(texto):
    valores = [int(v) for v in texto.split(",")]
    if len(valores) != 4:
        sys.exit(f"Recorte precisa de x0,y0,x1,y1: {texto}")
    return valores


def peca(lado, largura, Image, ImageDraw):
    if not Path(lado["print"]).is_file():
        sys.exit(f"Print não encontrado: {lado['print']}")
    with Image.open(lado["print"]) as aberta:
        im = aberta.convert("RGB")
    desenho = ImageDraw.Draw(im)
    for contorno in lado.get("contornos", []):
        desenho.rectangle(contorno, outline=VERMELHO, width=3)
    if lado.get("recorte"):
        im = im.crop(lado["recorte"])
    escala = min(1.6, largura / im.width)  # amplia recorte pequeno, sem exagerar; reduz o que não cabe na coluna
    return im.resize((int(im.width * escala), int(im.height * escala)), Image.LANCZOS)


def negrito(ImageFont, tamanho):
    for nome in FONTES:
        if "Regular" in nome:
            try:
                return ImageFont.truetype(nome.replace("Regular", "Bold"), tamanho)
            except OSError:
                continue
    return fonte(ImageFont, tamanho)


def quebrar(texto, letra, largura):
    linhas = []
    for bloco in texto.split("\n"):
        atual = ""
        for palavra in bloco.split():
            tentativa = f"{atual} {palavra}".strip()
            if letra.getlength(tentativa) <= largura or not atual:
                atual = tentativa
            else:
                linhas.append(atual)
                atual = palavra
        linhas.append(atual)
    return linhas


def montar_paineis(cfg, saida, Image, ImageDraw, ImageFont):
    """O estilo padrão: telas lado a lado no tamanho real, com título, explicação e moldura pela natureza do painel."""
    cores = {"problema": (200, 0, 0), "modelo": (0, 120, 60), "neutro": (110, 110, 110)}
    margem, largura_min = 24, 300
    titulo_geral, titulo, texto = negrito(ImageFont, 20), negrito(ImageFont, 17), fonte(ImageFont, 15)
    pecas = []
    for painel in cfg["paineis"]:
        if not Path(painel["print"]).is_file():
            sys.exit(f"Print não encontrado: {painel['print']}")
        with Image.open(painel["print"]) as aberta:
            im = aberta.convert("RGB")
        desenho = ImageDraw.Draw(im)
        for contorno in painel.get("contornos", []):
            desenho.rectangle(contorno, outline=VERMELHO, width=3)
        if painel.get("recorte"):
            im = im.crop(painel["recorte"])
        zoom = painel.get("zoom", 1)
        if zoom != 1:
            im = im.resize((int(im.width * zoom), int(im.height * zoom)), Image.LANCZOS)
        largura = max(im.width, largura_min)
        cab = quebrar(painel.get("titulo", ""), titulo, largura), quebrar(painel.get("texto", ""), texto, largura)
        pecas.append((painel, im, largura, cab))
    cabecalho = max(len(a) * 24 + len(b) * 20 for *_, (a, b) in pecas) + 10
    topo = 52 if cfg.get("titulo") else margem
    total = sum(p[2] for p in pecas) + margem * (len(pecas) + 1)
    altura = topo + cabecalho + max(p[1].height for p in pecas) + margem
    tela = Image.new("RGB", (total, altura), "white")
    d = ImageDraw.Draw(tela)
    if cfg.get("titulo"):
        d.text((margem, 14), cfg["titulo"], fill="black", font=titulo_geral)
    x = margem
    for painel, im, largura, (linhas_titulo, linhas_texto) in pecas:
        cor = cores.get(painel.get("tipo", "neutro"), cores["neutro"])
        y = topo
        for linha in linhas_titulo:
            d.text((x, y), linha, fill=cor, font=titulo)
            y += 24
        for linha in linhas_texto:
            d.text((x, y), linha, fill=(40, 40, 40), font=texto)
            y += 20
        y = topo + cabecalho
        tela.paste(im, (x, y))
        d.rectangle((x - 2, y - 2, x + im.width + 1, y + im.height + 1), outline=cor, width=2)
        x += largura + margem
    Path(saida).parent.mkdir(parents=True, exist_ok=True)
    tela.save(saida, optimize=True)
    return tela.size


def montar(cfg, saida):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        sys.exit("Falta o Pillow (pip install pillow). Sem ele, mostre os prints inteiros, com os links.")
    if cfg.get("paineis"):
        return montar_paineis(cfg, saida, Image, ImageDraw, ImageFont)
    titulo, texto = fonte(ImageFont, 22), fonte(ImageFont, 18)
    empilhado = cfg.get("empilhado", False)
    linhas = []
    for linha in cfg["linhas"]:
        lados = [(n, linha[n]) for n in ("legado", "padrao", "homolog") if n in linha]
        if not lados:
            sys.exit('Cada linha precisa de "legado", "padrao" ou "homolog".')
        largura = LARGURA * 2 + MARGEM if empilhado or len(lados) == 1 else LARGURA
        linhas.append((linha.get("rotulo"), [(n, lado, peca(lado, largura, Image, ImageDraw)) for n, lado in lados]))

    total = LARGURA * 2 + MARGEM * 3
    altura_lado = lambda lado, im: 30 + (26 if lado.get("legenda") else 0) + im.height + 8
    altura = 58
    for rotulo, lados in linhas:
        altura += 34 if rotulo else 8
        alturas = [altura_lado(lado, im) for _, lado, im in lados]
        altura += sum(alturas) if empilhado else max(alturas)
    tela = Image.new("RGB", (total, altura), "white")
    d = ImageDraw.Draw(tela)
    d.text((MARGEM, 16), cfg.get("titulo", ""), fill="black", font=titulo)
    y = 58
    for rotulo, lados in linhas:
        d.line((0, y, total, y), fill=(200, 200, 200))
        if rotulo:
            d.text((MARGEM, y + 6), rotulo, fill=(60, 60, 60), font=texto)
        y += 34 if rotulo else 8
        topo = y
        for coluna, (nome, lado, im) in enumerate(lados):
            x = MARGEM if empilhado else MARGEM + coluna * (LARGURA + MARGEM)
            yy = y if empilhado else topo
            rotulo_lado, cor = NOMES[nome]
            d.text((x, yy), rotulo_lado, fill=cor, font=texto)
            yy += 26
            if lado.get("legenda"):
                d.text((x, yy), lado["legenda"], fill=VERMELHO, font=texto)
                yy += 26
            tela.paste(im, (x, yy))
            if empilhado:
                y = yy + im.height + 8
        if not empilhado:
            y = topo + max(altura_lado(lado, im) for _, lado, im in lados)
    Path(saida).parent.mkdir(parents=True, exist_ok=True)
    tela.save(saida, optimize=True)
    return tela.size


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("saida", help="Imagem a gravar, em comparacoes/ da pasta da validação")
    ap.add_argument("--config", help="Arquivo JSON com o título e as linhas")
    ap.add_argument("--titulo", default="", help="Título da imagem")
    ap.add_argument("--rotulo", help="O que a linha mostra")
    ap.add_argument("--legado", help="Print da legado")
    ap.add_argument("--recorte-legado", type=caixa, help="x0,y0,x1,y1")
    ap.add_argument("--homolog", help="Print da homolog")
    ap.add_argument("--recorte-homolog", type=caixa, help="x0,y0,x1,y1")
    ap.add_argument("--abrir", action="store_true", help="Abre a imagem no editor (code -r)")
    args = ap.parse_args()

    if args.config:
        cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    else:
        linha = {"rotulo": args.rotulo}
        if args.legado:
            linha["legado"] = {"print": args.legado, "recorte": args.recorte_legado}
        if args.homolog:
            linha["homolog"] = {"print": args.homolog, "recorte": args.recorte_homolog}
        cfg = {"titulo": args.titulo, "linhas": [linha]}
    tamanho = montar(cfg, args.saida)
    print(f"Comparação: {args.saida} ({tamanho[0]}×{tamanho[1]})")
    if args.abrir:
        code = shutil.which("code")
        if code:
            subprocess.run([code, "-r", args.saida], check=False)
        else:
            print("Comando code não encontrado: dê o link da imagem ao testador.")


if __name__ == "__main__":
    main()
