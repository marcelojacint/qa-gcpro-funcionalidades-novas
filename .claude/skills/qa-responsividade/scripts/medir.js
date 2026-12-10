// Mede a responsividade do estado aberto na aba atual do Playwright.
// Uso (MCP do Playwright): browser_run_code_unsafe com
//   filename: ".claude/skills/qa-responsividade/scripts/medir.js"
// depois de ajustar o tamanho (page.setViewportSize) e abrir o estado pelos cliques.
//
// Devolve:
//   largura, altura, escala  — innerWidth/innerHeight e devicePixelRatio: confira a largura contra a pedida
//                              (a escala da janela muda de monitor e o tamanho pedido deixa de valer)
//   rolagemPagina            — a página inteira rola para o lado (scrollWidth > innerWidth), também quando quem rola é a
//                              área que ocupa a janela (o #conteudo das telas novas)
//   rolagemInterna           — área interna (> 100 px) que rola para o lado: confira no print se esconde ação ou dado
//   vazando                  — área (> 100 px, sem rolagem) com o conteúdo mais largo que ela: a grid que vaza do quadro
//   fora                     — campo, coluna ou botão fora da janela sem área com rolagem própria
//   soRolandoOFundo          — fora do diálogo do modal, alcançável só rolando o fundo do modal ou a página
//   cobertos                 — botão, link, campo, lista ou caixa com outro elemento por cima, no centro dele (elementFromPoint);
//                              o menu lateral conta como cobertura (só não entra como alvo)
//   camposEstreitos          — campo de texto com menos de 40 px de largura (o "Telefone" de 18 px do 271)
//   camposCortados           — campo com o valor mais longo que ele, também desabilitado ou só leitura
//   cortados                 — rótulo, cabeçalho ou botão com o texto cortado (nowrap + overflow)
//   listasCortadas           — lista (<select>) com opção que não cabe no campo, mesmo sem estar escolhida; a seta conta
//                              (a lista com busca, select2, não entra: abra e confira no print)
//   modais                   — cada modal aberto: tamanho do diálogo, se cabe, se rola e os botões do rodapé
//   menus                    — menu aberto (⋮, dropdown): se sai da janela e se algum item está coberto
//   moedaQuebrada            — valor com "R$" quebrado em duas linhas ("Decisões do time": a moeda fica numa linha só)
// A lista é pista, não veredito: confira no print o que ela aponta (o "coberto" pode ser o fundo de um
// modal aberto ou o carregamento ainda na tela).
async (page) => {
  return await page.evaluate(() => {
    const W = innerWidth, H = innerHeight;
    const visivel = el => {
      const r = el.getBoundingClientRect();
      const cs = getComputedStyle(el);
      return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && cs.opacity !== '0';
    };
    const noMenu = el => !!el.closest('nav, aside, .page-sidebar, .sidebar, #sidebar, .uk-offcanvas, .main-menu, .menu-lateral, .sub-menu-list, .navbar');
    const fundoDeModal = el => el.matches('.modal, .uk-modal, body, html');
    const areaComRolagem = el => {
      let p = el.parentElement;
      while (p && p !== document.body && p !== document.documentElement) {
        const cs = getComputedStyle(p);
        if (/(auto|scroll)/.test(cs.overflowX) && p.scrollWidth > p.clientWidth + 1) return p;
        p = p.parentElement;
      }
      return null;
    };
    const nome = el => (el.innerText || el.value || el.placeholder || el.title || el.getAttribute('aria-label')
      || el.getAttribute('uk-tooltip') || el.id || el.tagName).toString().replace(/\s+/g, ' ').trim().slice(0, 40);

    const dialogos = [...document.querySelectorAll('.modal.in, .modal.show, .modal[style*="display: block"], .uk-modal.uk-open')]
      .filter(visivel)
      .map(m => ({ modal: m, dialogo: m.querySelector('.modal-dialog, .uk-modal-dialog') || m }));
    const dialogoDe = el => dialogos.find(d => d.dialogo.contains(el));

    const alvos = [...document.querySelectorAll('button, a.btn, a.uk-button, a[uk-icon], a[uk-tooltip], input:not([type=hidden]), select, textarea, th, td, label')]
      .filter(visivel).filter(el => !noMenu(el));
    const fora = [], soRolandoOFundo = [], cobertos = [], cortados = [];
    for (const el of alvos) {
      const r = el.getBoundingClientRect();
      const d = dialogoDe(el);
      if (dialogos.length && !d) continue; // com modal aberto, o que fica atrás dele não conta
      if (d) {
        const rd = d.dialogo.getBoundingClientRect();
        if (r.right > rd.right + 1 || r.left < rd.left - 1) {
          const area = areaComRolagem(el);
          if (!area || !d.dialogo.contains(area) || fundoDeModal(area)) {
            soRolandoOFundo.push(`${nome(el)} [${Math.round(r.left)}→${Math.round(r.right)}; diálogo ${Math.round(rd.left)}→${Math.round(rd.right)}]`);
            continue;
          }
        }
      }
      if (r.right > W + 1 || r.left < -1) {
        const area = areaComRolagem(el);
        if (!area) fora.push(`${nome(el)} [${Math.round(r.left)}→${Math.round(r.right)}]`);
        else if (fundoDeModal(area)) soRolandoOFundo.push(`${nome(el)} [${Math.round(r.left)}→${Math.round(r.right)}]`);
        continue;
      }
      if (['BUTTON', 'A', 'INPUT', 'SELECT', 'TEXTAREA'].includes(el.tagName) && r.top >= 0 && r.bottom <= H && r.width >= 4 && r.height >= 4) {
        const c = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
        // passar por baixo do topo fixo ou do rodapé do modal não é estar coberto (rolando, aparece); ícone pequeno também não
        const barraFixa = c && c.closest('.uk-modal-footer, .uk-modal-header, .modal-footer, .modal-header, header, .mobile-topbar, .topbar');
        const icone = c && c.matches('i, svg, path, [class*="fa-"], [uk-icon]') && c.getBoundingClientRect().width < 30 && c.getBoundingClientRect().height < 30;
        if (c && c !== el && !el.contains(c) && !c.contains(el) && !c.closest('.qa-contorno') && !barraFixa && !icone) {
          cobertos.push(`${nome(el)} ← ${(c.className || c.tagName).toString().slice(0, 40)}`);
        }
      }
      if (['LABEL', 'TH', 'BUTTON'].includes(el.tagName)) {
        const cs = getComputedStyle(el);
        if (el.scrollWidth > el.clientWidth + 2 && /hidden|clip|ellipsis/.test(cs.overflow + cs.textOverflow) && cs.whiteSpace === 'nowrap') {
          cortados.push(nome(el));
        }
      }
    }
    const regua = document.createElement('canvas').getContext('2d');
    const rotulo = el => {
      let p = el.parentElement, l = null;
      while (p && !l && p !== document.body) { l = p.querySelector(':scope > label'); p = p.parentElement; }
      return ((l && l.textContent) || el.id || 'lista').trim().slice(0, 30);
    };
    const listasCortadas = [];
    for (const s of document.querySelectorAll('select')) {
      if (!visivel(s) || noMenu(s) || s.getBoundingClientRect().width < 20) continue;
      if (dialogos.length && !dialogoDe(s)) continue;
      const cs = getComputedStyle(s);
      regua.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
      // 20 px para a seta, medido no "Mod. Frete" do 240 r4: 271 px cabem em 305; 283 px já encostam.
      const livre = s.clientWidth - parseFloat(cs.paddingLeft) - Math.max(parseFloat(cs.paddingRight), 20);
      const longas = [...s.options].map(o => o.text.trim())
        .map(t => ({ t, px: Math.ceil(regua.measureText(t).width) })).filter(o => o.px > livre).sort((a, b) => b.px - a.px);
      if (longas.length) {
        listasCortadas.push(`${rotulo(s)}: ${longas.length} de ${s.options.length} opções não cabem em ${Math.round(livre)} px; a maior: "${longas[0].t}" (${longas[0].px} px)`);
      }
    }
    // área interna que rola ou vaza para o lado (C41: a grid que vaza do quadro e o #conteudo que rola inteiro)
    const rolagemInterna = [], vazando = [];
    let areaDaJanelaRola = false;
    const ehCampo = el => ['INPUT', 'SELECT', 'TEXTAREA', 'BUTTON', 'OPTION'].includes(el.tagName);
    for (const el of document.querySelectorAll('body *')) {
      if (ehCampo(el) || noMenu(el) || el.closest('.qa-contorno')) continue;
      if (el.clientWidth <= 100 || el.scrollWidth <= el.clientWidth + 8) continue;
      if (!visivel(el)) continue;
      if (dialogos.length && !dialogoDe(el) && !dialogos.some(d => d.modal === el || el.contains(d.modal))) continue;
      const cs = getComputedStyle(el);
      const desc = `${(el.id ? '#' + el.id : el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/)[0] : ''))} [${el.clientWidth}→${el.scrollWidth} px]`;
      if (/(auto|scroll)/.test(cs.overflowX)) {
        rolagemInterna.push(desc);
        // a área que rola é a página (tem o título da tela), não a grid no próprio quadro, que é livre
        if (el.clientWidth >= W * 0.8 && !fundoDeModal(el) && el.querySelector('h1, h2, .uk-breadcrumb, .breadcrumb')) areaDaJanelaRola = true;
      } else if (cs.overflowX === 'visible') {
        // só o contêiner mais de fora que vaza: os de dentro repetem a mesma medida
        const pai = el.parentElement;
        if (!(pai && pai.scrollWidth > pai.clientWidth + 8 && getComputedStyle(pai).overflowX === 'visible' && pai.clientWidth > 100)) vazando.push(desc);
      }
    }
    // campo estreito demais e valor cortado dentro do campo
    const camposEstreitos = [], camposCortados = [];
    for (const el of document.querySelectorAll('input, textarea')) {
      if (!visivel(el) || noMenu(el) || /^(checkbox|radio|hidden|file|button|submit|color|range)$/.test(el.type)) continue;
      if (dialogos.length && !dialogoDe(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.width < 40) camposEstreitos.push(`${nome(el)} [${Math.round(r.width)} px]`);
      if (el.value && el.scrollWidth > el.clientWidth + 2) camposCortados.push(`${nome(el)}: "${el.value.slice(0, 40)}" [${el.clientWidth} px]${el.disabled || el.readOnly ? ' (bloqueado)' : ''}`);
    }
    // menu aberto (⋮, dropdown): fora da janela e itens cobertos
    const menus = [...document.querySelectorAll('.uk-dropdown.uk-open, .gcpro-acoes-menu.uk-open, .dropdown-menu.show, .open > .dropdown-menu')]
      .filter(visivel).map(m => {
        const r = m.getBoundingClientRect();
        const itens = [...m.querySelectorAll('a, button, li')].filter(visivel);
        const cobertosNoMenu = itens.filter(i => { const b = i.getBoundingClientRect(); const c = document.elementFromPoint(b.left + b.width / 2, b.top + b.height / 2); return c && c !== i && !i.contains(c) && !c.contains(i) && !m.contains(c); }).map(nome);
        return { menu: nome(m), fora: r.bottom > H + 1 || r.right > W + 1 || r.left < -1 || r.top < -1, caixa: [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)], cobertos: cobertosNoMenu };
      });
    // "R$" quebrado em duas linhas
    const moedaQuebrada = [];
    const passeio = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, { acceptNode: n => /R\$\s*\S/.test(n.textContent) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT });
    for (let n = passeio.nextNode(); n; n = passeio.nextNode()) {
      const el = n.parentElement;
      if (!el || !visivel(el) || noMenu(el)) continue;
      const faixa = document.createRange(); faixa.selectNodeContents(n);
      const tops = new Set([...faixa.getClientRects()].filter(q => q.width > 0).map(q => Math.round(q.top)));
      if (tops.size > 1) moedaQuebrada.push(n.textContent.trim().replace(/\s+/g, ' ').slice(0, 40));
    }
    const modais = dialogos.map(({ modal, dialogo }) => {
      const r = dialogo.getBoundingClientRect();
      const rodape = [...modal.querySelectorAll('.modal-footer button, .uk-modal-footer button, .modal-footer a.btn, .uk-modal-footer a')]
        .filter(visivel).map(b => nome(b) + (b.getBoundingClientRect().bottom > H ? ' (abaixo da janela)' : ''));
      return {
        titulo: nome(modal.querySelector('.modal-title, .uk-modal-title, h2, h3') || modal),
        largura: Math.round(r.width), altura: Math.round(r.height),
        cabeNaJanela: r.width <= W + 1 && r.left >= -1,
        rolaNaVertical: /auto|scroll/.test(getComputedStyle(modal).overflowY) || /auto|scroll/.test(getComputedStyle(dialogo).overflowY),
        conteudoMaiorQueODialogo: dialogo.scrollWidth > dialogo.clientWidth + 1,
        rodape,
      };
    });
    const unicos = (lista, n) => [...new Set(lista)].slice(0, n);
    return {
      largura: W, altura: H, escala: devicePixelRatio,
      rolagemPagina: document.documentElement.scrollWidth > W + 1 || areaDaJanelaRola, larguraDaPagina: document.documentElement.scrollWidth,
      rolagemInterna: unicos(rolagemInterna, 10), vazando: unicos(vazando, 10),
      fora: unicos(fora, 20), soRolandoOFundo: unicos(soRolandoOFundo, 20), cobertos: unicos(cobertos, 10),
      cortados: unicos(cortados, 10), listasCortadas: unicos(listasCortadas, 10), modais,
      camposEstreitos: unicos(camposEstreitos, 10), camposCortados: unicos(camposCortados, 10), menus, moedaQuebrada: unicos(moedaQuebrada, 10),
    };
  });
}
