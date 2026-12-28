# Responsividade (homolog) — card 3044 · Administração > Parâmetros > Parâmetros - Unidade de Negócio

| Campo | Valor |
|---|---|
| Card | 3044 |
| Tela | Administração > Parâmetros > Parâmetros - Unidade de Negócio |
| Testador | Matheus Nascimento |
| Data | 2026-12-27 |
| Rodada | r1 |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | CONFORME |

## Resumo

**Resultado:** CONFORME — a aba "ESQUADRIAS" continua inteira e usável em 1366×768, no tablet 768×1024 e no
celular 390×844, e também nos 360 px que o card exige por escrito.

**Contagem:** 0 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 ajuste(s) visual(is) · 10 de 10 itens verificados

- Nenhum problema de responsividade.
- Nenhum ajuste visual.
- Nenhum item não verificado.
- Descartado: achado 18 — nome da unidade cortado na lista do filtro, no celular (fora do que esta entrega
  criou ou mudou).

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

Nenhum problema.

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
| Tela inicial (filtro "Unidade de Negócio") | 1366×768 | filtro e "BUSCAR" na tela; nada fora, nada coberto | R10 + medição | CONFORME |
| Tela inicial (filtro "Unidade de Negócio") | tablet 768×1024 | menu recolhe no "☰"; filtro e "BUSCAR" inteiros | R12 + medição | CONFORME |
| Tela inicial (filtro "Unidade de Negócio") | celular 390×844 | filtro e "BUSCAR" alcançáveis; o nome da unidade escolhida não cabe no campo de 290 px — descartado (achado 18) | R11 + medição | CONFORME |
| Aba "ESQUADRIAS" — os 3 blocos | 1366×768 | 9 abas numa linha; margens em 2×2 e plano de corte em 4 colunas; os 10 ícones alinhados | R01, R02 + medição | CONFORME |
| Aba "ESQUADRIAS" — os 3 blocos | tablet 768×1024 | abas em 2 linhas; campos em 2 colunas; nada fora, cortado nem coberto | R03 + medição | CONFORME |
| Aba "ESQUADRIAS" — os 3 blocos | celular 390×844 | abas em 4 linhas; tudo numa coluna; "SALVAR" e "FECHAR" lado a lado, de larguras iguais (148 px) | R04, R05 + medição | CONFORME |
| Aba "ESQUADRIAS" — os 3 blocos | celular 360×800 | os 10 ícones dentro da tela; todos os campos com 30 px de altura; o rótulo que quebra leva o ícone junto | R06 + medição | CONFORME |
| Confirmação do "FECHAR" | 1366×768 | diálogo 600×119; "CANCELAR" e "OK" no rodapé, alcançáveis | R09 + medição | CONFORME |
| Confirmação do "FECHAR" | tablet 768×1024 | diálogo 600×119, dentro da janela | R08 + medição | CONFORME |
| Confirmação do "FECHAR" | celular 390×844 | diálogo 360×143; texto em 2 linhas, inteiro; rodapé alcançável | R07 + medição | CONFORME |

## Evidências

<!-- Prints só da homolog, com a largura no nome: R01-homolog-inicial-1366.png, R01-homolog-inicial-768.png,
R01-homolog-inicial-390.png. "R" para não colidir com os PNN da validação, que ficam na mesma pasta prints/.
Uma tabela por estado, com os três tamanhos, quando ajudar a ler. -->

### Tela inicial (filtro)

| Homolog |
|---|
| ![R10 homolog — 1366×768, filtro e "BUSCAR"](prints/R10-homolog-tela-inicial-1366.png) |
| ![R12 homolog — tablet 768×1024](prints/R12-homolog-tela-inicial-768.png) |
| ![R11 homolog — celular 390×844](prints/R11-homolog-tela-inicial-390.png) |

### Aba "ESQUADRIAS"

