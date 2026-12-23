# Responsividade (homolog) — card 3043 · Comercial > Desenvolvimento de Produtos > Linha

| Campo | Valor |
|---|---|
| Card | 3043 |
| Tela | Comercial > Desenvolvimento de Produtos > Linha |
| Testador | Matheus Nascimento |
| Data | 2026-12-23 |
| Rodada | r1 |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | CONFORME |

## Resumo

**Resultado:** CONFORME — a tela de Linha, com a aba "ESQUADRIAS" nova, continua usável por inteiro no
notebook (1366×768), no tablet (768×1024) e no celular (390×844): nada fica fora de alcance, coberto ou cortado,
e o acabamento se mantém nos três tamanhos.

**Contagem:** 0 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 ajuste(s) visual(is) · 15 de 15 itens verificados

- Nenhum problema.
- Nenhum ajuste visual.
- Nada ficou sem verificar: os 5 estados da tela foram medidos nos 3 tamanhos.
- Celular físico não entrou (medição no modo dispositivo do navegador) — débito de cobertura da rodada.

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
| Tela inicial com filtros e resultado da busca | 1366×768 | filtros e grid na tela, sem rolagem lateral; as duas ações da linha ("Editar", "Excluir") alcançáveis | R01, R02 + medição | CONFORME |
| Tela inicial com filtros e resultado da busca | tablet 768×1024 | o menu lateral recolhe; filtros e grid empilham e cabem | R06 + medição | CONFORME |
| Tela inicial com filtros e resultado da busca | celular 390×844 | filtros e grid empilham; o nome da linha quebra em duas linhas inteiro; "Editar" e "Excluir" alcançáveis | R10 + medição | CONFORME |
| "+ NOVO" → aba "DADOS" | 1366×768 | diálogo de 600 px, rodapé "CANCELAR"/"SALVAR" na tela | R03 + medição | CONFORME |
| "+ NOVO" → aba "DADOS" | tablet 768×1024 | diálogo de 600 px dentro da janela | R07 + medição | CONFORME |
| "+ NOVO" → aba "DADOS" | celular 390×844 | o diálogo encolhe para 360 px; os cinco campos e o rodapé cabem | R11 + medição | CONFORME |
| "+ NOVO" → aba "ESQUADRIAS" | 1366×768 | os cinco campos, os quatro ícones de ajuda e a frase cinza na tela | R04 + medição | CONFORME |
| "+ NOVO" → aba "ESQUADRIAS" | tablet 768×1024 | igual ao 1366, dentro do diálogo de 600 px | R08 + medição | CONFORME |
| "+ NOVO" → aba "ESQUADRIAS" | celular 390×844 | "Largura (mm)" e "Altura (mm)" seguem lado a lado e cabem; "Usa a margem geral"/"Margem própria (%)" na mesma linha, inteiros; a frase cinza quebra em duas linhas sem cortar | R12 + medição | CONFORME |
| "Editar" (QA LINHA 3043) → aba "ESQUADRIAS", preenchida | 1366×768 | "QA PERFIL CONTRAMARCO 3043" inteiro na lista; 15,00 / 8,00 / 25,00 / 22,50 legíveis | R05 + medição | CONFORME |
| "Editar" (QA LINHA 3043) → aba "ESQUADRIAS", preenchida | tablet 768×1024 | o campo de margem fica ao lado de "Margem própria (%)" e cabe | R09 + medição | CONFORME |
| "Editar" (QA LINHA 3043) → aba "ESQUADRIAS", preenchida | celular 390×844 | o campo de margem desce para a linha de baixo; nada cortado nem coberto | R13 + medição | CONFORME |
| Confirmação de exclusão ("Deseja realmente excluir esta Linha?") | 1366×768 | diálogo de 600 px, "CANCELAR"/"EXCLUIR" na tela | R16 + medição | CONFORME |
| Confirmação de exclusão ("Deseja realmente excluir esta Linha?") | tablet 768×1024 | diálogo de 600 px, dentro da janela | R15 + medição | CONFORME |
| Confirmação de exclusão ("Deseja realmente excluir esta Linha?") | celular 390×844 | diálogo de 360 px; a pergunta cabe em uma linha e os dois botões ficam alinhados à direita | R14 + medição | CONFORME |

## Evidências

<!-- Prints só da homolog, com a largura no nome: R01-homolog-inicial-1366.png, R01-homolog-inicial-768.png,
R01-homolog-inicial-390.png. "R" para não colidir com os PNN da validação, que ficam na mesma pasta prints/.
Uma tabela por estado, com os três tamanhos, quando ajudar a ler. -->

### Tela inicial com o resultado da busca

| 1366×768 | tablet 768×1024 | celular 390×844 |
|---|---|---|
| ![R02 homolog — 1366, grid com as duas linhas](prints/R02-homolog-grid-1366.png) | ![R06 homolog — tablet 768](prints/R06-homolog-grid-768.png) | ![R10 homolog — celular 390](prints/R10-homolog-grid-390.png) |

### "+ NOVO" → aba "DADOS"

| 1366×768 | tablet 768×1024 | celular 390×844 |
|---|---|---|
| ![R03 homolog — 1366](prints/R03-homolog-novo-dados-1366.png) | ![R07 homolog — tablet 768](prints/R07-homolog-novo-dados-768.png) | ![R11 homolog — celular 390](prints/R11-homolog-novo-dados-390.png) |

### "+ NOVO" → aba "ESQUADRIAS" (vazia)

| 1366×768 | tablet 768×1024 | celular 390×844 |
|---|---|---|
| ![R04 homolog — 1366](prints/R04-homolog-novo-esquadrias-1366.png) | ![R08 homolog — tablet 768](prints/R08-homolog-novo-esquadrias-768.png) | ![R12 homolog — celular 390](prints/R12-homolog-novo-esquadrias-390.png) |

### "Editar" → aba "ESQUADRIAS" (preenchida)

| 1366×768 | tablet 768×1024 | celular 390×844 |
|---|---|---|
| ![R05 homolog — 1366](prints/R05-homolog-editar-esquadrias-1366.png) | ![R09 homolog — tablet 768](prints/R09-homolog-editar-esquadrias-768.png) | ![R13 homolog — celular 390](prints/R13-homolog-editar-esquadrias-390.png) |

### Confirmação de exclusão

| 1366×768 | tablet 768×1024 | celular 390×844 |
|---|---|---|
| ![R16 homolog — 1366](prints/R16-homolog-confirmacao-excluir-1366.png) | ![R15 homolog — tablet 768](prints/R15-homolog-confirmacao-excluir-768.png) | ![R14 homolog — celular 390](prints/R14-homolog-confirmacao-excluir-390.png) |

Também em `prints/`: `R01-homolog-tela-inicial-1366.png` (tela inicial antes da busca).

## Histórico

- 2026-12-23 — responsividade aberta por Matheus Nascimento.
- 2026-12-23 — medição feita pelo agente no Playwright, nos três tamanhos, com a largura conferida a cada troca
  (`innerWidth` bateu exato: 1366, 768 e 390; `devicePixelRatio` = 1 em todos). Cada estado foi aberto pelos
  cliques do usuário; a confirmação de exclusão foi aberta e cancelada, sem excluir nada.
- 2026-12-23 — o `medir.js` não apontou nada em nenhum dos 15 itens: sem rolagem lateral da página, sem elemento
  fora da janela, sem cobertura, sem texto cortado, sem campo estreito e sem rodapé inalcançável. Os prints
  confirmaram o acabamento. Encerrada CONFORME.
