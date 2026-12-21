# Responsividade (homolog) — card 3042 · Estoque > Cadastros > Matéria-Prima

| Campo | Valor |
|---|---|
| Card | 3042 |
| Tela | Estoque > Cadastros > Matéria-Prima |
| Testador | Matheus Nascimento |
| Data | 2026-12-21 |
| Rodada | r1 |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | CONFORME |

## Resumo

**Resultado:** CONFORME — a janela da Matéria-Prima com a aba "Esquadrias" continua usável por inteiro no notebook, no tablet e no celular: nada fica fora de alcance, coberto ou cortado, e os botões do rodapé são alcançados pela rolagem do próprio modal.

**Contagem:** 0 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 ajuste(s) visual(is) · 15 de 15 itens verificados

- Nenhum problema e nenhum ajuste visual.
- Não verificados: nenhum.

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
| "Editar" → aba "DADOS" (QA MP ESQUADRIAS 3042) | 1366×768 | nada fora da janela, coberto nem cortado; nenhuma lista com opção maior que o campo; a página não rola para o lado; o modal cabe na largura e o rodapé fica visível | R01-homolog-editar-dados-1366.png + medição | CONFORME |
| "Editar" → aba "DADOS" (QA MP ESQUADRIAS 3042) | tablet 768×1024 | o modal (600×971) passa da altura da janela; a rolagem do próprio modal traz "FECHAR" e "SALVAR" para dentro (base em 963 de 1024) e os dois ficam clicáveis | R01-homolog-editar-dados-768.png e R01-homolog-editar-dados-768-rodape.png + medição | CONFORME |
| "Editar" → aba "DADOS" (QA MP ESQUADRIAS 3042) | celular 390×844 | o modal (345×971) passa da altura da janela; rolando o próprio modal, "FECHAR" e "SALVAR" ficam dentro e clicáveis | R01-homolog-editar-dados-390.png + medição | CONFORME |
| "Editar" → aba "ESQUADRIAS", "Usa no módulo" = "Perfil" (preenchida) | 1366×768 | nada fora da janela, coberto nem cortado; nenhuma lista com opção maior que o campo; a página não rola para o lado; o modal cabe na largura e o rodapé fica visível | R02-homolog-editar-esquadrias-perfil-1366.png + medição | CONFORME |
| "Editar" → aba "ESQUADRIAS", "Usa no módulo" = "Perfil" (preenchida) | tablet 768×1024 | nada fora da janela, coberto nem cortado; nenhuma lista com opção maior que o campo; a página não rola para o lado; o modal cabe na largura e o rodapé fica visível | R02-homolog-editar-esquadrias-perfil-768.png + medição | CONFORME |
| "Editar" → aba "ESQUADRIAS", "Usa no módulo" = "Perfil" (preenchida) | celular 390×844 | as duas abas cabem lado a lado ("DADOS" 15→101, "ESQUADRIAS" 101→223); os oito ícones de ajuda ficam na mesma linha do rótulo e dentro da janela; o modal (345×820) passa da altura, e rolando ele "FECHAR" e "SALVAR" ficam dentro (788→818 de 844) e clicáveis | R02-homolog-editar-esquadrias-perfil-390.png e R02-homolog-editar-esquadrias-perfil-390-rodape.png + medição | CONFORME |
| "Editar" → aba "ESQUADRIAS", "Usa no módulo" = "Vidro" | 1366×768 | nada fora da janela, coberto nem cortado; nenhuma lista com opção maior que o campo; a página não rola para o lado; o modal cabe na largura e o rodapé fica visível | R03-homolog-editar-esquadrias-vidro-1366.png + medição | CONFORME |
| "Editar" → aba "ESQUADRIAS", "Usa no módulo" = "Vidro" | tablet 768×1024 | nada fora da janela, coberto nem cortado; nenhuma lista com opção maior que o campo; a página não rola para o lado; o modal cabe na largura e o rodapé fica visível | R03-homolog-editar-esquadrias-vidro-768.png + medição | CONFORME |
| "Editar" → aba "ESQUADRIAS", "Usa no módulo" = "Vidro" | celular 390×844 | nada fora da janela, coberto nem cortado; nenhuma lista com opção maior que o campo; a página não rola para o lado; o modal cabe na largura e o rodapé fica visível | R03-homolog-editar-esquadrias-vidro-390.png + medição | CONFORME |
| "+ NOVO" → aba "ESQUADRIAS", "Usa no módulo" = "Perfil" | 1366×768 | nada fora da janela, coberto nem cortado; nenhuma lista com opção maior que o campo; a página não rola para o lado; o modal cabe na largura e o rodapé fica visível | R04-homolog-novo-esquadrias-perfil-1366.png + medição | CONFORME |
| "+ NOVO" → aba "ESQUADRIAS", "Usa no módulo" = "Perfil" | tablet 768×1024 | nada fora da janela, coberto nem cortado; nenhuma lista com opção maior que o campo; a página não rola para o lado; o modal cabe na largura e o rodapé fica visível | R04-homolog-novo-esquadrias-perfil-768.png + medição | CONFORME |
| "+ NOVO" → aba "ESQUADRIAS", "Usa no módulo" = "Perfil" | celular 390×844 | nada fora da janela, coberto nem cortado; nenhuma lista com opção maior que o campo; a página não rola para o lado; o modal cabe na largura e o rodapé fica visível | R04-homolog-novo-esquadrias-perfil-390.png + medição | CONFORME |
| "Visualizar" → aba "ESQUADRIAS" (preenchida, só leitura) | 1366×768 | nada fora da janela, coberto nem cortado; nenhuma lista com opção maior que o campo; a página não rola para o lado; o modal cabe na largura e o rodapé fica visível | R05-homolog-visualizar-esquadrias-1366.png + medição | CONFORME |
| "Visualizar" → aba "ESQUADRIAS" (preenchida, só leitura) | tablet 768×1024 | nada fora da janela, coberto nem cortado; nenhuma lista com opção maior que o campo; a página não rola para o lado; o modal cabe na largura e o rodapé fica visível | R05-homolog-visualizar-esquadrias-768.png + medição | CONFORME |
| "Visualizar" → aba "ESQUADRIAS" (preenchida, só leitura) | celular 390×844 | modal (345×820) mais alto que a janela; rolando o próprio modal o "FECHAR" fica alcançável. Campos travados e legíveis | R05-homolog-visualizar-esquadrias-390.png + medição | CONFORME |

