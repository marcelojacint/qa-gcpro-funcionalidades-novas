# Responsividade (homolog) — card 2674 · Faturamento > Parâmetros > "Configurações de Impostos"

| Campo | Valor |
|---|---|
| Card | 2674 |
| Tela | Faturamento > Parâmetros > "Configurações de Impostos" |
| Testador | Matheus Nascimento |
| Data | 2026-12-28 |
| Rodada | r2 (anterior: `validacoes/2674-aba-ibs-cbs-is-na-configuracao-de-impostos/r1-2026-12-23-matheus-nascimento`) |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | NÃO CONFORME |

## Resumo

**Resultado:** NÃO CONFORME — a tela cumpre bem os três tamanhos (nada fora de alcance, nada coberto, modais
rolando dentro de si), mas no tablet e no celular a "Classificação Tributária" escolhida fica cortada, e no modo
"Visualizar" não há como lê-la.

**Contagem:** 1 problema(s) (ALTA: 0 · MÉDIA: 1 · BAIXA: 0) · 0 ajuste(s) visual(is) · 27 de 27 itens verificados

- RESP-01 (MÉDIA) — a "Classificação Tributária" escolhida fica cortada no tablet e no celular, e no "Visualizar"
  não há como lê-la

<!-- No encerramento: o resultado em uma frase (a tela continua usável ou não em 1366×768, no tablet e no
celular), a linha de contagem exatamente como o conferir_responsividade.py imprime e uma lista com:
- uma linha por problema, do mais grave para o mais leve: "- RESP-01 (ALTA) — título";
- uma linha por ajuste visual: "- Ajuste visual: VIS-01 — título";
- uma linha com o que ficou sem verificar, se houver: "- Não verificados: 3 (modal Importar no celular…)";
- no reteste, uma linha com os corrigidos: "- Corrigidos da rodada anterior: r1 RESP-01, r1 VIS-01". -->

## Problemas

<!-- Um bloco por problema — algo que o usuário não consegue fazer, ou só com esforço, no tamanho indicado.
Do mais grave para o mais leve. Modelo:

### RESP-NN — <o quê e onde, em poucas palavras>

- **Severidade:** ALTA | MÉDIA | BAIXA
- **Tamanho:** celular 390×844 (também 440×956) — modo dispositivo do navegador (F12 → Ctrl+Shift+M)
- **Onde:** <estado e área: "Editar" → aba "FICHA TÉCNICA" → modal "Gerenciar passos de execução"> (evidência R03)
- **Como reproduzir:** <caminho de menu e passos, com o registro usado: Comercial > Desenvolvimento de Produtos >
  Referência → "Nome da Referência" = BM-0208 → "Buscar" → "Editar" → aba "FICHA TÉCNICA" → "Gerenciar passos">
- **Observado:** <o que acontece, com os textos literais entre aspas e o que fica fora de alcance>
- **Esperado:** <critério verificável: "a tabela fica dentro do modal, com rolagem na própria área, e a lixeira de
  cada passo fica alcançável">
- **Outras ocorrências:** <o mesmo problema em outros estados ou tamanhos, ou "nenhuma — conferido em …">
- **Sugestão ao dev:** <opcional: pista de causa — fica só aqui, não vai para o dev>

| Homolog |
|---|
| ![R03 homolog — celular 390, lixeira fora do modal, contornada](prints/R03-homolog-editar-passos-390.png) |
-->

### RESP-01 — a "Classificação Tributária" escolhida fica cortada no tablet e no celular, e no "Visualizar" não há como lê-la

- **Severidade:** MÉDIA
- **Tamanho:** tablet 768×1024 e celular 390×844 — modo dispositivo do navegador (F12 → Ctrl+Shift+M). Em
  1366×768 e em 1920×1080 o texto cabe.
- **Onde:** "Visualizar" ou "Editar" de uma configuração com reforma → aba "IBS / CBS / IS" → campo
  "Classificação Tributária (cClassTrib)", no bloco "ENQUADRAMENTO IBS / CBS"; e "Classificação Tributária do IS",
  no bloco "IMPOSTO SELETIVO (IS)" (evidências R13, R14)
- **Como reproduzir:** Faturamento > Parâmetros > Configurações de Impostos → pôr a janela em 768×1024 →
  "Buscar" → "Visualizar" numa configuração com "Nova Reforma Tributária" marcada (usei a 797, CFOP 5401, natureza
  "QA 2674 R2") → aba "IBS / CBS / IS" → ler o campo "Classificação Tributária (cClassTrib)"
