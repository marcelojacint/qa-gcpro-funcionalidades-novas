"""
Gera a página de entrega ao dev: o checklist único no topo e, abaixo, os itens do relatório do dev, com
texto e prints — o formato que o testador copia e cola em comentários novos do card no Azure DevOps.

Uso:
    python gerar_pagina_dev.py validacoes/12345-cadastro-de-clientes/r1-2026-10-20-fulano/relatorio.md \
        --saida <scratchpad>/correcoes-card-12345-r1.html

Lê, da pasta da validação, o relatorio.md (card, tela e rodada do cabeçalho), o relatorio-dev.md (já
revisado para o dev; itens com o título "**Falha NN: título**", "**Divergência NN: título**"…) e o checklist-dev.json — um objeto
{"01": [["c01a", "texto do ajuste"], ...], "02": [...]} com os ajustes de cada item, na linguagem de
"o que precisa mudar para o card ser aceito". Todo item do relatório do dev precisa de ao menos um ajuste.

A página sai com os prints embutidos (a cópia leva os prints junto) e com as marcações do checklist
salvas no artefato: publique-a pelo Artifact com capabilities {"db": {}, "user": {"scopes": ["profile"]}}.
O Azure recusa comentário acima de 1 MB (VS403665), e os prints colados contam no tamanho. Por isso a
página é dividida em partes de até --limite caracteres (900 000, com folga para o que o Azure acrescenta):
a parte 1 leva o "@", o checklist e os primeiros itens; um item só é partido quando sozinho passa do
limite. Cada botão "Copiar" ("Copiar parte N", quando há mais de uma) copia a sua parte já limpa (caixinhas como ☐/☑ em texto, sem botões nem
links "ver") e mostra o tamanho copiado. Comentário do Azure não tem caixinha clicável (só PR e wiki
têm): lá os ☐/☑ são texto, e nenhum link da página vai para o card. Com o Pillow instalado, os prints
vão com paleta de 256 cores (menos da metade do tamanho, a mesma leitura) e são reduzidos até caber no
limite de ~64 KB por print em que o Azure os descarta sem avisar (print_colado.py); o que precisou de
redução ou não coube sai avisado no terminal. Os originais em anexos-dev/ e o PDF não mudam.
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

from print_colado import print_para_colar

ITEM = re.compile(r"\*\*(?:Falha|Divergência|Confirmação|Observação|Responsividade|Ajuste visual) (\d+): (.+)\*\*$")
IMAGEM = re.compile(r"!\[[^\]]*\]\((anexos-dev/[^)]+)\)")
LEGENDA = re.compile(r"Tela (legado|homologação)|Padrão a seguir|Esperado")
LIMITE_AZURE = 1_048_576


def campo_cabecalho(texto, nome):
    achado = re.search(rf"^\| {re.escape(nome)} \| (.+?) \|\s*$", texto, re.MULTILINE)
    return achado.group(1).strip() if achado else ""


def em_html(texto):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(texto, quote=False))


AVISOS = []


def print_embutido(arquivo, originais):
    fonte, aviso = print_para_colar(arquivo, originais=originais)
    if aviso:
        AVISOS.append(aviso)
    return fonte


def faixa(nums):
    nums = list(dict.fromkeys(nums))
    return f"item {nums[0]}" if len(nums) == 1 else f"itens {nums[0]} a {nums[-1]}"


ESTILO = """
/* Layout: o padrão do relatório do dev (texto corrido, prints em largura cheia), com o checklist único no topo */
:root {
  --bg: #ffffff; --ink: #222222; --muted: #666666; --line: #cccccc; --soft: #f5f5f5;
  --ok: #1e7d46; --link: #0b5cad; --warn: #b5121b;
  --font: "Segoe UI", Arial, sans-serif;
  color-scheme: light;
}
body { background: var(--bg); color: var(--ink); font: 14px/1.45 var(--font); }
.pagina { max-width: 960px; margin: 0 auto; padding-block: 0 64px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
p { margin: 0 0 10px; }
h2 { font-size: 16px; margin: 24px 0 8px; }
.barra-azure { position: sticky; top: 0; z-index: 1; background: var(--bg); border-bottom: 1px solid var(--line); display: flex; flex-wrap: wrap; gap: 8px 12px; align-items: center; padding: 12px 0; margin: 0 0 16px; }
.barra-azure button { font: 600 13px/1 var(--font); color: var(--link); background: var(--bg); border: 1px solid var(--link); padding: 8px 12px; cursor: pointer; }
.barra-azure .partes { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.barra-azure .partes button { color: #ffffff; background: var(--link); font-size: 14px; padding: 9px 16px; font-variant-numeric: tabular-nums; }
.barra-azure .partes button.copiada { color: #ffffff; background: var(--ok); border-color: var(--ok); }
.barra-azure .ajuda { flex-basis: 100%; color: var(--muted); font-size: 13px; }
.barra-azure .status { flex-basis: 100%; font-size: 13px; font-weight: 600; color: var(--ok); }
.barra-azure .status.forte { color: var(--warn); }
.barra-azure .status:empty { display: none; }
.checklist { border: 1px solid var(--line); padding: 14px 16px; margin: 16px 0 24px; }
.checklist h2 { margin: 0 0 4px; }
.contagem { color: var(--muted); font-variant-numeric: tabular-nums; margin-bottom: 8px; }
.aviso { color: var(--muted); font-size: 13px; }
.aviso.forte { color: var(--warn); }
.checklist ul { list-style: none; margin: 0; padding: 0; }
.checklist li { display: grid; grid-template-columns: auto 1fr auto; gap: 8px; align-items: start; padding: 5px 0; border-top: 1px solid var(--soft); }
.checklist li:first-child { border-top: 0; }
.checklist input { width: 16px; height: 16px; margin: 2px 0 0; accent-color: var(--ok); cursor: pointer; }
.checklist input:disabled { cursor: default; }
.checklist label { cursor: pointer; min-width: 0; }
.checklist .n { font-weight: 600; font-variant-numeric: tabular-nums; }
.checklist li.on label { color: var(--muted); text-decoration: line-through; }
.checklist .quem { display: block; font-size: 12px; color: var(--ok); text-decoration: none; }
.checklist .ver { color: var(--link); font-size: 13px; }
.card { border: 1px solid var(--line); padding: 14px 16px; margin: 0 0 18px; scroll-margin-top: 120px; }
.card.feito { border-color: var(--ok); }
.card .item { font-size: 15px; }
.card.feito .item strong::after { content: "  ✔ corrigido"; color: var(--ok); font-weight: 600; font-size: 13px; }
.foto img { max-width: 100%; height: auto; border: 1px solid var(--line); }
a:focus-visible, input:focus-visible, button:focus-visible { outline: 2px solid var(--link); outline-offset: 2px; }
.caixa, .so-azure { display: none; }
body.azure .caixa, body.azure span.so-azure { display: inline; }
body.azure p.so-azure { display: block; color: var(--muted); }
body.azure .parte + .parte { border-top: 2px dashed var(--line); padding-top: 14px; }
body.azure .checklist input, body.azure .checklist .ver, body.azure .aviso { display: none; }
body.azure .checklist li { grid-template-columns: 1fr; }
body.azure .checklist li.on label { text-decoration: none; color: var(--ink); }
"""

SCRIPT = """
const estado = {};
let dbRef = null, userRef = null, meuId = null, podeEscrever = false;
function aviso(txt, forte) { const a = document.getElementById("aviso"); a.textContent = txt; a.classList.toggle("forte", !!forte); }
function fmt(iso) { try { const d = new Date(iso); return d.toLocaleDateString("pt-BR") + " " + d.toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" }); } catch (e) { return ""; } }
async function pintar() {
  const quem = [...new Set(Object.values(estado).filter(s => s && s.done && s.by).map(s => s.by))];
  let perfis = {};
  if (userRef && quem.length) { try { perfis = await userRef.profiles(quem); } catch (e) {} }
  let feitos = 0;
  for (const cid of IDS) {
    const s = estado[cid]; const on = !!(s && s.done);
    if (on) feitos++;
    const input = document.getElementById(cid); input.checked = on; input.disabled = !podeEscrever;
    document.getElementById("li-" + cid).classList.toggle("on", on);
    document.getElementById("caixa-" + cid).textContent = on ? "☑ " : "☐ ";
    document.getElementById("quem-" + cid).textContent = on ? "corrigido · " + ((perfis[s.by] && perfis[s.by].name) || "alguém") + (s.at ? " · " + fmt(s.at) : "") : "";
  }
  for (const [n, cids] of Object.entries(ITENS)) {
    const feito = cids.every(c => estado[c] && estado[c].done);
    for (const card of document.querySelectorAll('[data-item="' + n + '"]')) card.classList.toggle("feito", feito);
  }
  document.getElementById("contagem").textContent = feitos + " de " + IDS.length + " ajustes corrigidos";
}
async function marcar(cid, valor, input) {
  if (!dbRef || !podeEscrever) return;
  input.disabled = true;
  try { await dbRef.doc("checks/" + cid).set({ done: valor, by: meuId, at: new Date().toISOString() }); }
  catch (e) {
    input.checked = !valor;
    if (e && e.code === "invalid_argument") { podeEscrever = false; aviso("Você pode ver as marcações, mas não marcar. Peça ao QA acesso de Contribuidor nesta página.", true); }
    else aviso("A marcação não foi salva. Tente de novo em alguns segundos.", true);
  } finally { input.disabled = !podeEscrever; }
}
const botaoAzure = document.getElementById("modo-azure");
botaoAzure.addEventListener("click", () => {
  const ligado = document.body.classList.toggle("azure");
  botaoAzure.setAttribute("aria-pressed", String(ligado));
  botaoAzure.textContent = ligado ? "Voltar à versão de marcar" : "Versão para colar no Azure";
});
// A cópia leva o HTML limpo da parte: sem botões, caixinhas nem links "ver", só o que o comentário precisa
function htmlLimpo(parte) {
  const c = parte.cloneNode(true);
  c.querySelectorAll(".nao-copiar, input").forEach(e => e.remove());
  for (const [de, para] of [["label", "span"], ["section", "div"]]) {
    c.querySelectorAll(de).forEach(e => { const novo = document.createElement(para); while (e.firstChild) novo.appendChild(e.firstChild); e.replaceWith(novo); });
  }
  c.querySelectorAll("*").forEach(e => { for (const a of ["class", "id", "for", "data-item"]) e.removeAttribute(a); });
  c.querySelectorAll("ul").forEach(u => u.setAttribute("style", "list-style:none;padding-left:0"));
  return c.innerHTML;
}
let copia = null;
const status = document.getElementById("status-copia");
document.addEventListener("copy", e => {
  const sel = window.getSelection();
  if (!copia || !sel.rangeCount || sel.toString() !== copia.selecao) return;
  e.clipboardData.setData("text/html", copia.html);
  e.clipboardData.setData("text/plain", copia.texto);
  e.preventDefault();
  copia.feita = true;
  copia.botao.classList.add("copiada");
});
for (const b of document.querySelectorAll("[data-parte]")) b.addEventListener("click", () => {
  if (!document.body.classList.contains("azure")) botaoAzure.click();
  const k = b.dataset.parte, parte = document.getElementById("parte-" + k);
  const r = document.createRange(); r.selectNodeContents(parte);
  const sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(r);
  const html = htmlLimpo(parte);
  copia = { html, texto: parte.innerText, selecao: sel.toString(), feita: false, botao: b };
  try { document.execCommand("copy"); } catch (e) {}
  const tam = Math.ceil(html.length / 1024).toLocaleString("pt-BR") + " KB de 1.024 KB";
  const grande = html.length > LIMITE_AZURE;
  status.classList.toggle("forte", grande);
  status.textContent = grande ? "A parte " + k + " passou do limite do Azure (" + tam + "): gere a página de novo com um --limite menor."
    : copia.feita ? "Parte " + k + " de " + PARTES + " copiada (" + tam + "). Cole num comentário novo do card."
    : "Parte " + k + " de " + PARTES + " selecionada (" + tam + "). Aperte Ctrl+C e cole num comentário novo do card.";
});
for (const cid of IDS) { const input = document.getElementById(cid); input.addEventListener("change", () => marcar(cid, input.checked, input)); }
(async () => {
  const [db, user] = await Promise.all([window.claude?.use?.("db") ?? null, window.claude?.use?.("user") ?? null]);
  dbRef = db; userRef = user;
  if (!db) { aviso("As marcações só funcionam com login no claude.ai. Aqui dá para ler e copiar.", true); return; }
  meuId = user ? await user.id() : null;
  const pode = user ? await user.can("data.write") : null;
  podeEscrever = !!meuId && pode !== false;
  if (pode === false) aviso("Você pode ver as marcações, mas não marcar. Peça ao QA acesso de Contribuidor nesta página.", true);
  pintar();
  db.collection("checks").onSnapshot(snap => {
    for (const k of Object.keys(estado)) delete estado[k];
    for (const d of snap.docs) estado[d.id] = d.data();
    pintar();
  }, () => aviso("As marcações pararam de atualizar. Recarregue a página.", true));
})();
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("relatorio", help="Caminho do relatorio.md")
    ap.add_argument("--saida", required=True, help="Arquivo .html a gravar (no scratchpad, para publicar)")
    ap.add_argument("--limite", type=int, default=900_000,
                    help="Tamanho máximo de cada parte copiada, em caracteres (padrão 900000; o Azure aceita 1048576)")
    ap.add_argument("--prints-originais", action="store_true", help="Embute os prints sem a paleta de 256 cores")
    args = ap.parse_args()

    relatorio = Path(args.relatorio)
    pasta = relatorio.parent
    cabecalho = relatorio.read_text(encoding="utf-8")
    card, tela = campo_cabecalho(cabecalho, "Card"), campo_cabecalho(cabecalho, "Tela")
    # Num reteste o campo é "r2 (anterior: `validacoes/…`)": só o "r2" vai para a página
    rodada = (campo_cabecalho(cabecalho, "Rodada") or "r1").split(" ")[0]
    dev_md = (pasta / "relatorio-dev.md").read_text(encoding="utf-8")
    checks_arq = pasta / "checklist-dev.json"
    if not checks_arq.is_file():
        sys.exit(f"Falta {checks_arq}: um objeto {{\"01\": [[\"c01a\", \"ajuste\"], ...]}} por item do relatório do dev.")
    checks = json.loads(checks_arq.read_text(encoding="utf-8"))

    blocos = [b.strip() for b in re.split(r"\n\s*\n", dev_md) if b.strip()]
    mencao, titulos, itens, antes = "", {}, [], []
    for bloco in blocos:
        if bloco.startswith("@"):
            mencao = bloco.splitlines()[0]
            continue
        if bloco == f"card {card} ({tela}), rodada {rodada}.":  # o início da página já traz a linha do card
            continue
        item = ITEM.match(bloco)
        if item:
            titulos[item.group(1)] = item.group(2)
            itens.append((item.group(1), [f'<p class="item">{em_html(bloco)}</p>']))
            continue
        imagem = IMAGEM.fullmatch(bloco)
        if imagem:
            src = print_embutido(pasta / imagem.group(1), args.prints_originais)
            trecho = f'<p class="foto"><img src="{src}" width="900" alt=""></p>'
        else:
            classe = ' class="leg"' if LEGENDA.match(bloco) else ""
            trecho = f"<p{classe}>" + "<br>".join(em_html(linha) for linha in bloco.split("\n")) + "</p>"
        (itens[-1][1] if itens else antes).append(trecho)

    sem_ajuste = sorted(set(titulos) - set(checks))
    sobra = sorted(set(checks) - set(titulos))
    if sem_ajuste or sobra:
        sys.exit(f"checklist-dev.json não bate com o relatório do dev: sem ajuste {sem_ajuste}; sem item {sobra}.")

    ordem = sorted(checks, key=int)
    ids = [cid for n in ordem for cid, _ in checks[n]]
    lista = []
    for n in ordem:
        for cid, txt in checks[n]:
            lista.append(
                f'<li id="li-{cid}"><input type="checkbox" id="{cid}" disabled>'
                f'<label for="{cid}"><span class="caixa" id="caixa-{cid}">☐ </span><span class="n">{n}</span> '
                f'{html.escape(txt, quote=False)}<span class="quem" id="quem-{cid}"></span></label>'
                f'<a class="ver nao-copiar" href="#d{n}">ver</a></li>')
    linha_card = f"card {html.escape(card)} ({html.escape(tela)}), rodada {html.escape(rodada)}"
    # O checklist fica sempre logo depois do "@", acima de tudo — inclusive do aviso do card de padronização
    inicio = (
        f"<p>{html.escape(mencao)}</p>\n<p>{linha_card}.{{PARTE1}}</p>\n"
        '<div class="checklist" id="checklist">\n<h2>Checklist das correções</h2>\n'
        f'<p class="contagem" id="contagem">0 de {len(ids)} ajustes corrigidos</p>\n'
        '<p class="aviso nao-copiar" id="aviso">Marque cada linha quando o ajuste estiver feito; a marcação fica salva nesta'
        ' página com quem marcou e quando. "ver" leva ao detalhe com os prints, logo abaixo.</p>\n'
        "<ul>\n" + "\n".join(lista) + "\n</ul>\n</div>\n" + "".join(antes)
    )

    # Partes: itens inteiros enquanto couberem; um item maior que o limite é partido entre os trechos
    folga = 400  # cabeçalho da parte e o fecho da seção
    partes = [{"tam": len(inicio) + folga, "html": [], "nums": []}]
    for n, trechos in itens:
        tam_item = sum(len(t) for t in trechos) + 80
        if partes[-1]["tam"] + tam_item > args.limite and partes[-1]["nums"]:
            partes.append({"tam": folga, "html": [], "nums": []})
        abertos, continuacao = [], False
        for i, trecho in enumerate(trechos):
            if partes[-1]["tam"] + len(trecho) > args.limite and abertos:
                partes[-1]["html"].append(abertos)
                partes.append({"tam": folga, "html": [], "nums": []})
                abertos, continuacao = [], True
            if not abertos:
                titulo = trechos[0] if i == 0 else trechos[0].replace("</strong></p>", " (continuação)</strong></p>")
                id_attr = "" if continuacao else f' id="d{n}"'
                abertos = [f'<section class="card" data-item="{n}"{id_attr}>', titulo]
                partes[-1]["tam"] += len(titulo) + 80
                partes[-1]["nums"].append(n)
                if i == 0:
                    continue
            abertos.append(trecho)
            partes[-1]["tam"] += len(trecho)
        partes[-1]["html"].append(abertos)

    total = len(partes)
    corpo, botoes = [], []
    for k, parte in enumerate(partes, 1):
        rotulo = faixa(parte["nums"])
        corpo.append(f'<div class="parte" id="parte-{k}">')
        if k == 1:
            corpo.append(inicio.replace("{PARTE1}", f'<span class="so-azure"> Parte 1 de {total} — {rotulo}.</span>' if total > 1 else ""))
        else:
            corpo.append(f'<p class="so-azure">{linha_card} — parte {k} de {total} — {rotulo}.</p>')
        corpo.extend("\n".join(sec) + "\n</section>" for sec in parte["html"])
        corpo.append("</div>")
        nome = "Copiar" if total == 1 else f"Copiar parte {k}"
        botoes.append(f'<button type="button" data-parte="{k}" title="{rotulo}">{nome}</button>')

    ajuda = ("Cada botão copia uma parte (cabe num comentário do Azure, que recusa acima de 1 MB); cole cada uma"
             " num comentário novo do card. O Azure mostra o comentário mais novo em cima: cole da última parte"
             " para a primeira, e a parte 1 — com o @ e o checklist — fica no topo. No Azure, refaça o @"
             " escolhendo o dev na lista (colado como texto, ele não notifica).")
    # Documento completo, para o servidor de artefatos ler o arquivo como HTML e não recusá-lo
    # (CAND-003, promovida em 2026-12-28). A busca não leva nome de pessoa.
    titulo = f"Correções do card {html.escape(card)} {html.escape(rodada)}"
    busca = html.escape(f"correções do card {card} {rodada}, retorno de QA ao desenvolvimento, GCPro", quote=True)
    pagina = (
        "<!DOCTYPE html>\n"
        '<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{titulo}</title>\n"
        f'<meta name="claude:search" content="{busca}">\n'
        '<meta name="claude:viewport-fit-sides" content="cover">\n'
        f"<style>{ESTILO}</style>\n</head>\n<body>\n"
        '<div class="pagina">\n'
        '<div class="barra-azure" id="barra-azure">'
        f'<div class="partes" role="group" aria-label="Copiar para o Azure">{"".join(botoes)}</div>'
        '<button type="button" id="modo-azure" aria-pressed="false">Versão para colar no Azure</button>'
        f'<span class="ajuda">{ajuda}</span><span class="status" id="status-copia" role="status"></span></div>\n'
        + "\n".join(corpo) + "\n</div>\n"
        f"<script>\nconst IDS = {json.dumps(ids)};\n"
        f"const ITENS = {json.dumps({n: [c for c, _ in checks[n]] for n in ordem})};\n"
        f"const PARTES = {total}, LIMITE_AZURE = {LIMITE_AZURE};\n{SCRIPT}</script>\n"
        "</body>\n</html>\n"
    )
    saida = Path(args.saida)
    saida.write_text(pagina, encoding="utf-8")
    print(f"Página: {saida} ({len(pagina) / 1_048_576:.1f} MB) — {len(ids)} ajustes em {len(ordem)} itens,"
          f" {total} parte(s) para colar:")
    for k, parte in enumerate(partes, 1):
        print(f"  parte {k}: {faixa(parte['nums'])} — ~{parte['tam'] / 1024:,.0f} KB".replace(",", "."))
    if any(parte["tam"] > LIMITE_AZURE for parte in partes):
        print("ALERTA: alguma parte passa de 1 MB (um print sozinho maior que o limite) — recorte esse print.")
    if len(pagina) > 15_000_000:
        print("ALERTA: acima do limite de 16 MB de um artefato — reduza os prints.")
    for aviso in AVISOS:
        print(aviso)


if __name__ == "__main__":
    main()