## Evidências

### R01 — "Editar" → aba "DADOS" (QA MP ESQUADRIAS 3042)

| 1366×768 | tablet 768×1024 | celular 390×844 |
|---|---|---|
| ![R01 homolog — 1366](prints/R01-homolog-editar-dados-1366.png) | ![R01 homolog — tablet 768](prints/R01-homolog-editar-dados-768.png) | ![R01 homolog — celular 390](prints/R01-homolog-editar-dados-390.png) |

### R02 — "Editar" → aba "ESQUADRIAS", "Usa no módulo" = "Perfil" (preenchida)

| 1366×768 | tablet 768×1024 | celular 390×844 |
|---|---|---|
| ![R02 homolog — 1366](prints/R02-homolog-editar-esquadrias-perfil-1366.png) | ![R02 homolog — tablet 768](prints/R02-homolog-editar-esquadrias-perfil-768.png) | ![R02 homolog — celular 390](prints/R02-homolog-editar-esquadrias-perfil-390.png) |

### R03 — "Editar" → aba "ESQUADRIAS", "Usa no módulo" = "Vidro"

| 1366×768 | tablet 768×1024 | celular 390×844 |
|---|---|---|
| ![R03 homolog — 1366](prints/R03-homolog-editar-esquadrias-vidro-1366.png) | ![R03 homolog — tablet 768](prints/R03-homolog-editar-esquadrias-vidro-768.png) | ![R03 homolog — celular 390](prints/R03-homolog-editar-esquadrias-vidro-390.png) |

### R04 — "+ NOVO" → aba "ESQUADRIAS", "Usa no módulo" = "Perfil"

| 1366×768 | tablet 768×1024 | celular 390×844 |
|---|---|---|
| ![R04 homolog — 1366](prints/R04-homolog-novo-esquadrias-perfil-1366.png) | ![R04 homolog — tablet 768](prints/R04-homolog-novo-esquadrias-perfil-768.png) | ![R04 homolog — celular 390](prints/R04-homolog-novo-esquadrias-perfil-390.png) |

### R05 — "Visualizar" → aba "ESQUADRIAS" (preenchida, só leitura)

| 1366×768 | tablet 768×1024 | celular 390×844 |
|---|---|---|
| ![R05 homolog — 1366](prints/R05-homolog-visualizar-esquadrias-1366.png) | ![R05 homolog — tablet 768](prints/R05-homolog-visualizar-esquadrias-768.png) | ![R05 homolog — celular 390](prints/R05-homolog-visualizar-esquadrias-390.png) |

### Rodapé do modal alcançado pela rolagem

| tablet 768×1024 (aba "DADOS") | celular 390×844 (aba "ESQUADRIAS") |
|---|---|
| ![R01 homolog — tablet 768, rodapé depois de rolar o modal](prints/R01-homolog-editar-dados-768-rodape.png) | ![R02 homolog — celular 390, rodapé depois de rolar o modal](prints/R02-homolog-editar-esquadrias-perfil-390-rodape.png) |

<!-- Prints só da homolog, com a largura no nome: R01-homolog-inicial-1366.png, R01-homolog-inicial-768.png,
R01-homolog-inicial-390.png. "R" para não colidir com os PNN da validação, que ficam na mesma pasta prints/.
Uma tabela por estado, com os três tamanhos, quando ajudar a ler. -->

## Histórico

- 2026-12-21 — responsividade aberta por Matheus Nascimento.
- 2026-12-21 — medição pelo agente, Playwright, homolog, `admin44`, unidade REPUBLICA INDUSTRIA DE ESQUADRIAS: 5 estados × 3 tamanhos = 15 itens, cada um com o `medir.js` e o print. Nenhum item ficou para o testador.
- 2026-12-21 — o `medir.js` apontou "FECHAR (abaixo da janela)" e "SALVAR (abaixo da janela)" em três itens (aba "DADOS" no tablet e no celular, aba "ESQUADRIAS" no celular). Conferido pelo olhar: o modal rola na vertical e, rolado até o fim, os dois botões ficam dentro da janela e clicáveis — não é problema, conforme o critério da skill ("o conteúdo cabe no diálogo ou rola dentro dele").
- 2026-12-21 — responsividade encerrada: CONFORME.

