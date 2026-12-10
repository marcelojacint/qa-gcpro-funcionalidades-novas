#!/usr/bin/env python3
"""Prepara o que vai para o card a partir do relatorio-dev.md, na ordem em que o testador entrega: primeiro a
cópia pelo preview do VS Code (o relatório inteiro, ou em partes, quando passa do limite), depois o plano B —
o comentário curto com o PDF.

Uso:
    python preparar_entrega_dev.py validacoes/12345-cadastro-de-clientes/r1-2026-10-20-fulano/relatorio.md --abrir

Rode depois do gerar_relatorio_dev.py e da revisão do relatorio-dev.md: lê o relatorio-dev.md e o anexos-dev/ da
mesma pasta. O Azure DevOps recusa comentário acima de 1 MB, e os prints colados entram no tamanho (base64, ~4/3
do arquivo). O script mede o relatório inteiro, com os prints:
    CABE      o testador copia o relatorio-dev.md pelo preview do VS Code (tema claro) e cola num comentário só.
              Grava também uma página com tudo (no temporário do sistema) para quem preferir copiar dela — o
              botão "Copiar tudo" leva texto e prints juntos, sem o próprio botão; --abrir abre a página.
    NÃO CABE  grava na pasta da validação relatorio-dev-parte1.md, parte2.md… — o mesmo texto, cortado entre
              itens, cada parte abaixo do limite; a parte 1 leva o "@" e o que vem antes do primeiro item. O
              testador copia cada parte pelo preview e cola num comentário novo, da última para a primeira
              (C12, VictorMsL, cards 225, 226 e 230). Depois, o plano B: o PDF card-<N>-<aaaammdd>-R<rodada>.pdf
              (ex.: card-221-20261021-R2.pdf) — cada item numa página, prints na resolução original, sem a linha
              do "@" — e o comentário curto: o "@" do dev, o card, a lista dos itens com as linhas "Atenção" e
              "ANEXOS:" com o nome do PDF. --abrir abre a pasta com a parte 1 selecionada.
--sempre-pdf gera o PDF e o comentário curto mesmo quando cabe.

O que for para o testador sai no terminal entre "--- comentário" e "--- fim": quem roda mostra na
conversa, pronto para copiar. O PDF é impresso pelo Edge ou pelo Chrome sem janela (--headless); sem
nenhum dos dois, o script avisa e o testador anexa os prints de anexos-dev/. O navegador devolve o
controle antes de terminar a impressão: o script apaga o PDF anterior e espera o novo ficar pronto. Só usa
a biblioteca padrão.
"""

import argparse
import base64
import html
import re
import shutil
import subprocess
import sys
import tempfile
import time
import webbrowser
from pathlib import Path

from print_colado import print_para_colar

LIMITE_COMENTARIO = 900_000  # caracteres; o Azure recusa acima de 1.048.576 e acrescenta marcação ao colar
ITEM = re.compile(r"\*\*((?:Falha|Divergência|Confirmação|Observação|Responsividade|Ajuste visual) \d+): (.+)\*\*$")
CAMPO_ATENCAO = re.compile(r"\*\*Atenção:\*\*\s*(.+)$")
# O título antigo ("Fica para…", até 2026-10-27) continua reconhecido, para relatórios já gerados.
PADRONIZACAO = ("**Ajustar também conforme o card de padronização**", "**Fica para o card de padronização**")
MENCAO = re.compile(r"^(@.+?)(?: Favor ajustar| ajustes necessários:| — favor validar| (Card aprovado.*))?$")
IMAGEM = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
TITULO_DE_SECAO = re.compile(r"^\*\*[^*]+\*\*$")  # "**Observações**": vai para a parte do item seguinte
NAVEGADORES_FIXOS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]
NAVEGADORES_NO_PATH = ["msedge", "microsoft-edge", "microsoft-edge-stable", "google-chrome",
                       "google-chrome-stable", "chromium", "chromium-browser", "chrome"]
ESTILO_PDF = (
    "@page{size:A4;margin:12mm}"
    "body{font-family:Segoe UI,Arial,sans-serif;font-size:11pt;color:#222;background:#fff;margin:0}"
    "h1{font-size:14pt;margin:0 0 8pt}p{margin:0 0 7pt;line-height:1.35}"
    "p.item{font-size:12.5pt;margin-top:4pt}.nova-pagina{break-before:page}"
    "figure{margin:0 0 10pt;break-inside:avoid}img{width:100%;height:auto;border:1px solid #bbb}"
)
ESTILO_COLAR = ("body{font-family:Segoe UI,Arial,sans-serif;font-size:14px;max-width:960px;margin:24px auto;"
                "padding:0 16px;color:#222;background:#fff}img{max-width:100%;height:auto;border:1px solid #ccc}"
                ".topo{position:sticky;top:0;background:#fff;padding:8px 0;border-bottom:1px solid #ccc;margin-bottom:12px}"
                "button{font:inherit;padding:6px 12px;border:1px solid #334155;background:#334155;color:#fff;"
                "border-radius:4px;cursor:pointer}button.copiada{background:#1e7d46;border-color:#1e7d46}"
                "#status{color:#666;margin-left:8px}")