- **Observado:** o texto da classificação escolhida mede 570 px. O campo tem 616 px em 1366×768, mas cai para
  **404 px em 768×1024** e **265 px em 390×844**. Em 768 lê-se "200001 - Serviços de transporte de bens até as
  zonas de proce" e o resto é cortado no meio da palavra, sem reticências e sem tooltip. Medindo a lista inteira:
  em 768, **46 das 57** classificações do IBS/CBS não cabem no campo; em 390, **54 das 57**, e **6 das 8** do IS.
  No modo "Visualizar" o campo está dentro de um `<fieldset disabled>`: não dá para abrir a lista nem andar com as
  setas, então não há outro jeito de ler a classificação que está valendo.
- **Esperado:** em 768×1024 e em 390×844, a classificação escolhida aparece inteira no campo — ou há como lê-la
  sem sair da tela (quebra de linha, tooltip com o texto completo, ou o texto abaixo do campo, como o CST IBS/CBS
  já faz com "Alíquota reduzida") — inclusive no modo "Visualizar", onde o campo está bloqueado.
- **Outras ocorrências:** o mesmo campo no **"Editar"** e no **"+ NOVO"**, nos dois tamanhos — ali o usuário ainda
  consegue abrir a lista para ler, o que não acontece no "Visualizar". O campo "Classificação Tributária do IS"
  corta só em 390×844 (248 px de texto num campo de 265 px em 768, contra 265 px em 390). Os demais campos da
  aba cabem nos três tamanhos.
- **Sugestão ao dev:** o texto da opção já vem abreviado da origem ("... de exportação e b..."), então alargar o
  campo não resolve sozinho em 390. Mostrar a descrição abaixo do campo, como o "CST IBS/CBS" faz, resolve nos
  três tamanhos e também no modo bloqueado.

| Homolog |
|---|
| ![R13 homolog — tablet 768, a classificação cortada no "Visualizar", contornada](prints/R13-homolog-classtrib-cortada-768.png) |
| ![R14 homolog — celular 390, a mesma classificação cortada ainda mais cedo](prints/R14-homolog-visualizar-aliquotas-390.png) |


## Ajustes visuais

<!-- Defeito só de acabamento num tamanho menor — o usuário consegue fazer tudo, mas a tela fica mal acabada:
botões desalinhados, encostados, empilhados de larguras diferentes, colados no título ou no caminho, texto
quebrado no meio da palavra. Também conta no resultado e volta o card (VictorMsL, 2026-11-03, card 221 r3;
até então ia para o dev como pedido de ajuste, sem voltar). Modelo:

### VIS-NN — <o quê e onde>

- **Tamanho:** celular 390×844 (também 400 e 360) — modo dispositivo do navegador (F12 → Ctrl+Shift+M)
- **Onde:** <estado e área> (evidência R01)
- **Como reproduzir:** <caminho de menu e passos>
- **Observado:** <o que está mal acabado; dizer que nada fica cortado nem coberto>
- **Sugestão ao dev:** <o ajuste pedido: "alinhar os dois botões lado a lado e afastá-los do caminho">

| Homolog |
|---|
| ![R01 homolog — celular 390, botões contornados](prints/R01-homolog-inicial-390.png) |
-->

Nenhum ajuste visual.

## Checklist

<!-- Uma linha por estado e tamanho. Estados: tela inicial; busca com resultado; cada aba do detalhe
("Visualizar"); "+ NOVO" e "Editar", com cada aba; cada modal com ação, no "Visualizar" e no "Editar".
Tamanhos: 1366×768, tablet 768×1024 e celular 390×844 (e o tamanho que o testador usar, se ele trouxer outro).
Status: CONFORME · PROBLEMA (RESP-NN) · AJUSTE VISUAL (VIS-NN) · NÃO VERIFICADO · FORA DO ESCOPO.
Exemplo:
| Busca com resultado (BM-0208) | celular 390×844 | grid com rolagem na própria área; ações alcançáveis | R02 + medição | CONFORME |
-->

