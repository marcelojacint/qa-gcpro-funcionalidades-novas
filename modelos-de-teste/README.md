# Modelos de teste — funcionalidades novas do GCPro

Cada modelo lista os cenários que **toda funcionalidade daquele tipo** precisa, mesmo quando o card não os
escreveu: o obrigatório, o inválido, o limite, a permissão, a persistência, a impressão. A triagem
(`qa-triagem-legado`) diz quais modelos valem para cada parte do card; a `qa-funcionalidade-nova` copia os
cenários que se aplicam para o relatório, adaptados ao caso concreto.

| Modelo | Para |
|---|---|
| [transversal-telas-novas.md](transversal-telas-novas.md) | **toda parte com tela** — os padrões das telas novas |
| [cadastro.md](cadastro.md) | incluir, editar, excluir ou inativar um registro |
| [consulta-e-grid.md](consulta-e-grid.md) | filtros, grid, paginação, ações da linha |
| [relatorio-e-impressao.md](relatorio-e-impressao.md) | PDF, impressão, exportação para planilha |
| [processo-com-situacao.md](processo-com-situacao.md) | fluxo com situação: aprovar, liberar, faturar, cancelar |
| [parametro-e-configuracao.md](parametro-e-configuracao.md) | configuração que muda o comportamento de outra tela |
| [importacao-e-exportacao.md](importacao-e-exportacao.md) | arquivo que entra ou sai |
| [fiscal-e-integracao.md](fiscal-e-integracao.md) | NF-e, NFC-e, CF-e, marketplace, e-mail, serviço externo |
| [permissoes-e-acesso.md](permissoes-e-acesso.md) | quem vê e quem faz |
| [calculo-e-totalizacao.md](calculo-e-totalizacao.md) | comissão, custo, preço, imposto, totais |

## Como usar

1. Para cada parte da triagem, abra os modelos indicados e passe pela tabela de cenários.
2. Copie o que se aplica para a seção Cenários do `relatorio.md`, com o elemento real ("'Vendedor'", não "campo
   obrigatório") e o **esperado de um desfecho só**, escrito antes de executar.
3. **Fonte:** a coluna "Fonte" de cada modelo diz de onde costuma vir o esperado:
   - `Modelo` — regra universal: não dá erro do sistema, não perde dado, não grava o que a própria tela diz ser
     inválido, não deixa o registro pela metade. Desvio vira falha sem precisar de critério do card.
   - `Card / Legado / Padrão` — o modelo só diz o que conferir; o esperado vem do critério do card, da legado (parte
     com par) ou de uma decisão do time. Sem nenhum dos três, o cenário fica `Sem fonte` e o que parecer errado é
     CONF, não falha.
4. Tire o que não se aplica; não invente regra de negócio para preencher o esperado.

## Manter os modelos

Os modelos crescem com o uso. Cenário que se mostrou útil num card e não estava em nenhum modelo (o card voltou por
causa dele, ou o testador o pediu) é proposto no encerramento, com o OK do testador, e entra com a fonte
`(card NNNN rN, AAAA-MM-DD, testador)`. Cenário que nunca acha nada não sai por isso: modelo bom tem muito cenário que
passa. Mudança no formato dos modelos passa pelas melhorias candidatas
(`.claude/skills/qa-funcionalidade-nova/melhorias-candidatas.md`).

Os padrões das telas novas citados aqui têm uma fonte só: as "Decisões do time" de `padroes-legado/_geral.md` do
qa-gcpro e as de `conhecimento/_geral.md` deste repositório. Se o texto daqui divergir de lá, vale o de lá — e avise
o testador para corrigir o modelo.