# O botão copia só o #conteudo, com o HTML limpo (sem os estilos que o navegador põe numa cópia comum) — o
# mesmo jeito da página do card de padronização (gerar_pagina_padronizacao.py)
SCRIPT_COLAR = """
let copia=null;const b=document.getElementById('copiar'),st=document.getElementById('status'),p=document.getElementById('conteudo');
document.addEventListener('copy',e=>{const s=window.getSelection();if(!copia||!s.rangeCount||s.toString()!==copia.selecao)return;
  e.clipboardData.setData('text/html',copia.html);e.clipboardData.setData('text/plain',copia.texto);e.preventDefault();
  copia.feita=true;b.classList.add('copiada')});
b.addEventListener('click',()=>{const r=document.createRange();r.selectNodeContents(p);
  const s=window.getSelection();s.removeAllRanges();s.addRange(r);
  copia={html:p.innerHTML,texto:p.innerText,selecao:s.toString(),feita:false};try{document.execCommand('copy')}catch(e){}
  const tam=Math.ceil(copia.html.length/1024).toLocaleString('pt-BR')+' KB de 1.024 KB';
  st.textContent=(copia.feita?'Copiado ('+tam+'). Cole':'Selecionado ('+tam+'). Aperte Ctrl+C e cole')
    +' num comentário só do card e refaça o "@" pela lista do Azure.'});
"""


def campo_cabecalho(texto, nome):
    achado = re.search(rf"^\| {re.escape(nome)} \| (.+?) \|\s*$", texto, re.MULTILINE)
    return achado.group(1).strip() if achado else ""


def em_html(texto):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(texto, quote=False))


def corpo_html(blocos, pasta, para_pdf, avisos=None):
    """Os itens do relatório do dev, sem a linha do "@"; no PDF, cada item começa numa página, com os prints originais.

    Na página para colar, os prints vão reduzidos: colado em base64, o print acima de ~64 KB some do comentário (C24).
    """
    partes, itens = [], 0
    for bloco in blocos:
        if bloco.startswith("@"):
            continue
        imagem = IMAGEM.fullmatch(bloco)
        if imagem:
            if para_pdf:
                dados = base64.b64encode((pasta / imagem.group(1)).read_bytes()).decode("ascii")
                tipo = "jpeg" if imagem.group(1).lower().endswith((".jpg", ".jpeg")) else "png"
                partes.append(f'<figure><img src="data:image/{tipo};base64,{dados}"></figure>')
            else:
                fonte, aviso = print_para_colar(pasta / imagem.group(1))
                if aviso and avisos is not None:
                    avisos.append(aviso)
                partes.append(f'<p><img src="{fonte}" width="900"></p>')
            continue
        classe = ""
        if para_pdf and ITEM.match(bloco):
            itens += 1
            classe = ' class="item nova-pagina"' if itens > 1 else ' class="item"'
        partes.append(f"<p{classe}>" + "<br>".join(em_html(linha) for linha in bloco.split("\n")) + "</p>")
    return partes


def pagina(titulo, estilo, partes):
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{html.escape(titulo)}'
            f"</title><style>{estilo}</style></head><body>" + "\n".join(partes) + "</body></html>")


def nome_base(card, data, rodada):
    """card-<N>-<aaaammdd>-R<rodada> — ex.: card-221-20261021-R2 (o nome que o testador usa no card)."""
    achado = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", data)
    numero = rodada.lstrip("rR")
    if card and achado and numero.isdigit():
        ano, mes, dia = achado.groups()
        return f"card-{card}-{ano}{mes}{dia}-R{numero}"
    return "relatorio-dev"


def comentario_curto(blocos, mencao, card, tela, rodada, anexo):
    linhas = [f"{mencao} Favor ajustar", "",
              f"card {card} ({tela}), rodada {rodada}. Detalhes e prints em anexo, no fim deste comentário.", ""]
    for bloco in blocos:
        if bloco.startswith(PADRONIZACAO):
            linhas += [bloco.replace("**", ""), ""]
            continue
        item = ITEM.match(bloco)
        if item:
            linhas.append(f"{item.group(1)}: {item.group(2)}")
            continue
        atencao = CAMPO_ATENCAO.match(bloco)
        if atencao:
            linhas.append(f"   Atenção: {atencao.group(1)}")
    linhas += ["", "ANEXOS:", anexo]
    return "\n".join(linhas) + "\n"


