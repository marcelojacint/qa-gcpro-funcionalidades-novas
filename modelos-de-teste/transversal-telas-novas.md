# Modelo de teste — transversal das telas novas

Vale para **toda parte com tela**. São os padrões que o time já decidiu para as telas novas do GCPro: onde o card
não diz nada, eles são o esperado. A fonte de cada um está nas "Decisões do time" de `padroes-legado/_geral.md` do
qa-gcpro (citadas pelo nome) e no card de padronização #2078 (`padroes-legado/padronizacao.md` de lá) — se o texto
daqui divergir, vale o de lá.

## Cenários

| # | Cenário | Esperado típico | Fonte |
|---|---|---|---|
| T01 | Abrir a tela pelo menu, sem mexer | abre sem erro, com o título e o caminho no topo | Modelo |
| T02 | Digitar em cada campo **tecla por tecla** (nunca colar o valor de uma vez) e sair com Tab | máscara e trava agem ao digitar | Padrão ("Campo se digita tecla por tecla") |
| T03 | Valor em moeda na tela, na grid e no total | "R$" e o número na mesma linha ("R$ 660,00"), em qualquer largura | Padrão ("Valor em moeda fica numa linha só") |
| T04 | Datas exibidas e digitadas | `dd/mm/aaaa`; data impossível ("31/02/2026") barrada ao "Buscar" ou ao salvar | Padrão ("Data impossível avisada só no Buscar") |
| T05 | Grid com resultado | contador "Total: N registro(s)" | Padrão ("Filtros sempre visíveis e Total") |
| T06 | Paginação | "< 1 2 3 … N >", com a primeira e a última página alcançáveis | Padrão ("Paginação < 1 2 3 … N >") |
| T07 | Filtros depois de buscar | continuam visíveis e preenchidos acima do resultado | Padrão ("Filtros sempre visíveis e Total") |
| T08 | Unidade de negócio em filtro ou campo | pelo nome curto ("LOJA", "FÁBRICA") | Padrão ("Unidade de Negócio pelo nome curto") |
| T09 | Obrigatório | indicado na tela e barrado ao salvar, com aviso que diz qual campo | Card / Padrão (#2078, avisos de obrigatório) |
| T10 | Mensagem de sucesso e de erro | aviso da tela nova (toast), com texto que diz o que aconteceu e o que fazer | Modelo |
| T11 | Ação destrutiva (excluir, cancelar, estornar) | confirmação antes ("Deseja realmente…?"), com "CANCELAR" que não grava | Padrão ("Sair sem salvar…": a confirmação destrutiva continua) |
| T12 | Fechar ou "×" num cadastro com dados digitados | sai sem perguntar — não é falha | Padrão ("Sair sem salvar não precisa da confirmação") |
| T13 | Clicar duas vezes seguidas em "SALVAR" (ou dar Enter duas vezes) | grava uma vez só | Modelo |
| T14 | F5 no meio do formulário; voltar do navegador | nada gravado pela metade; a tela reabre coerente | Modelo |
| T15 | Sessão expirada (aba parada muito tempo) e ação que grava | volta ao login sem gravar pela metade, nem erro do sistema | Modelo |
| T16 | Texto e alinhamento em 1920×1080 | nada quebrado no meio da palavra, cortado, por cima de outro elemento — senão, OBS | Padrão ("Defeito visual da tela nova vira observação") |
| T17 | Menu lateral minimizado | abre por cima ao passar o mouse; não é falha | Padrão ("Menu lateral das telas novas") |
| T18 | Janela menor, tablet e celular | `qa-responsividade`, no encerramento | Padrão ("Responsividade: só na homolog") |
| T19 | Formatos e componentes do #2078 (máscara, moeda, número, título de coluna, busca com sugestões) | no padrão do item do #2078 — senão, PAD | Padrão (#2078) |

## Armadilhas

- **Layout e design são livres.** Cor, fonte, espaçamento e posição não são falha; o que conta é existir, estar
  formatado no padrão, ter os detalhes e se comportar como o esperado.
- **Teste pelo olhar do usuário.** Nada aberto pelo console, por chamada direta ou com valor simulado na página.
  O que depende de dado que a base não tem fica `NÃO VERIFICADO`, com o motivo.
- **Texto diferente só conta se mudar o sentido** ("Excluir" → "Inativar" conta; "Cód." → "Código" não).
- **Ordem das opções das listas é livre;** contam as opções que existem.
