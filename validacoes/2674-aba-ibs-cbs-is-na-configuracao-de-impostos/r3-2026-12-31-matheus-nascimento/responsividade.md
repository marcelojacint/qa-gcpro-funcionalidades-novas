# Responsividade (homolog) — card 2674 · Faturamento > Parâmetros > "Configurações de Impostos"

| Campo | Valor |
|---|---|
| Card | 2674 |
| Tela | Faturamento > Parâmetros > "Configurações de Impostos" |
| Testador | Matheus Nascimento |
| Data | 2026-12-31 |
| Rodada | r3 (anterior: `validacoes/2674-aba-ibs-cbs-is-na-configuracao-de-impostos/r2-2026-12-27-matheus-nascimento`) |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | NÃO CONFORME |

## Resumo

**Resultado:** NÃO CONFORME — a tela segue usável nos três tamanhos (nada fora de alcance, nada coberto, modais
rolando dentro de si) e o r2 RESP-01 foi corrigido, mas no celular os valores da tabela de alíquotas ficam cortados
pelo "%" e a alíquota efetiva se lê errado.

**Contagem:** 1 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 1) · 0 ajuste(s) visual(is) · 27 de 27 itens verificados

- RESP-02 (BAIXA) — no celular, os valores da tabela "ALÍQUOTAS IBS E CBS" ficam cortados pelo "%", e a alíquota
  efetiva se lê errado
- Corrigidos da rodada anterior: r2 RESP-01

<!-- No encerramento: o resultado em uma frase (a tela continua usável ou não em 1366×768, no tablet e no
celular), a linha de contagem exatamente como o conferir_responsividade.py imprime e uma lista com:
- uma linha por problema, do mais grave para o mais leve: "- RESP-01 (ALTA) — título";
- uma linha por ajuste visual: "- Ajuste visual: VIS-01 — título";
- uma linha com o que ficou sem verificar, se houver: "- Não verificados: 3 (modal Importar no celular…)";
- no reteste, uma linha com os corrigidos: "- Corrigidos da rodada anterior: r1 RESP-01, r1 VIS-01". -->

## Rodada anterior

| Item | Situação | Evidência |
|---|---|---|
| r2 RESP-01 — a "Classificação Tributária" escolhida fica cortada no tablet e no celular, e no "Visualizar" não há como lê-la | CORRIGIDO — o select continua estreito, mas a classificação escolhida aparece inteira, em texto, logo abaixo do campo (IBS/CBS e IS), em 768×1024 e 390×844, também no "Visualizar" com o campo bloqueado — o caminho que a sugestão da r2 pedia ("o texto abaixo do campo, como o CST IBS/CBS já faz") | R14, R15, R24, R25 |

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

### RESP-02 — no celular, os valores da tabela "ALÍQUOTAS IBS E CBS" ficam cortados pelo "%", e a alíquota efetiva se lê errado

- **Severidade:** BAIXA
- **Tamanho:** celular 390×844 — modo dispositivo do navegador (F12 → Ctrl+Shift+M). Em 1366×768 e em 768×1024 os
  valores aparecem inteiros.
- **Onde:** "Visualizar" (e "Editar") de uma configuração com reforma → aba "IBS / CBS / IS" → quadro "ALÍQUOTAS IBS E
  CBS", colunas "% REDUÇÃO" e "ALÍQUOTA EFETIVA" (evidências R56, R57)
- **Como reproduzir:** Faturamento > Parâmetros > Configurações de Impostos → pôr a janela em 390×844 → "Unidade de
  Negócio" = L A MASO ME → "CFOP" = 5401 → "BUSCAR" → "Visualizar" (o olho) na linha "QA 2674 R2" (configuração 797)
  → aba "IBS / CBS / IS" → descer até "ALÍQUOTAS IBS E CBS" → rolar a tabela para a direita até "ALÍQUOTA EFETIVA"
- **Observado:** a tabela rola para o lado dentro do próprio quadro (265 px visíveis de 490 px), o que é livre, mas os
  campos ficam com 63 a 65 px e o símbolo "%" ocupa parte deles. O "% REDUÇÃO" do IBS Estadual mostra "50,0" em vez de
  "50,00"; a "ALÍQUOTA EFETIVA" corta o "%" ao meio e "0,6150%" aparece como "0,61509" — o mesmo com "4,56009" e
  "7,89009". No "Visualizar" os campos estão bloqueados: não dá para clicar e andar com as setas para ler o valor. A
  "Carga efetiva total (IBS + CBS)" ("13,0650%") aparece inteira.