| Estado | Tamanho | Homolog | Evidência | Status |
|---|---|---|---|---|
| Tela inicial (filtros, antes de buscar) | notebook 1366×768 | sem rolagem lateral; os quatro filtros e o "BUSCAR" na tela | R01 + medição | CONFORME |
| Tela inicial (filtros, antes de buscar) | tablet 768×1024 | filtros empilhados em uma coluna, todos na tela; "BUSCAR" visível | medição | CONFORME |
| Tela inicial (filtros, antes de buscar) | celular 390×844 | menu recolhe no hambúrguer; filtros empilhados; "BUSCAR" visível | medição | CONFORME |
| Busca com resultado, linha expandida | notebook 1366×768 | grid inteira na tela; as três ações da linha alcançáveis | R02 + medição | CONFORME |
| Busca com resultado, linha expandida | tablet 768×1024 | grid cabe em 738 px, sem rolagem interna | R09 + medição | CONFORME |
| Busca com resultado, linha expandida | celular 390×844 | a grid rola dentro do próprio quadro (`#painel-grid`, 397→345 px); as três ações ficam alcançáveis e descobertas | R15 + medição | CONFORME |
| "+ NOVO" → aba "IBS / CBS / IS", bloco de IS aberto | notebook 1366×768 | diálogo 1011×1461, rola na vertical; "SALVAR" e "CANCELAR" alcançáveis e descobertos | R03, R03b, R03c | CONFORME |
| "+ NOVO" → aba "IBS / CBS / IS", bloco de IS aberto | tablet 768×1024 | diálogo 693×1480, rola na vertical; os cinco campos do IS na tela; rodapé alcançável | R10 + medição | PROBLEMA (RESP-01) |
| "+ NOVO" → aba "IBS / CBS / IS", bloco de IS aberto | celular 390×844 | diálogo 345×2495; campos em uma coluna, 265 px cada; rodapé alcançável | R16 + medição | PROBLEMA (RESP-01) |
| Modal "Selecione o CST IBS/CBS" | notebook 1366×768 | 600×514; filtro "Filtrar..."; os 18 CSTs alcançáveis rolando dentro do diálogo | R04, R04b | CONFORME |
| Modal "Selecione o CST IBS/CBS" | tablet 768×1024 | 600×642; última linha ("830 Exclusão de base de cálculo") alcançada sem rolar o fundo | R11 + medição | CONFORME |
| Modal "Selecione o CST IBS/CBS" | celular 390×844 | 360×552; cabe na largura; rola dentro | medição | CONFORME |
| Modal "Selecione o CST do IS" | notebook 1366×768 | 600×396; os 5 CSTs na tela; tem filtro | medição | CONFORME |
| Modal "Selecione o CST do IS" | tablet 768×1024 | 600×396; os 5 CSTs na tela | medição | CONFORME |
| Modal "Selecione o CST do IS" | celular 390×844 | 360×396; cabe na largura; os 5 CSTs legíveis | R17 | CONFORME |
| Modal "Selecione o Crédito Presumido IBS" | notebook 1366×768 | 600×514; a lista rola dentro do diálogo (827→384 px), sem rolar o fundo | R07 + medição | CONFORME |
| Modal "Selecione o Crédito Presumido IBS" | tablet 768×1024 | 600×642; última linha alcançada rolando dentro | medição | CONFORME |
| Modal "Selecione o Crédito Presumido IBS" | celular 390×844 | 360×575; cabe na largura; rola dentro | medição | CONFORME |
| "Visualizar" → aba "IBS / CBS / IS" | notebook 1366×768 | diálogo 1011×1509; "FECHAR" fora da janela, mas alcançado rolando o próprio modal, descoberto | R05 + medição | CONFORME |
| "Visualizar" → aba "IBS / CBS / IS" | tablet 768×1024 | diálogo 693×1651; "FECHAR" alcançável; **a "Classificação Tributária" fica cortada e o campo está bloqueado** | R12, R13 | PROBLEMA (RESP-01) |
| "Visualizar" → aba "IBS / CBS / IS" | celular 390×844 | diálogo 345×2543; a tabela de alíquotas rola dentro do quadro e todos os valores ficam legíveis; **a classificação do IBS/CBS e a do IS ficam cortadas** | R14 | PROBLEMA (RESP-01) |
| "Editar" → aba "IBS / CBS / IS" | notebook 1366×768 | diálogo 1011×1509; "SALVAR" e "CANCELAR" alcançáveis rolando o modal, descobertos | medição | CONFORME |
| "Editar" → aba "IBS / CBS / IS" | tablet 768×1024 | diálogo 693×1651; rodapé alcançável; **mesma classificação cortada**, mas aqui dá para abrir a lista | medição | PROBLEMA (RESP-01) |
| "Editar" → aba "IBS / CBS / IS" | celular 390×844 | diálogo 345×2543; rodapé alcançável; **mesma classificação cortada** | medição | PROBLEMA (RESP-01) |
| Confirmação de exclusão | notebook 1366×768 | 600×119; "CANCELAR" e "EXCLUIR" na tela e descobertos | R08 | CONFORME |
| Confirmação de exclusão | tablet 768×1024 | 600×119; os dois botões na tela e descobertos | medição | CONFORME |
| Confirmação de exclusão | celular 390×844 | 360×143; os dois botões na tela e descobertos | R18 | CONFORME |

## Evidências