def tamanho_colado(blocos, pasta):
    """Quanto os blocos ocupam no comentário: o texto mais cada print em base64 (4 caracteres a cada 3 bytes)."""
    total = 0
    for bloco in blocos:
        total += len(bloco) + 2
        for caminho in IMAGEM.findall(bloco):
            arquivo = pasta / caminho
            if arquivo.is_file():
                total += 4 * -(-arquivo.stat().st_size // 3)
    return total


def dividir_em_partes(blocos, pasta, limite):
    """Corta o relatório entre itens: a parte 1 leva o "@" e tudo antes do primeiro item; o título de seção
    ("**Observações**") vai junto do item que vem depois dele. Junta itens enquanto a parte couber."""
    grupos, titulo = [[]], []  # grupos[0]: o que vem antes do primeiro item
    for bloco in blocos:
        if ITEM.match(bloco):
            grupos.append(titulo + [bloco])
            titulo = []
        elif titulo or (len(grupos) > 1 and TITULO_DE_SECAO.match(bloco)):
            titulo.append(bloco)
        else:
            grupos[-1].append(bloco)
    grupos[-1] += titulo
    partes = [grupos[0] + (grupos[1] if len(grupos) > 1 else [])]
    for grupo in grupos[2:]:
        if tamanho_colado(partes[-1] + grupo, pasta) <= limite:
            partes[-1] += grupo
        else:
            partes.append(list(grupo))
    return partes


def achar_navegador():
    for caminho in NAVEGADORES_FIXOS:
        if Path(caminho).is_file():
            return caminho
    for nome in NAVEGADORES_NO_PATH:
        caminho = shutil.which(nome)
        if caminho:
            return caminho
    return None


def esperar_arquivo(arquivo, segundos=120):
    """Espera o arquivo existir e parar de crescer; devolve se ficou pronto."""
    prazo, tamanho_anterior = time.monotonic() + segundos, -1
    while time.monotonic() < prazo:
        if arquivo.is_file():
            tamanho = arquivo.stat().st_size
            if tamanho > 0 and tamanho == tamanho_anterior:
                return True
            tamanho_anterior = tamanho
        time.sleep(1)
    return False


def imprimir_pdf(navegador, html_pdf, pdf):
    if pdf.is_file():
        pdf.unlink()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temporaria:
        origem = Path(temporaria) / "relatorio-dev.html"
        origem.write_text(html_pdf, encoding="utf-8")
        subprocess.run([navegador, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={Path(temporaria) / 'perfil'}", f"--print-to-pdf={pdf}",
                        origem.as_uri()], check=False, timeout=180,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return esperar_arquivo(pdf)


def abrir_pasta(arquivo):
    if sys.platform.startswith("win"):
        subprocess.Popen(["explorer", f"/select,{arquivo}"])
    elif sys.platform == "darwin":
        subprocess.Popen(["open", "-R", str(arquivo)])
    else:
        subprocess.Popen(["xdg-open", str(arquivo.parent)])


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, "reconfigure"):
            fluxo.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("relatorio", help="Caminho do relatorio.md")
    parser.add_argument("--abrir", action="store_true",
                        help="Abre a página para copiar (cabe) ou a pasta com o PDF selecionado (não cabe)")
    parser.add_argument("--sempre-pdf", action="store_true", help="Vai pelo PDF mesmo quando cabe no comentário")
    args = parser.parse_args()

    relatorio = Path(args.relatorio).resolve()
    dev_md = relatorio.with_name("relatorio-dev.md")
    if not dev_md.is_file():
        sys.exit(f"Rode antes o gerar_relatorio_dev.py: não existe {dev_md}")
    cabecalho = relatorio.read_text(encoding="utf-8")
    card, tela = campo_cabecalho(cabecalho, "Card"), campo_cabecalho(cabecalho, "Tela")
    rodada, data = campo_cabecalho(cabecalho, "Rodada").split(" ")[0], campo_cabecalho(cabecalho, "Data")
    blocos = [b.strip() for b in dev_md.read_text(encoding="utf-8").split("\n\n") if b.strip()]
    achado = MENCAO.match(blocos[0]) if blocos else None
    mencao = achado.group(1) if achado else "@<dev>"
    # Card aprovado (C46): a primeira linha vai como está, sem "Favor ajustar" nem a linha "card N (...), rodada rN.".
    aprovado = achado.group(2) if achado else None
    base = nome_base(card, data, rodada)

    tamanho = tamanho_colado(blocos, dev_md.parent)
    for antiga in dev_md.parent.glob("relatorio-dev-parte*.md"):
        antiga.unlink()
    como_colar = "no preview do VS Code (Ctrl+Shift+V, com tema claro — Ctrl+K Ctrl+T), copie tudo e cole"
    refazer_mencao = "Depois, refaça o \"@\" pela lista do Azure (colado como texto, ele não notifica)."

    if tamanho <= LIMITE_COMENTARIO:
        linha_card = f"card {card} ({tela}), rodada {rodada}."
        topo = [f"<p>{html.escape(mencao)} {html.escape(aprovado) if aprovado else 'Favor ajustar'}</p>"]
        if not aprovado and linha_card not in blocos:  # o relatorio-dev.md pode já trazer a linha (revisado à mão)
            topo.append(f"<p>{html.escape(linha_card)}</p>")
        barra = ('<div class="topo"><button type="button" id="copiar">Copiar tudo</button>'
                 '<span id="status">Copia o texto e os prints juntos, para colar num comentário só.</span></div>')
        avisos = []
        colar = pagina(f"Card {card} — {rodada} — para colar", ESTILO_COLAR,
                       [barra, '<div id="conteudo">'] + topo + corpo_html(blocos, dev_md.parent, False, avisos)
                       + ["</div>", f"<script>{SCRIPT_COLAR}</script>"])
        destino = Path(tempfile.gettempdir()) / f"{base}-para-colar.html"
        destino.write_text(colar, encoding="utf-8")
        print(f"CABE num comentário do Azure (~{tamanho / 1024:.0f} KB colado; o limite é 1.024 KB).")
        print(f"Entrega: abra {dev_md} {como_colar} num comentário só. {refazer_mencao}")
        print(f"Ou copie da página (botão \"Copiar tudo\"): {destino}")
        for aviso in avisos:
            print(aviso)
        if aprovado:
            print("Card aprovado: sem \"Favor ajustar\" e sem anexos; publique esta página pelo Artifact e entregue o link.")
        if args.abrir:
            webbrowser.open(destino.as_uri())
        if not args.sempre_pdf or aprovado:
            return
    else:
        partes = dividir_em_partes(blocos, dev_md.parent, LIMITE_COMENTARIO)
        print(f"NÃO CABE num comentário só (~{tamanho / 1024 / 1024:.1f} MB colado; o limite é 1 MB): "
              f"vai em {len(partes)} partes.")
        print(f"Entrega: abra cada parte {como_colar} num comentário novo, da última para a primeira (o Azure "
              f"mostra o mais novo em cima: a parte 1, com o \"@\", fica no topo). {refazer_mencao}")
        for numero, parte in enumerate(partes, start=1):
            arquivo = dev_md.with_name(f"relatorio-dev-parte{numero}.md")
            arquivo.write_text("\n\n".join(parte) + "\n", encoding="utf-8")
            colado = tamanho_colado(parte, dev_md.parent)
            itens = [ITEM.match(b).group(1) for b in parte if ITEM.match(b)]
            faixa = f"{itens[0]} a {itens[-1]}" if len(itens) > 1 else (itens[0] if itens else "sem item")
            aviso = "  ← passa do limite sozinha: reduza os prints deste item" if colado > LIMITE_COMENTARIO else ""
            print(f"  {arquivo} — {faixa} (~{colado / 1024:.0f} KB colado){aviso}")
    print("Plano B — o comentário curto com o PDF anexo:")
    pdf = relatorio.with_name(f"{base}.pdf")
    navegador = achar_navegador()
    titulo = f"Card {card} — {tela} — {rodada} ({data})"
    pronto = bool(navegador) and imprimir_pdf(
        navegador, pagina(titulo, ESTILO_PDF, [f"<h1>{html.escape(titulo)}</h1>"]
                          + corpo_html(blocos, dev_md.parent, para_pdf=True)), pdf)
    anexo = pdf.name if pronto else "os prints de anexos-dev/, na ordem do número"
    print("--- comentário para o card (mostre ao testador para copiar) ---")
    print(comentario_curto(blocos, mencao, card, tela, rodada, anexo), end="")
    print("--- fim do comentário ---")
    if not pronto:
        motivo = f"o navegador não gerou o PDF ({navegador})" if navegador else "Edge ou Chrome não encontrado"
        sys.exit(f"Sem PDF: {motivo}. Anexe ao card os prints de anexos-dev/.")
    print(f"PDF: {pdf} ({pdf.stat().st_size / 1024 / 1024:.1f} MB)")
    if args.abrir:
        abrir_pasta(pdf)


if __name__ == "__main__":
    main()