- **Esperado:** em 390×844, cada valor da tabela aparece inteiro, sem o "%" sobreposto ou cortado — "50,00" e
  "0,6150%" legíveis como estão gravados —, também no "Visualizar".
- **Outras ocorrências:** o mesmo corte no "Editar" (ali dá para clicar no campo e ler) e nas três linhas da tabela
  (IBS Estadual, IBS Municipal e CBS). Já aparecia no print do celular da r2 (R14 da r2), que o deu como legível; a
  r3 o mediu e o testador decidiu registrá-lo (2026-12-31).
- **Sugestão ao dev:** dar largura mínima aos campos da tabela no celular (ou deixar a tabela rolar com colunas mais
  largas), ou tirar o "%" de dentro do campo da alíquota efetiva, que já traz o "%" no próprio valor.

| Homolog |
|---|
| ![R57 homolog — celular 390, a alíquota efetiva cortada ("0,61509"), contornada](prints/R57-homolog-visualizar-aliquota-efetiva-cortada-390.png) |
| ![R56 homolog — celular 390, a redução "50,00" aparecendo como "50,0", contornada](prints/R56-homolog-visualizar-reducao-cortada-390.png) |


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
| Tela inicial (filtros, antes de buscar) | notebook 1366×768 | sem rolagem lateral; filtros e "BUSCAR" na tela. A lista "Unidade de Negócio" não comporta "METALVALE PRODUTOS PARA CALC LTDA" — select nativo e filtro anterior à entrega, já descartado na r2 | R01 + medição | CONFORME |
| Tela inicial (filtros, antes de buscar) | tablet 768×1024 | filtros empilhados, todos na tela | R11 + medição | CONFORME |
| Tela inicial (filtros, antes de buscar) | celular 390×844 | menu recolhido; filtros empilhados; "BUSCAR" visível | R21 + medição | CONFORME |
| Busca com resultado, linha expandida (797) | notebook 1366×768 | detalhe com as duas tabelas (ICMS/IPI/PIS/COFINS e CST/Classificação); as três ações da linha alcançáveis | R02 + medição | CONFORME |
| Busca com resultado, linha expandida (797) | tablet 768×1024 | grid cabe sem rolagem; as duas tabelas do detalhe na tela | R12 + medição | CONFORME |
| Busca com resultado, linha expandida (797) | celular 390×844 | a grid rola dentro do próprio quadro (`#painel-grid`, 345→397 px); ações e detalhe alcançáveis | R22 + medição | CONFORME |
| "+ NOVO" → aba "IBS / CBS / IS", bloco de IS aberto | notebook 1366×768 | diálogo 1011×1461, rola na vertical; "CANCELAR" e "SALVAR" alcançáveis | R07 + medição | CONFORME |
| "+ NOVO" → aba "IBS / CBS / IS", bloco de IS aberto | tablet 768×1024 | diálogo 693×1603, rola; rodapé alcançável | R17 + medição | CONFORME |
| "+ NOVO" → aba "IBS / CBS / IS", bloco de IS aberto | celular 390×844 | diálogo 345×2495, campos em uma coluna; rodapé alcançável; a tabela de alíquotas (zeradas) rola no quadro | R27 + medição | CONFORME |
| Modal "Selecione o CST IBS/CBS" | notebook 1366×768 | 600×514; rola dentro do diálogo | R08 + medição | CONFORME |
| Modal "Selecione o CST IBS/CBS" | tablet 768×1024 | 600×642; rola dentro do diálogo | R18 + medição | CONFORME |
| Modal "Selecione o CST IBS/CBS" | celular 390×844 | 360×552; cabe na largura; rola dentro | R28 + medição | CONFORME |
| Modal "Selecione o Crédito Presumido IBS" ("Editar") | notebook 1366×768 | 600×514; nada fora do diálogo | R33 + medição | CONFORME |
| Modal "Selecione o Crédito Presumido IBS" ("Editar") | tablet 768×1024 | 600×642; nada fora do diálogo | R43 + medição | CONFORME |
| Modal "Selecione o Crédito Presumido IBS" ("Editar") | celular 390×844 | 360×575; cabe na largura; rola dentro | R53 + medição | CONFORME |
| Modal "Selecione o CST do IS" ("Editar") | notebook 1366×768 | 600×396; os 5 CSTs na tela | R34 + medição | CONFORME |
| Modal "Selecione o CST do IS" ("Editar") | tablet 768×1024 | 600×396; os 5 CSTs na tela | R44 + medição | CONFORME |
| Modal "Selecione o CST do IS" ("Editar") | celular 390×844 | 360×396; cabe na largura | R54 + medição | CONFORME |
| "Visualizar" (797) → aba "IBS / CBS / IS" | notebook 1366×768 | diálogo 1011×1605; "FECHAR" alcançado rolando o modal; classificações inteiras no campo e abaixo dele; tabela de alíquotas inteira | R03, R04, R05, R31 + medição | CONFORME |
| "Visualizar" (797) → aba "IBS / CBS / IS" | tablet 768×1024 | diálogo 693×1795; o select da classificação corta, mas o texto inteiro aparece abaixo (r2 RESP-01 corrigido); tabela de alíquotas inteira | R13, R14, R15, R41 + medição | CONFORME |
| "Visualizar" (797) → aba "IBS / CBS / IS" | celular 390×844 | diálogo 345×2735; classificações inteiras abaixo do campo; **a tabela de alíquotas corta "50,00" e "0,6150%" pelo "%"** | R23, R24, R25, R51, R52, R56, R57 | PROBLEMA (RESP-02) |
| "Editar" (797) → aba "IBS / CBS / IS" | notebook 1366×768 | diálogo 1011×1605; "CANCELAR" e "SALVAR" alcançáveis rolando o modal | R06 + medição | CONFORME |
| "Editar" (797) → aba "IBS / CBS / IS" | tablet 768×1024 | diálogo 693×1795; rodapé alcançável; classificação inteira abaixo do campo | R16 + medição | CONFORME |
| "Editar" (797) → aba "IBS / CBS / IS" | celular 390×844 | diálogo 345×2735; rodapé alcançável; **mesmo corte da tabela de alíquotas** (aqui dá para clicar no campo) | R26 + medição | PROBLEMA (RESP-02) |
| Confirmação de exclusão (797, cancelada) | notebook 1366×768 | 600×119; "CANCELAR" e "EXCLUIR" na tela e descobertos | R35 + medição | CONFORME |
| Confirmação de exclusão (797, cancelada) | tablet 768×1024 | 600×119; os dois botões descobertos | R45 + medição | CONFORME |
| Confirmação de exclusão (797, cancelada) | celular 390×844 | 360×143; os dois botões descobertos | R55 + medição | CONFORME |

