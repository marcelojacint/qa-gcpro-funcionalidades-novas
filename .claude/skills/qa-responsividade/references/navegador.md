# Responsividade no navegador (Playwright)

Leia antes o `navegador.md` da validação (`.claude/skills/qa-funcionalidade-nova/references/navegador.md`): login, o que
a escolha do modo navegador autoriza, uma aba por ambiente e o que precisa de OK a cada vez. Aqui fica só o que é
próprio da responsividade. Aqui só a homolog interessa: não abra a legado.

## Um tamanho de cada vez, conferido

1. `page.setViewportSize({ width: 1366, height: 768 })` (depois `768×1024` e `390×844`).
2. Leia `innerWidth` e `devicePixelRatio` — o `medir.js` devolve os dois (`largura`, `escala`). A janela do
   Playwright muda de escala quando vai para outro monitor: no 230, com escala 1,25, o `setViewportSize(440)` virou
   352 px, e depois a escala foi para 2. Se a largura não bate com a pedida, peça `pedido × pedido / largura` e
   confira de novo. Ctrl+0 e o ajuste por CDP não resolveram. Print em outra largura retrata outro tamanho:
   não siga sem a largura certa e anote no Histórico a largura que valeu. **A largura tem de bater exata, sem
   tolerância:** no 224 e no 236 a conta deu 769 no pedido de 768, e nessa largura o menu lateral fica aberto e cobre
   a esquerda da tela — outra tela. Com escala 1,25, `setViewportSize(960)` deu os 768 exatos (pedido × escala).
3. O ajuste não dura entre navegações: confira de novo depois de trocar de tela.

## Cada estado aberto pelos cliques

O teste é pelo olhar do usuário (`_geral.md`): abra cada estado como ele abriria — menu, "Buscar", o ícone da
linha, a aba, o botão do modal. Nada de abrir modal pelo console. Espere o carregamento sumir antes de medir (o
"coberto" mais comum é o próprio carregamento ainda na tela).

Estados, nesta ordem (rende mais com menos cliques):

1. tela inicial, com os filtros;
2. busca com resultado — escolha um registro que traga a grid cheia e todas as ações da linha;
3. "+ NOVO" (cada aba);
4. "Visualizar" de um registro (cada aba) e cada modal que ele abre;
5. "Editar" do mesmo registro (cada aba) e **cada modal com ação** — incluir, editar, excluir, passos,
   predecessores, importar. O "Editar" costuma ter mais botões que o "Visualizar" no mesmo modal: no 230, a lixeira
   e o "+" dos passos só existiam no "Editar", e foi ali que ficaram fora da tela no celular;
6. as confirmações (excluir, sair sem salvar) — abra e cancele.

Saia de cada estado sem gravar ("VOLTAR", "CANCELAR", "FECHAR"). O que só aparece depois de gravar (aviso de
sucesso) fica para os testes que gravam da validação — não grave aqui sem o OK do testador.

## Medir

Com o estado aberto e o tamanho conferido, rode o `medir.js` pelo MCP:
`browser_run_code_unsafe` com `filename: ".claude/skills/qa-responsividade/scripts/medir.js"`. Ele devolve:

| Campo | O que indica | Leitura provável |
|---|---|---|
| `rolagemPagina` | a página inteira rola para o lado | MÉDIA, se esconde algo; nada, se só sobra margem |
| `fora` | campo, coluna ou botão fora da janela, sem área com rolagem | ALTA se é ação ou campo; MÉDIA se é informação |
| `soRolandoOFundo` | sai da borda do diálogo e só se alcança rolando o fundo do modal ou a página | MÉDIA (o 230 DIV-04) |
| `cobertos` | outro elemento no centro do botão | ALTA se impede o clique; ruído se é carregamento ou fundo |
| `cortados` | texto cortado (nowrap + overflow) | BAIXA se dá para ler de outro jeito; MÉDIA se a informação some |
| `listasCortadas` | opção de lista (`<select>`) que não cabe no campo, mesmo sem estar escolhida; a lista com busca (select2) não entra | BAIXA: escolha a opção, sem salvar, e confira no print |
| `modais` | tamanho do diálogo, se rola e o rodapé | rodapé "(abaixo da janela)" sem rolagem: ALTA |
| `rolagemInterna` | área interna (> 100 px) que rola para o lado; a página conta em `rolagemPagina` quando a área que rola tem o título da tela (o `#conteudo`) | grid que rola no próprio quadro é livre; confira no print se a ação da linha fica alcançável |
| `vazando` | área sem rolagem com o conteúdo mais largo que ela (a grid que vaza do quadro) | MÉDIA se esconde coluna ou ação; confira no print |
| `camposEstreitos` | campo de texto com menos de 40 px | ALTA se não dá para ler nem digitar (o "Telefone" de 18 px do 271) |
| `camposCortados` | valor mais longo que o campo, também desabilitado ou só leitura | BAIXA se dá para ler de outro jeito; parte de um problema maior quando o campo está espremido |
| `menus` | menu aberto (⋮, dropdown) fora da janela ou com item coberto | ALTA se a ação do menu fica inalcançável |
| `moedaQuebrada` | valor com "R$" em duas linhas | ajuste visual ("Decisões do time": a moeda fica numa linha só) |

O `cobertos` olha botão, link, campo, lista e caixa, e conta o menu lateral como cobertura (no 236, o menu aberto
cobriu a caixa "Ativo" de um modal). Não conta o que só passa por baixo do topo fixo ou do rodapé do modal — rolando,
aparece — nem ícone pequeno por cima de um campo.

**Menu ⋮ e listas abertas:** abra o ⋮ (e cada lista com busca) em todas as linhas da grid, não só na primeira, e meça
com ele aberto: o da última linha é o que sai da janela (248 r1).

A lista é pista, não veredito. Confira no print cada ponto que ela aponta e procure com os olhos o que ela não
mede: botões encostados, empilhados de larguras diferentes, colados no título ou no caminho, texto quebrado no
meio da palavra — o ajuste visual.

## Print

**Quem rola é o quadro, não a janela.** Nas telas novas a página tem a altura da janela e o resto rola dentro do
`#conteudo`: o `fullPage` traz só a primeira tela, e `window.scrollTo` não mexe em nada (248 r5, 271 r1). Para ver o
que está embaixo, role até o próprio elemento (`elemento.scrollIntoView({ block: 'center' })`) e fotografe cada parte que
importa — o rodapé, os blocos do fim do formulário, a última linha da grid.

Um print por estado e tamanho, da janela (o modal inteiro à vista):
`prints/R<NN>-homolog-<estado>-<largura>.png` (`R03-homolog-editar-passos-390.png`). Antes do print de um
achado, contorne o elemento: uma `div` com a classe `qa-contorno`, `position: fixed`, borda vermelha de 3 px,
nas coordenadas do `getBoundingClientRect()` do elemento — e remova depois. O `medir.js` ignora `.qa-contorno`.
Contorno feito depois, sobre um print já salvo: abra o PNG numa aba, monte uma página com a imagem no tamanho
natural (`width = naturalWidth`) e desenhe a `div` por cima — o visualizador de imagem do Chrome reduz o print e
o contorno cai no lugar errado.

## No fim

Volte a janela para 1920×1080 e confira o `innerWidth`: a validação continua a partir dela.