<!-- Prints só da homolog, com a largura no nome: R01-homolog-inicial-1366.png, R01-homolog-inicial-768.png,
R01-homolog-inicial-390.png. "R" para não colidir com os PNN da validação, que ficam na mesma pasta prints/.
Uma tabela por estado, com os três tamanhos, quando ajudar a ler. -->

### Notebook 1366×768

| Homolog |
|---|
| ![R01 homolog — tela inicial, filtros e grid](prints/R01-homolog-tela-inicial-1366.png) |
| ![R01b homolog — o filtro "Unidade de Negócio" com a opção mais longa (descartado: select nativo, filtro que já existia)](prints/R01b-homolog-filtro-unidade-cortado-1366.png) |
| ![R02 homolog — busca com resultado](prints/R02-homolog-busca-resultado-1366.png) |
| ![R03 homolog — "+ NOVO" com a aba "IBS / CBS / IS"](prints/R03-homolog-novo-aba-ibscbsis-1366.png) |
| ![R03b homolog — o rodapé do "+ NOVO" alcançado rolando o modal](prints/R03b-homolog-novo-rodape-1366.png) |
| ![R03c homolog — o bloco de Imposto Seletivo aberto](prints/R03c-homolog-novo-bloco-is-1366.png) |
| ![R04 homolog — modal "Selecione o CST IBS/CBS"](prints/R04-homolog-modal-cst-1366.png) |
| ![R04b homolog — a última linha do modal alcançada rolando dentro do diálogo](prints/R04b-homolog-modal-cst-ultima-linha-1366.png) |
| ![R05 homolog — "Visualizar" com a aba "IBS / CBS / IS"](prints/R05-homolog-visualizar-aba-1366.png) |
| ![R07 homolog — modal "Selecione o Crédito Presumido IBS"](prints/R07-homolog-modal-credito-presumido-1366.png) |
| ![R08 homolog — confirmação de exclusão](prints/R08-homolog-confirmacao-exclusao-1366.png) |

### Tablet 768×1024

| Homolog |
|---|
| ![R09 homolog — busca com resultado, filtros empilhados](prints/R09-homolog-busca-resultado-768.png) |
| ![R10 homolog — "+ NOVO" com a aba e o bloco de IS aberto](prints/R10-homolog-novo-aba-ibscbsis-768.png) |
| ![R11 homolog — modal "Selecione o CST IBS/CBS"](prints/R11-homolog-modal-cst-768.png) |
| ![R12 homolog — "Visualizar" com a aba "IBS / CBS / IS"](prints/R12-homolog-visualizar-aba-768.png) |
| ![R13 homolog — a "Classificação Tributária" cortada (RESP-01)](prints/R13-homolog-classtrib-cortada-768.png) |

### Celular 390×844

| Homolog |
|---|
| ![R14 homolog — "Visualizar": a tabela de alíquotas rola dentro do quadro; a classificação cortada no topo (RESP-01)](prints/R14-homolog-visualizar-aliquotas-390.png) |
| ![R15 homolog — busca com resultado, grid rolando no próprio quadro](prints/R15-homolog-busca-resultado-390.png) |
| ![R16 homolog — "+ NOVO" com o bloco de IS e o rodapé alcançável](prints/R16-homolog-novo-aba-ibscbsis-390.png) |
| ![R17 homolog — modal "Selecione o CST do IS"](prints/R17-homolog-modal-cst-is-390.png) |
| ![R18 homolog — confirmação de exclusão](prints/R18-homolog-confirmacao-exclusao-390.png) |


## Histórico

- 2026-12-28 — responsividade aberta por Matheus Nascimento.
- 2026-12-28 — varredura dos três tamanhos na tela .NET Core: 9 estados × 3 tamanhos = 27 itens, todos medidos
  pelo agente (Playwright + `medir.js`), sem passo a passo para o testador.
- 2026-12-28 — **descartado por decisão do agente, registrado aqui**: em 1366×768 o filtro "Unidade de Negócio"
  não comporta "METALVALE PRODUTOS PARA CALC LTDA" (255 px num campo de 232 px). É `<select>` nativo — a lista
  abre inteira — e é filtro da tela, que já existia antes desta entrega (R01b).
- 2026-12-28 — **decisão do testador** (Matheus Nascimento): Achado 5 → **problema MÉDIA (RESP-01)**. Achado 6
  (o CFOP do cabeçalho da aba cortado já em 1920×1080) ficou **fora daqui**: não depende do tamanho da janela,
  e foi para o `relatorio.md` como observação.
- 2026-12-28 — `atrito:` o `medir.js` lista como `cobertos` os campos do formulário de trás quando há um modal de
  lookup sobreposto. São falsos positivos previsíveis, conferidos um a um à mão nas três larguras.