## Evidências

<!-- Prints só da homolog, com a largura no nome: R01-homolog-inicial-1366.png, R01-homolog-inicial-768.png,
R01-homolog-inicial-390.png. "R" para não colidir com os PNN da validação, que ficam na mesma pasta prints/.
Uma tabela por estado, com os três tamanhos, quando ajudar a ler. -->

### Notebook 1366×768

| Homolog |
|---|
| ![R01 homolog — tela inicial](prints/R01-homolog-inicial-1366.png) |
| ![R02 homolog — busca com a linha da 797 expandida: as duas tabelas do detalhe](prints/R02-homolog-busca-detalhe-1366.png) |
| ![R03 homolog — "Visualizar" com a aba "IBS / CBS / IS"](prints/R03-homolog-visualizar-aba-1366.png) |
| ![R04 homolog — a classificação do IBS/CBS no campo e inteira abaixo dele](prints/R04-homolog-visualizar-classtrib-1366.png) |
| ![R05 homolog — a classificação do IS](prints/R05-homolog-visualizar-classtrib-is-1366.png) |
| ![R06 homolog — "Editar" com a aba](prints/R06-homolog-editar-aba-1366.png) |
| ![R07 homolog — "+ NOVO" com a aba e o bloco de IS](prints/R07-homolog-novo-aba-1366.png) |
| ![R08 homolog — modal "Selecione o CST IBS/CBS"](prints/R08-homolog-modal-cst-1366.png) |
| ![R31 homolog — a tabela de alíquotas inteira](prints/R31-homolog-visualizar-aliquotas-1366.png) |
| ![R33 homolog — modal "Selecione o Crédito Presumido IBS"](prints/R33-homolog-editar-modal-credpres-ibs-1366.png) |
| ![R34 homolog — modal "Selecione o CST do IS"](prints/R34-homolog-editar-modal-cst-is-1366.png) |
| ![R35 homolog — confirmação de exclusão](prints/R35-homolog-confirmacao-exclusao-1366.png) |

### Tablet 768×1024

