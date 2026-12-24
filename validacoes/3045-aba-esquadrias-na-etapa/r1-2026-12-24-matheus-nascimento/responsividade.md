# Responsividade (homolog) — card 3045 · PCP > Produção > Etapa

| Campo | Valor |
|---|---|
| Card | 3045 |
| Tela | PCP > Produção > Etapa |
| Testador | Matheus Nascimento |
| Data | 2026-12-24 |
| Rodada | r1 |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | CONFORME |

## Resumo

**Resultado:** CONFORME — a tela de Etapa, com a aba "Esquadrias" nova, continua inteiramente usável em
1366×768, no tablet 768×1024 e no celular 390×844: nenhum campo, botão ou coluna fora de alcance, nenhum
diálogo maior que a janela e nenhum rodapé inalcançável.

**Contagem:** 0 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 ajuste(s) visual(is) · 18 de 18 itens verificados

- Nenhum problema.
- Nenhum ajuste visual.
- No celular, a grid de resultado rola dentro do próprio quadro e as ações da linha ficam alcançáveis: é
  reorganização livre, não vira item.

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
| Tela inicial, com os filtros | 1366×768 | filtros "Nome", "Posto" e "Situação" lado a lado, "+ NOVO" no alto à direita; nada fora da janela, nada coberto | R01 + medição | CONFORME |
| Tela inicial, com os filtros | tablet 768×1024 | menu lateral recolhido no botão de hambúrguer, filtros empilhados, "+ NOVO" no alto; nada fora da janela | medição | CONFORME |
| Tela inicial, com os filtros | celular 390×844 | tudo empilhado numa coluna, "+ NOVO" em largura cheia; nada fora da janela | R12 + medição | CONFORME |
| Busca com resultado (4 etapas) | 1366×768 | as seis colunas cabem na janela e as ações da linha ficam à vista | R02 + medição | CONFORME |
| Busca com resultado (4 etapas) | tablet 768×1024 | as seis colunas cabem; "Total: 4 registro(s)" visível | R10 + medição | CONFORME |
| Busca com resultado (4 etapas) | celular 390×844 | a grid rola dentro do próprio quadro (`#painel-grid`, 345 px de janela para 499 px de conteúdo); rolando para o lado, "Situação" e "Ações" aparecem e os ícones de editar e excluir ficam alcançáveis — reorganização livre, a página não rola para o lado | R06 + R07 + medição | CONFORME |
| "+ Novo" → aba "Dados" | 1366×768 | diálogo de 600×413, cabe na janela, rodapé "FECHAR" e "SALVAR" alcançável | medição | CONFORME |
| "+ Novo" → aba "Dados" | tablet 768×1024 | diálogo de 600×482, cabe na janela, rodapé alcançável | medição | CONFORME |
| "+ Novo" → aba "Dados" | celular 390×844 | diálogo de 360×482, cabe na janela, campos empilhados, rodapé alcançável | medição | CONFORME |
| "+ Novo" → aba "Esquadrias" | 1366×768 | diálogo de 600×389; "Ordem no acompanhamento" e "Peso no acompanhamento (%)" lado a lado, os dois ícones de ajuda à direita dos rótulos, a frase cinza e o medidor da soma inteiros | medição | CONFORME |
| "+ Novo" → aba "Esquadrias" | tablet 768×1024 | diálogo de 600×389, mesmo arranjo do 1366; nada cortado nem coberto | R11 + medição | CONFORME |
| "+ Novo" → aba "Esquadrias" | celular 390×844 | diálogo de 360×479; os dois campos empilham um sobre o outro (livre), a frase cinza quebra em três linhas inteiras, a caixa "Marcada na obra" e o medidor "Soma dos pesos: 110% (sobram 10%)" ficam legíveis; rodapé alcançável | R08 + medição | CONFORME |
| "Editar" (QA ETAPA 3045 A) → aba "Esquadrias" | 1366×768 | diálogo de 600×389 com ordem 2, peso 50,00 e a caixa marcada; nada fora, nada coberto | R03 + medição | CONFORME |
| "Editar" (QA ETAPA 3045 A) → aba "Esquadrias" | tablet 768×1024 | o mesmo arranjo, diálogo centrado sobre a tela; rodapé "FECHAR" e "SALVAR" à vista | R04 + medição | CONFORME |
| "Editar" (QA ETAPA 3045 A) → aba "Esquadrias" | celular 390×844 | diálogo de 360×500; campos empilhados, "Vai ser marcada à mão na tela de Acompanhamento." em duas linhas inteiras, rodapé alcançável sem rolar o fundo | R05 + medição | CONFORME |
| Confirmação de exclusão | 1366×768 | "Deseja realmente excluir esta etapa?" num diálogo de 600×119, com "CANCELAR" e "EXCLUIR" alcançáveis | medição | CONFORME |
| Confirmação de exclusão | tablet 768×1024 | diálogo de 600×119, os dois botões alcançáveis | medição | CONFORME |
| Confirmação de exclusão | celular 390×844 | diálogo de 360×119, a pergunta inteira e os dois botões lado a lado, alcançáveis | R09 + medição | CONFORME |

## Evidências

<!-- Prints só da homolog, com a largura no nome: R01-homolog-inicial-1366.png, R01-homolog-inicial-768.png,
R01-homolog-inicial-390.png. "R" para não colidir com os PNN da validação, que ficam na mesma pasta prints/.
Uma tabela por estado, com os três tamanhos, quando ajudar a ler. -->

## Histórico

- 2026-12-24 — responsividade aberta por Matheus Nascimento.
- 2026-12-24 — medidos 6 estados × 3 tamanhos = 18 itens, com o `medir.js` em cada um e print dos estados que a
  entrega criou ou mudou. A largura bateu exata nos três tamanhos (escala 1, sem o ajuste de escala que outros
  cards precisaram).
- 2026-12-24 — nenhum achado: `fora`, `cobertos`, `cortados`, `soRolandoOFundo`, `vazando`, `camposEstreitos` e
  `moedaQuebrada` vieram vazios nos 18 itens, e todos os diálogos deram `cabeNaJanela: true` com o rodapé
  ("FECHAR"/"SALVAR" e "CANCELAR"/"EXCLUIR") alcançável.
- 2026-12-24 — responsividade ENCERRADA, resultado CONFORME.
