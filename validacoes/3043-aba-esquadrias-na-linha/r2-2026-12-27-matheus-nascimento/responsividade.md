# Responsividade (homolog) — card 3043 · Comercial > Desenvolvimento de Produtos > Linha

| Campo | Valor |
|---|---|
| Card | 3043 |
| Tela | Comercial > Desenvolvimento de Produtos > Linha |
| Testador | Matheus Nascimento |
| Data | 2026-12-27 |
| Rodada | r2 (anterior: `validacoes/3043-aba-esquadrias-na-linha/r1-2026-12-23-matheus-nascimento`) |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | CONFORME |

## Resumo

**Resultado:** CONFORME — a tela de Linha, com a aba “ESQUADRIAS”, continua usável por inteiro no notebook
(1366×768), no tablet (768×1024) e no celular (390×844): nada fica fora de alcance, coberto ou cortado, o
diálogo cabe na janela nos três tamanhos e o acabamento se mantém.

**Contagem:** 0 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 ajuste(s) visual(is) · 15 de 15 itens verificados

- Nenhum problema.
- Nenhum ajuste visual.
- Nada ficou sem verificar: os 5 estados da tela foram medidos nos 3 tamanhos.
- Corrigidos da rodada anterior: nenhum — a r1 já tinha saído CONFORME, sem RESP nem VIS.
- Celular físico não entrou (medição no modo dispositivo do navegador) — débito de cobertura da rodada.

## Rodada anterior

Reteste de [`r1-2026-12-23-matheus-nascimento`](../r1-2026-12-23-matheus-nascimento/responsividade.md), que
encerrou CONFORME com 15 de 15 itens.

| Item | Situação | Evidência |
|---|---|---|
| r1 — nenhum problema e nenhum ajuste visual | CONFORME, sem regressão | R01 a R16 desta rodada |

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
| Tela inicial com filtros e resultado da busca | 1366×768 | filtros e grid na tela, sem rolagem lateral; as duas ações de cada linha alcançáveis | R01 + medição | CONFORME |
| Tela inicial com filtros e resultado da busca | tablet 768×1024 | o menu lateral recolhe; filtros e grid empilham e cabem, sem rolagem lateral | R06 + medição | CONFORME |
| Tela inicial com filtros e resultado da busca | celular 390×844 | filtros e grid empilham; o nome da linha quebra em duas linhas inteiro (“QA LINHA 3043 F”); “Editar” e “Excluir” alcançáveis | R10 + medição | CONFORME |
| “+ NOVO” → aba “DADOS” | 1366×768 | diálogo de 600×541, cabe na janela; rodapé “CANCELAR”/“SALVAR” na tela | R03 + medição | CONFORME |
| “+ NOVO” → aba “DADOS” | tablet 768×1024 | diálogo de 600×541 dentro da janela, sem rolagem interna | R07 + medição | CONFORME |
| “+ NOVO” → aba “DADOS” | celular 390×844 | o diálogo encolhe para 360×541; os cinco campos e o rodapé cabem | R11 + medição | CONFORME |
| “+ NOVO” → aba “ESQUADRIAS” | 1366×768 | diálogo de 600×498; os cinco campos, os quatro ícones de ajuda e a frase cinza na tela | R04 + medição | CONFORME |
| “+ NOVO” → aba “ESQUADRIAS” | tablet 768×1024 | igual ao 1366, dentro do diálogo de 600 px | R08 + medição | CONFORME |
| “+ NOVO” → aba “ESQUADRIAS” | celular 390×844 | diálogo de 360×558; “Largura (mm)” e “Altura (mm)” seguem lado a lado com 153 px cada e cabem; nada fora da janela nem coberto | R12 + medição | CONFORME |
| “Editar” (QA LINHA 3043) → aba “ESQUADRIAS”, preenchida | 1366×768 | “QA PERFIL CONTRAMARCO 3043” aparece inteiro na lista; 15,00 / 8,00 / 25,00 / 22,50 legíveis | R05 + medição | CONFORME |
| “Editar” (QA LINHA 3043) → aba “ESQUADRIAS”, preenchida | tablet 768×1024 | o campo de margem fica ao lado de “Margem própria (%)” e cabe | R09 + medição | CONFORME |
| “Editar” (QA LINHA 3043) → aba “ESQUADRIAS”, preenchida | celular 390×844 | o campo de margem desce para a linha de baixo; o nome do perfil não é cortado; nada coberto e o rodapé na tela | R13 + medição | CONFORME |
| Confirmação de exclusão (“Deseja realmente excluir esta Linha?”) | 1366×768 | diálogo de 600×119, “CANCELAR”/“EXCLUIR” na tela e alinhados | R16 + medição | CONFORME |
| Confirmação de exclusão (“Deseja realmente excluir esta Linha?”) | tablet 768×1024 | diálogo de 600×119, dentro da janela | R15 + medição | CONFORME |
| Confirmação de exclusão (“Deseja realmente excluir esta Linha?”) | celular 390×844 | diálogo de 360×119; a pergunta cabe e os dois botões ficam na mesma linha, alinhados à direita | R14 + medição | CONFORME |

## Evidências

<!-- Prints só da homolog, com a largura no nome: R01-homolog-inicial-1366.png, R01-homolog-inicial-768.png,
R01-homolog-inicial-390.png. "R" para não colidir com os PNN da validação, que ficam na mesma pasta prints/.
Uma tabela por estado, com os três tamanhos, quando ajudar a ler. -->

## Histórico

- 2026-12-27 — responsividade aberta por Matheus Nascimento.
- 2026-12-27 — medição pelo agente, no Playwright, na homolog (`admin44`, unidade REPUBLICA INDUSTRIA DE
  ESQUADRIAS): 5 estados × 3 tamanhos = 15 itens, com a largura conferida antes de cada print (`innerWidth`
  bateu com o pedido nos três, `devicePixelRatio` 1). Nenhum elemento fora da janela, nenhum coberto, nenhuma
  rolagem lateral de página e o rodapé do diálogo sempre na tela.
- 2026-12-27 — nenhuma gravação: a confirmação de exclusão foi aberta nos três tamanhos e encerrada em
  "CANCELAR".
- 2026-12-27 — encerrada CONFORME: 0 problema(s), 0 ajuste(s) visual(is), 15 de 15 itens. A janela voltou para
  1920×1080.