| Homolog |
|---|
| ![R11 homolog — tela inicial](prints/R11-homolog-inicial-768.png) |
| ![R12 homolog — busca com a linha expandida](prints/R12-homolog-busca-detalhe-768.png) |
| ![R13 homolog — "Visualizar" com a aba](prints/R13-homolog-visualizar-aba-768.png) |
| ![R14 homolog — a classificação do IBS/CBS inteira abaixo do campo (r2 RESP-01 corrigido)](prints/R14-homolog-visualizar-classtrib-768.png) |
| ![R15 homolog — a classificação do IS](prints/R15-homolog-visualizar-classtrib-is-768.png) |
| ![R16 homolog — "Editar" com a aba](prints/R16-homolog-editar-aba-768.png) |
| ![R17 homolog — "+ NOVO" com a aba](prints/R17-homolog-novo-aba-768.png) |
| ![R18 homolog — modal "Selecione o CST IBS/CBS"](prints/R18-homolog-modal-cst-768.png) |
| ![R41 homolog — a tabela de alíquotas inteira](prints/R41-homolog-visualizar-aliquotas-768.png) |
| ![R43 homolog — modal "Selecione o Crédito Presumido IBS"](prints/R43-homolog-editar-modal-credpres-ibs-768.png) |
| ![R44 homolog — modal "Selecione o CST do IS"](prints/R44-homolog-editar-modal-cst-is-768.png) |
| ![R45 homolog — confirmação de exclusão](prints/R45-homolog-confirmacao-exclusao-768.png) |

### Celular 390×844

| Homolog |
|---|
| ![R21 homolog — tela inicial](prints/R21-homolog-inicial-390.png) |
| ![R22 homolog — busca com a linha expandida, grid rolando no quadro](prints/R22-homolog-busca-detalhe-390.png) |
| ![R23 homolog — "Visualizar" com a aba](prints/R23-homolog-visualizar-aba-390.png) |
| ![R24 homolog — a classificação do IBS/CBS inteira abaixo do campo (r2 RESP-01 corrigido)](prints/R24-homolog-visualizar-classtrib-390.png) |
| ![R25 homolog — a classificação do IS](prints/R25-homolog-visualizar-classtrib-is-390.png) |
| ![R26 homolog — "Editar" com a aba](prints/R26-homolog-editar-aba-390.png) |
| ![R27 homolog — "+ NOVO" com o bloco de IS](prints/R27-homolog-novo-aba-390.png) |
| ![R28 homolog — modal "Selecione o CST IBS/CBS"](prints/R28-homolog-modal-cst-390.png) |
| ![R51 homolog — a tabela de alíquotas, início](prints/R51-homolog-visualizar-aliquotas-390.png) |
| ![R52 homolog — a tabela rolada até a alíquota efetiva](prints/R52-homolog-visualizar-aliquotas-rolada-390.png) |
| ![R53 homolog — modal "Selecione o Crédito Presumido IBS"](prints/R53-homolog-editar-modal-credpres-ibs-390.png) |
| ![R54 homolog — modal "Selecione o CST do IS"](prints/R54-homolog-editar-modal-cst-is-390.png) |
| ![R55 homolog — confirmação de exclusão](prints/R55-homolog-confirmacao-exclusao-390.png) |
| ![R56 homolog — a redução "50,00" vista como "50,0" (RESP-02)](prints/R56-homolog-visualizar-reducao-cortada-390.png) |
| ![R57 homolog — a alíquota efetiva cortada (RESP-02)](prints/R57-homolog-visualizar-aliquota-efetiva-cortada-390.png) |

## Histórico

- 2026-12-31 — responsividade aberta por Matheus Nascimento.
- 2026-12-31 — reteste chamado no encerramento da validação r3, modo navegador. Tela .NET Core: 9 estados × 3
  tamanhos = 27 itens, todos medidos pelo agente (Playwright + `medir.js`, largura conferida em cada tamanho, escala 1),
  massa 797 (CFOP 5401, L A MASO ME), sem gravar nada: o "+ NOVO" foi fechado sem salvar e a exclusão só aberta e
  cancelada, com as requisições de gravação bloqueadas no navegador. A legada não entra (só a homolog nova).
- 2026-12-31 — r2 RESP-01 **corrigido**: a classificação escolhida aparece inteira abaixo do campo em 768 e 390,
  também no "Visualizar".
- 2026-12-31 — **decisão do testador** (Matheus Nascimento): Achado 1 (valores da tabela de alíquotas cortados pelo
  "%" em 390) → "Problema baixa" (RESP-02). O corte já estava no print R14 da r2, que o deu como legível.
- 2026-12-31 — `atrito:` de novo os `cobertos` falsos com o modal de lookup sobreposto ao formulário (a r2 já
  anotou), conferidos à mão.
- 2026-12-31 — encerrada: NÃO CONFORME (1 problema BAIXA, 27 de 27 itens verificados).