| Homolog |
|---|
| ![R01 homolog — 1366×768, as 9 abas e os blocos "MARGENS PADRÃO" e "PLANO DE CORTE"](prints/R01-homolog-aba-esquadrias-1366.png) |
| ![R02 homolog — 1366×768, o bloco "CÁLCULO" com os quatro rádios](prints/R02-homolog-aba-esquadrias-calculo-1366.png) |
| ![R03 homolog — tablet 768×1024, abas em duas linhas e campos em duas colunas](prints/R03-homolog-aba-esquadrias-768.png) |
| ![R04 homolog — celular 390×844, topo com "SALVAR" e "FECHAR" e as abas em quatro linhas](prints/R04-homolog-aba-esquadrias-390.png) |
| ![R05 homolog — celular 390×844, o bloco "CÁLCULO"](prints/R05-homolog-calculo-390.png) |
| ![R06 homolog — celular 360×800, o rótulo "A medida digitada no orçamento é do" quebrado em duas linhas, com o ícone no fim do texto](prints/R06-homolog-calculo-360.png) |

### Confirmação do "FECHAR"

| Homolog |
|---|
| ![R09 homolog — 1366×768](prints/R09-homolog-confirmacao-fechar-1366.png) |
| ![R08 homolog — tablet 768×1024](prints/R08-homolog-confirmacao-fechar-768.png) |
| ![R07 homolog — celular 390×844, diálogo de 360×143 com "CANCELAR" e "OK"](prints/R07-homolog-confirmacao-fechar-390.png) |

## Histórico

- 2026-12-27 — responsividade aberta por Matheus Nascimento.
- 2026-12-27 — Checklist montado sobre o que a entrega criou ou mudou: 3 estados × 3 tamanhos = 9 itens, mais a aba
  "ESQUADRIAS" em 360 px = 10 itens. O 360 px entrou porque o próprio card 3044 o exige por escrito: o ícone "não pode
  mudar a altura do campo nem desalinhar o rótulo, inclusive em 768 px e 360 px". A tela não tem "+ NOVO" nem grid de
  resultado; a barra das 9 abas foi medida dentro do estado do formulário, não como estado à parte.
- 2026-12-27 — Largura conferida a cada tamanho pelo `innerWidth` do `medir.js`: 1366, 768, 390 e 360 bateram exatos,
  com `devicePixelRatio` 1. Nenhum ajuste de escala foi preciso.
- 2026-12-27 — Em 390 px, o primeiro print do topo deu os botões "SALVAR" e "FECHAR" por baixo da barra preta. Não era
  cobertura: o contêiner `#conteudo` estava rolado. Com ele no topo, `document.elementFromPoint` no centro de cada botão
  devolveu o próprio botão. Print refeito (R04). Não virou achado.
- 2026-12-27 — O que o card cobra verbatim foi medido em 360 px: os 10 ícones ficam dentro da tela, depois do texto do
  rótulo, e **todos** os campos mantêm 30 px de altura. O rótulo "A medida digitada no orçamento é do" quebra em duas
  linhas nessa largura e leva o ícone colado ao fim do texto — quebra de linha inteira, que é livre.
- 2026-12-27 — A confirmação do "FECHAR" foi aberta alterando um campo e saindo sem gravar; saída pelo "CANCELAR" nos
  dois primeiros tamanhos e pelo "OK" no fim, que descarta a alteração. Nada foi gravado nesta etapa.
- 2026-12-27 — Achado 18 (nome da unidade cortado na lista "Unidade de Negócio", em 390 px) mostrado ao testador com a
  imagem `comparacoes/achado-18-lista-cortada-filtro.png`. **Decisão de Matheus Nascimento: descartar.** O filtro não é
  da aba "ESQUADRIAS" — a tela já existia antes desta entrega (paridade encerrada no card 201) —, o nome completo
  aparece no cabeçalho do formulário depois do "BUSCAR" e o `admin44` alcança uma unidade só. A linha do checklist
  ficou CONFORME. Não foi registrado como achado conhecido.
- 2026-12-27 — Responsividade encerrada: CONFORME, 10 de 10 itens verificados, nenhum problema e nenhum ajuste visual.
