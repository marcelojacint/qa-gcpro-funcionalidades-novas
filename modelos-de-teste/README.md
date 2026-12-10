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
   - `Card / Padrão` — o modelo só diz o que conferir; o esperado vem do critério do card ou de uma decisão do time.
     Sem nenhum dos dois, o cenário fica `Sem fonte` e o que parecer errado é CONF, não falha. A legado nunca é fonte
     aqui: comparação de tela é da `qa-paridade-legado`, no qa-gcpro.
4. Tire o que não se aplica; não invente regra de negócio para preencher o esperado.

## Manter os modelos

Os modelos crescem com o uso, pelo ciclo de `evolucao/` — nunca no meio de uma validação:

- cada rodada grava em `evolucao/metricas.md` de qual cenário saiu cada achado ("Achados por origem": `modelo 2
  (cadastro C04, C14)`), o que mostra quais cenários pagam o custo;
- cenário que faltou (o testador o trouxe, ou o card voltou por ele) vira `atrito:` no Histórico e, se passar no
  filtro do encerramento, candidato (`evolucao/candidatos.md`, categoria MODELO);
- a `qa-manutencao` promove o candidato confirmado para o modelo, com a fonte `(CAND-NNN, card rN, AAAA-MM-DD,
  testador)`, e revisa os modelos pelas métricas. Cenário que nunca acha nada não sai por isso: modelo bom tem muito
  cenário que passa; sai o que nunca cabe no tipo.

Os padrões das telas novas citados aqui têm uma fonte só: as "Decisões do time" de `padroes-legado/_geral.md` do
qa-gcpro e as de `conhecimento/_geral.md` deste repositório. Se o texto daqui divergir de lá, vale o de lá — e avise
o testador para corrigir o modelo.
