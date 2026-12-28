# Navegador — o Claude opera as telas com o Playwright

Ler antes da primeira ação no navegador. Adaptado do `references/navegador.md` da `qa-paridade-legado` (qa-gcpro,
commit e304dbb, 2026-12-10): os ambientes, o login, as travas de gravação e os tropeços conhecidos são os mesmos — o
GCPro é o mesmo sistema. Muda o objeto: aqui **não há comparação de tela com a legado** — a validação opera só a
homolog. A legado só se abre na triagem, para ver **se** ela tem algo (correlação), sem comparar; comparação de tela é
da `qa-paridade-legado`, no qa-gcpro. Os trechos abaixo que falam das "duas telas" valem para essa olhada da triagem e
para quem conhece o fluxo do qa-gcpro. Tropeço novo do navegador achado aqui: avise o testador, que ele vale também
para quem faz paridade.

## Quando e com que autorização

- **Pedir a validação de um card é o OK para testar a homolog** *(Matheus Nascimento, 2026-12-10: "realizasse os testes
  pra mim")*: abrir, logar, navegar, ler a página e capturar as telas da funcionalidade. Fora de uma validação pedida,
  nada: ter as credenciais não é autorização. A legado só se abre na triagem, com OK à parte.
- **O teste começa pelo card.** O navegador vai direto às telas da funcionalidade; nada de explorar outras telas.
- **Quem executa é o Claude**, na homolog. O que ele não consegue vai para o testador num passo a passo, e os
  prints voltam; "eu mesmo testo" passa tudo para o passo a passo. Na triagem, com OK à parte, o Claude pode abrir a
  legado só para ver se ela tem aquilo e onde (print `TNN-legado-…`).
- **Ação que pode gravar precisa de OK a cada vez:** Salvar, Excluir, Importar, Aprovar, Finalizar, Faturar,
  Transmitir, Cancelar, Enviar — tudo o que muda dado ou dispara algo para fora (e-mail, SEFAZ, marketplace). Diga o
  que vai fazer, em qual ambiente e com qual registro, e espere. Registre no Histórico o que ficou criado ou
  alterado. **Na legado nada se grava** (ela só é aberta na triagem, para ver se há correlação); o teste que grava se
  faz na homolog, com registro de teste (prefixo `QA`).
- **Testes que gravam, numa tabela.** Quando só sobrarem cenários que gravam, mostre a tabela (cenário · o que
  confere · grava? · como desfazer) e peça o OK de uma vez para ela. Os cliques que a tela barra antes de enviar
  ("Salvar" vazio) entram na mesma tabela, com "grava? não", e esperam o mesmo OK.
- **Antes do clique que pode gravar, leia o código do botão** no navegador (o `onclick`, o evento, o `.js` da área —
  na homolog, `dist/js/areas/<área>.js`): ele mostra se a tela barra o caso antes de enviar. O código só decide se o
  teste é seguro; o comportamento se marca pelo resultado visto.
- **Testar sem gravar: bloqueie o envio.** Quando o teste só precisa do que a tela faz antes de enviar (obrigatórios,
  validação, o que ela mandaria gravar), aborte no navegador todo pedido que não é GET —
  `page.route('**/*', r => r.request().method() === 'GET' ? r.continue() : r.abort())` — e leia o corpo do pedido
  barrado (`route.request().postData()`). Nada chega ao servidor, e é o jeito de testar o "Salvar" na legado, que é só
  leitura (no 271, a legado mandaria gravar só com o nome: sem a trava, o teste criaria fornecedor na base
  compartilhada). Três limites: prova o que a tela envia, não o que o servidor faz (o "1" do "Código IBGE" do 271 só
  apareceu gravando); o que a tela mostra depois do bloqueio ("Erro ao salvar.", "refresh") é efeito do bloqueio, e o
  print e o relatório dizem isso; e a busca do registro, sem o bloqueio, confirma que nada foi gravado. Não é simulação
  de tela (regra abaixo): o bloqueio não muda o que o usuário vê antes do clique. O clique continua na tabela dos testes
  que gravam, com "grava? não (envio bloqueado)". *(C35, promovida em 2026-11-25: 7 ocorrências, de VictorMsL e
  marcelojacint)*
- **Pré-requisito em outra tela: leia o que o "Salvar" de lá envia.** Quando a tela do card depende de uma
  configuração gravada em outra tela (parâmetro da unidade, cadastro), o OK do testador vale para o campo — mas o
  "Salvar" de lá pode reenviar o formulário inteiro (outras abas, certificado e token da NF-e, cliente
  consumidor…). Leia a função do botão antes; se ela reenvia mais que o campo, não salve pelo Playwright: mostre ao
  testador e proponha pedir a quem cuida da configuração; até lá, o que depende dela fica `NÃO VERIFICADO`, com o motivo. *(C18, promovida em 2026-10-28, card 251: "Sequência Final Comanda" da unidade,
  cujo "Salvar" reenvia as 8 abas dos Parâmetros - Unidade Negócio)*
- **Só o que o usuário alcança pela tela.** Não abra modal, estado ou tela pelo console, por chamada direta à
  função do botão ou com valor simulado na página (`page.route`, troca do HTML): o teste é pelo olhar do usuário
  ("Decisões do time", `_geral.md`). Botão que só aparece com dado que a base não tem (ex.: "CF-e" de uma linha da
  grid vazia) deixa o que depende dele `NÃO VERIFICADO`, com o motivo. Isso substitui a opção de simular a
  configuração na página, que valia até 2026-10-29. *(marcelojacint, 2026-10-29, card 253)*
- **Avise no chat quando o Playwright for acionado.** Antes da primeira ação em cada ambiente, uma
  linha: "Playwright acionado — homolog: login e busca de pedidos". O testador precisa saber o que saiu
  do Playwright e o que saiu só dos prints dele. Se a ferramenta for bloqueada (permissão negada, login
  que falha, legado fora da rede), diga na hora que nada foi conferido por ela e não conclua item pela
  tela até ela abrir. No Histórico do relatório, uma linha por sessão: ambiente, usuário, janela e as
  ações feitas, dizendo o que gravou e o que não.

## Antes de começar

1. Playwright disponível: `ToolSearch` com `select:mcp__playwright__browser_navigate,...`. Se não vier,
   siga no modo `prints` e diga ao testador como instalar (README).
2. Ambientes — os dois são de homologação (a legado só na triagem, para ver se há correlação):

   | Ambiente | Papel | URL | Login | Senha |
   |---|---|---|---|---|
   | GCPro Legado | só a triagem: ver se há correlação | `http://homologlegado.gcpro.com.br/` | `admin1` | `123` |
   | GCPro Novo (homolog) | o objeto do teste | `https://homolog.gcpro.com.br/` | `admin1` | `123` |

   Endereços trocados em 2026-10-23 (antes: `http://192.168.7.14/` e `https://gcprohomolog.smn.com.br/`,
   que aparecem nos relatórios até essa data). *(marcelojacint, 2026-10-23)*

   **As duas usam o mesmo banco.** O que se grava na homolog aparece também na legado (no card 246, o pedido
   finalizado na homolog sumiu da lista da legado): registro de teste com prefixo `QA`, desfeito no fim.
   *(card 246, 2026-10-23, marcelojacint)*

   A legado **só abre na rede do trabalho ou numa VM de lá**. Sem resposta em ~10 s, diga isso ao
   testador: a triagem segue com o catálogo e com ele. Se o login
   mudar, atualize esta tabela — é dela que todo o time lê. A senha não vai para o relatório nem para o
   relatório do dev.
3. Uma aba por ambiente (`browser_tabs`). São sites diferentes: uma sessão não derruba a outra.

**Login: limpe antes de digitar.** O Chrome do Playwright preenche "Login" e "Senha" sozinho, e a digitação tecla por tecla soma
por cima ("admin1admin1"): a tela recusa ("Login ou senha incorretos.") e parece fora do ar. Em cada campo, clique, Ctrl+A e
Delete antes de digitar, e confira o valor (`inputValue`) antes de clicar em "Entrar" — nas duas telas, também ao logar de
novo quando a sessão cai. *(C51, promovida em 2026-11-17: 223 r3, 224 r2 e 230 r2, VictorMsL)*

Homolog, medido em 2026-10-20: campos "Login" e "Senha", botão "Entrar"; preencher e clicar funciona.
Depois do login o usuário aparece no topo do menu lateral — confira. Legado, medido em 2026-10-21 (card
222): campos "Nome" e "Senha", botão "Entrar"; o evento "load" da página passa de 15 s, mas a tela já está
pronta — não espere o "load", confira pelo campo "Nome". Depois do login a empresa (ex.: "LOJA") aparece no
topo e o usuário no canto direito. A URL não muda entre telas: navegue pelo menu (os links têm id, ex.:
`#linkParametrosComissaoGerenteIndex`).

## Medir sem se enganar

- **Janela 1920×1080, conferida.** O navegador abriu com 921 px de largura. Ajuste com
  `setViewportSize` e releia `window.innerWidth` antes de cada print — o ajuste nem sempre pega e não
  dura entre navegações. Print em outra largura retrata outra tela. A escala da janela também muda
  (`devicePixelRatio` 1 → 1,25 → 2 no 230, quando a janela foi para outro monitor): se `innerWidth` não
  bate com o pedido, peça `pedido × pedido / innerWidth` e confira de novo.
- **Responsividade** (janela menor, tablet e celular) é da skill `qa-responsividade`, só na homolog, no
  encerramento — a medição está em `.claude/skills/qa-responsividade/references/navegador.md`.
- **Espere carregar antes de concluir ausência.** Na homolog, o filtro "Supervisor" tinha só "Todos"
  logo depois de abrir a tela; as outras opções chegaram depois. Antes de dizer que um campo, coluna
  ou opção não existe, espere a condição (`waitForFunction`) — ausência falsa vira falha ALTA falsa.
- **Só o que está visível.** A página pode carregar mensagens de erro e menus escondidos. Ao contar ou
  ler elementos, filtre por visíveis (`el.getClientRects().length && el.offsetWidth`).
- **Lista de opções: leia da página.** A lista aberta de um `<select>` nativo é desenhada pelo sistema
  e não sai no print. As opções (e a ordem) vêm da página; o print fica de contexto. Na coluna
  Evidência: `P02 + página`.

  ```js
  async (page) => {
    await page.waitForFunction(() => document.querySelector('#filtro-supervisor')?.options.length > 1);
    return page.$eval('#filtro-supervisor', s => [...s.options].map(o => o.text.trim()));
  }
  ```
- **Digite tecla por tecla.** Campo se preenche com `keyboard.type`, `pressSequentially` ou `browser_type` com `slowly: true`, depois de clicar nele,
  e saia com Tab antes de ler o valor. `fill` e `browser_fill_form` põem o valor de uma vez e podem pular máscara e trava: o resultado deixa de
  valer como prova. Em campo numérico, tente também o negativo: na legado o "-" costuma ser ignorado. *(marcelojacint, 2026-11-05, card 245 r3)*
- **Verifique o efeito, não o retorno.** "Clicou" só diz que o clique foi enviado. Comportamento se
  marca com o resultado visto na tela ou lido na página.
- **Alvo por papel e rótulo** (botão "Buscar", campo "Nome Vendedor"); coordenada só em último caso, e
  registrada no Histórico.

## Prints

- **Todo acionamento deixa print.** Cada tela, modal, resultado de ação ou PDF que o Playwright abre
  para conferir item vira print em `prints/` — também quando a conclusão saiu da leitura da página
  (opções, atributos, código): o print mostra o que o Playwright viu, e a leitura entra na Evidência
  como "+ página". Cite os prints novos na resposta do lote. PDF: baixe pela sessão do navegador, salve
  em `.playwright-mcp/` (o Playwright só grava dentro do repositório), converta a página com
  `pdftoppm -png -singlefile` para `prints/` e apague o arquivo baixado.
- **Contorne o ponto afetado.** Antes do print de um achado, contorne em vermelho
  o campo, a coluna ou o botão em questão — só visual, some ao recarregar a página:

  ```js
  el => { el.style.outline = '3px solid #e00000'; el.style.outlineOffset = '3px'; }
  ```

  Contorne o grupo inteiro (rótulo e campo); role até a região e tire o
  print da janela, não da página inteira, para o detalhe ficar legível. Num print que o testador mandou sem
  marcação, a marcação dele (quando houver) vale.
- Salve **direto em `prints/` da validação, com caminho absoluto** e o nome padrão
  (`P03-homolog-buscar-sem-filtro.png`). Caminho relativo vai parar em `.playwright-mcp/`.
- Abra cada print antes de citar: mostra o que o nome diz? largura certa? nenhuma senha na tela?
- **Mensagem que some sozinha** (aviso de sucesso, erro que se fecha): ação, espera pela mensagem e
  print num único `browser_run_code_unsafe`. Em chamadas separadas, ela some antes do print.
- **Janela de confirmação do navegador** (ex.: "Deseja excluir?"): o Playwright devolve o texto — ele é
  a evidência. Responda **cancelar** (`browser_handle_dialog` com `accept: false`). Não sobrescreva
  `window.confirm`: isso executa a exclusão.

## Tropeços conhecidos

Vistos em sete cards (C08, promovida em 2026-10-28). Antes de concluir que a tela falhou, confira se não é um
destes:

- **Avisos e confirmações, por lado.** Homolog: aviso `gcproToast` — leia `[data-mensagem]` (o tipo vem em
  `data-tipo`); confirmação `UIkit.modal.confirm` (`.uk-modal.uk-open`). Legado: aviso `toastr` (`.toast`);
  confirmação `$.confirm` (`.jconfirm`, "SIM"/"NÃO"). O aviso aparece aos poucos: espere ~1 s depois de visível
  antes do print.
- **Evidência efêmera se captura no instante, nunca depois.** Três coisas somem antes de você olhar: o aviso da
  tela (`#toast-container`), o campo preenchido por carregamento assíncrono e a requisição no painel de rede, que
  não sobrevive a um recarregamento da página. Instale o observador **antes** do clique — `MutationObserver` no
  `document.body` para o aviso, `browser_network_requests` lido antes de recarregar — e leia o resultado dentro de
  1 a 2 segundos. "A tela não avisa nada" só se escreve com o observador instalado e nada capturado; sem ele, o
  que você tem é "não vi", que não é resultado. *(CAND-006, promovida em 2026-12-28: 2955 r1, 3045 r1 e 3044 r1,
  Matheus Nascimento)*
- **Prove que a ação aconteceu antes de ler o resultado.** O print mais perigoso é o que parece legítimo. Modal
  aberta trava a navegação **sem dar erro**, e a página fica na tela de trás; a sessão caída devolve a tela de
  login no lugar da tela pedida; e o clique num botão de confirmação cujo rótulo você supôs ("OK" onde a tela diz
  "EXCLUIR") não confirma nada, deixando a tela inalterada com cara de trava funcionando. Depois de qualquer ação
  que muda a tela — navegar, confirmar, salvar —, confirme o novo estado antes de ler: o **título da tela** no
  próprio print, a **sessão viva**, o **diálogo fechado**. A confirmação da homolog tem dois botões e o rótulo do
  que confirma **muda por tela** ("OK", "EXCLUIR", "CONFIRMAR", "SIM"): leia os botões do diálogo aberto e clique
  no que **não** é o de cancelar. *(CAND-001 + CAND-009 + CAND-016, fundidas e promovidas em 2026-12-28 por
  integridade da evidência: 3041 r1, 2674 r1 e 3045 r2, Matheus Nascimento)*
- **A máscara é de cada campo, e se mede nele.** Na mesma tela convivem campos com máscara da direita para a
  esquerda (percentual: "7777" vira "77,77") e campos sem máscara nenhuma (milímetro: "500" vira "500,00", não
  "5,00"). Nunca generalize do campo vizinho, do bloco, nem do catálogo: digite no próprio campo e leia o que
  ficou. No catálogo, registre a máscara **campo a campo**, nunca por bloco — catálogo errado é pior que catálogo
  ausente, porque o reteste confia nele. O risco não é só de leitura: restaurar a base com a máscara suposta grava
  valor errado numa base compartilhada. *(CAND-020, promovida em 2026-12-28 por risco à base: 3042 r1, 3043 r1,
  3043 r2 e 3044 r1, Matheus Nascimento)*
- **Sessão da legado que cai.** Antes de cada lote na legado, veja se a página voltou para o login (campo de senha
  visível) e logue de novo. Depois de dias parada, as duas sessões costumam ter caído: abra a raiz e logue.
- **Link do menu que não abre a tela.** No primeiro clique depois do login, ou com o item marcado `active`: espere a
  tela pelo elemento dela (ex.: o botão "Imprimir") e, se não vier, clique de novo (`jQuery('#link…').trigger('click')`
  ou tire o `active` do item). Se travar de vez (carregamento sem fim), limpe os cookies do Playwright e logue.
- **Homolog lenta ou recém-publicada: espere o elemento, nunca um tempo fixo.** No dia em que o dev publica, o
  evento "load" pode não chegar com a tela já pronta. Abra e recarregue com `waitUntil: 'domcontentloaded'` e
  espere o elemento da tela. Depois do "BUSCAR", do "Editar" ou da troca de aba, espere o campo que vai ler (ex.:
  `#esq-margem-aluminio` na aba "ESQUADRIAS"): com a tela lenta, a espera fixa acaba antes e o clique cai em outro
  lugar. Clique na aba fora do menu lateral, que tem itens com o mesmo nome ("Financeiro"), e confira que ela ficou
  ativa antes de ler. Se o `goto` estourar o tempo, confira com uma requisição simples se a homolog voltou, e só
  então repita o passo. *(C111 do qa-gcpro, trazida em 2026-12-28: 254 r4, marcelojacint; 201 r5, VictorMsL)*
- **Lista com pesquisa dentro de modal: feche com um clique, nunca com Escape.** Na homolog, o Escape fecha o
  **modal inteiro** (UIkit), não só a lista (select2). O valor lido e o print saem com o modal fechado, e o passo
  seguinte fica sem os botões dele. Feche a lista com um clique num rótulo ou no título do próprio modal, e
  confirme que o modal continua aberto (`.uk-modal.uk-open` visível) antes de ler o valor ou tirar o print.
  *(C112 do qa-gcpro, trazida em 2026-12-28: 203 r3, 230 r6, 237 r2 e 201 r5, VictorMsL)*
- **Calendário por cima do botão.** Depois de preencher uma data, o calendário pode ficar aberto sobre o botão da
  ação: feche-o (`blur` e `jQuery('.hasDatepicker').datepicker('hide')`) antes de clicar, ou o clique vai para ele.
- **Caixa de marcar da legado (iCheck) e busca por "Código" da homolog.** Na legado, o `check()` e o clique no próprio campo
  não passam ("Clicking the checkbox did not change its state", ou "<ins class="iCheck-helper"> intercepts pointer events"):
  clique no `ins.iCheck-helper` ao lado do campo, que é o que o usuário clica, e confira o `checked` depois. Na homolog, no Novo
  Pedido, a busca por "Código" dispara de novo depois do Enter e reabre a modal do produto com a quantidade vazia: espere uns
  2,5 s antes de preencher a modal. *(C33, promovida em 2026-11-10: 240 r3, 248 r1 e 245 r5, marcelojacint)*
- **Janela nova que o Playwright não vê.** Quando a tela abre o PDF com `window.open` e o evento de página nova não
  chega, a janela costuma estar lá, com a consulta ainda rodando: ela só aparece quando o servidor responde, às vezes
  minutos depois. Envolva o `window.open` só para ler a URL (`window.__ultima = a[0]`, chamando o original) e espere a
  resposta da própria janela (`context.waitForEvent('response', …)` filtrando pela URL, com espera de até ~200 s).
  **Não peça a mesma URL de novo** (aba nova, `fetch`, `context.request`) enquanto a janela pode estar rodando: no 250 r2
  isso pôs duas consultas de 3 min juntas no servidor. Feche as janelas no fim.
- **PDF, nas duas telas: capturar desde o primeiro pedido.** O Chrome entrega o visualizador no lugar do PDF — lida pelo
  evento `response` (`resp.body()`), a resposta vem com ~600 bytes de HTML, também na homolog —, e na legado (Crystal
  Reports) a mesma URL pedida de novo responde "Não é possível encontrar o recurso". Por isso, **antes do clique que gera o
  PDF**, intercepte a URL dele (`context.route` → `route.fetch()` → `route.fulfill`) e salve os bytes por um `download` de
  um `blob` (`saveAs` em `.playwright-mcp/`); nunca pelo evento `response`. Gere, capture e salve **na mesma chamada** do
  `browser_run_code_unsafe`: o que fica num `globalThis` não passa para a chamada seguinte, e o PDF teria de ser pedido de
  novo. Resposta que não é `application/pdf` (a página de erro, o sem período) se salva como `.html`, para abrir e tirar o
  print. O `browser_run_code_unsafe` não tem `require('fs')`. *(C61, promovida em 2026-11-16: 254 r2 e 255 r1,
  marcelojacint; 224 r2, VictorMsL)*
- **Relatório pesado e busca sem filtro: uma vez, com o tempo medido.** Legado e homolog usam o mesmo servidor de banco, e
  quem estiver usando a homolog sente cada consulta longa. Relatório (PDF) ou busca que pode varrer muito (sem período, sem
  filtro, um dia cheio) se pede **uma vez**, medindo o tempo. Passou de ~20 s: não repita a mesma ação — anote o resultado e
  siga; feche a aba que ficou carregando e, antes do próximo pedido, espere o servidor voltar (um PDF pequeno em poucos
  segundos). Na **segunda falha** (~60 s na legado, ~3 min e "500" na homolog), pare o PDF, diga ao testador e siga com o
  que dispensa o PDF — as validações que a tela barra no navegador se conferem com o pedido do PDF bloqueado (`route` →
  `abort`), sem pesar no servidor. *(C16, promovida em 2026-11-14: 249 r1, 250 r1 e 250 r2, marcelojacint)*

## Varredura

"Faz uma varredura" é o modo navegador aplicado ao card inteiro: a homolog pelo Playwright. Ela reconfere os itens
já abertos, cobre
os cenários NÃO VERIFICADO e procura o que passou, região por região. Pedido de "verificação" ou "varredura"
durante a validação vale como escolha do modo navegador: autoriza abrir, logar, navegar, ler e capturar as
telas da funcionalidade na homolog — não só revisar os prints que o testador mandou. O que grava continua pedindo OK.
*(marcelojacint, 2026-10-21, card 220)*

- **Achou, pare e mostre — um por vez.** Capture o par com o ponto contornado e mostre o achado no
  formato do passo 3 da skill ("Cada achado, um por vez, com o par de prints"), com o caminho para ver
  ("Comercial > Pedido > Pedido → CLONAR → abrir 'Unidade Negócio Pedido Origem'"). Só o que o testador
  validou entra no relatório. Vários achados na mesma tela também vão um por mensagem — o lote por tela
  saiu *(marcelojacint, 2026-10-22, card 245)*.
- **O relatório cresce aos poucos:** grave cada item validado na hora e rode o conferidor; se a sessão cair,
  o que foi validado não se perde.

## A cada passo

Além do que o passo 3 da skill já pede, diga se o Playwright foi acionado e quais prints ele salvou, o
que foi medido e o que não foi:

```text
Playwright: homolog (admin1, 1920×1080) — prints P02-homolog-lista-supervisor e P03-homolog-buscar-sem-filtro.
Medido: filtro "Supervisor" — 6 opções e a ordem, lidas da página nas duas.
Não medido: o que o filtro faz ao buscar.
```

## Fechar

O navegador fica aberto e logado durante a validação do card — até entre um passo e outro. Feche
(`browser_close`) quando o card estiver concluído (relatório conferido sem erro e commit feito, passos 7 e 8
do Encerrar) e também quando a validação pausar (stand-by, testador volta depois): todas as sessões do
Claude na máquina usam o mesmo perfil do navegador, e um navegador aberto trava o Playwright das outras
("Browser is already in use"). Ao retomar, abra e logue de novo. Se o Playwright acusar navegador em uso,
não feche o da outra sessão por conta própria: diga ao testador e espere. *(marcelojacint, 2026-10-22,
card 243)*

**Navegador em uso: descubra de quem é antes de perguntar.** Liste o Chrome do perfil do Playwright e quem o abriu:
`pgrep -af "mcp-chrome-"` dá o Chrome (o `--user-data-dir`); `ps -o pid,ppid,etime,cmd` sobe dele para o `playwright-mcp`
e para a sessão do Claude dona (com há quanto tempo está aberta); compare com a sessão atual (`$PPID`). Mostre ao testador
de quem é e as três saídas: ele fecha a outra sessão; autoriza encerrar só aquele Chrome (`kill` no PID do Chrome, sem
tocar na sessão do Claude, que reabre o navegador se precisar); ou segue no modo prints. Uma sessão "encerrada" no chat
pode continuar viva no VS Code com o navegador aberto. *(C63, promovida em 2026-11-19: 224 r2, VictorMsL; 248 r4 e
251 r3, marcelojacint)*

**Navegador que some ou volta em branco no meio do teste.** A aba volta a `about:blank` (ou "Tab 0 not found") e as sessões da
legado e da homolog se perdem — outra sessão do Claude abriu ou fechou o mesmo perfil, ou a conversa foi retomada depois de uma
pausa. Nada avisa: só se percebe quando o comando seguinte falha. Então:

1. Diga ao testador que outra sessão pode estar usando o mesmo perfil do navegador: a lista do parágrafo acima mostra de quem é o
   Chrome, e `git status` (pastas de validação sem commit que não são desta sessão) ajuda a saber qual.
2. Abra e logue de novo nas duas telas, como no início (login limpo, largura conferida).
3. Se um teste que grava estava no meio, confira a base antes de seguir: as requisições da sessão anterior se perdem com o
   navegador, então refaça a busca do registro de teste e veja se ele foi gravado, alterado ou excluído — e anote no Histórico.
4. Sugira ao testador uma sessão de navegador por vez enquanto durar a validação.

*(C74, promovida em 2026-11-25: 261 r1 e 268 r1, marcelojacint; 235 r1, VictorMsL)*
