# Métricas das validações — funcionalidades novas do GCPro

Uma linha por rodada encerrada (e por triagem encaminhada ao qa-gcpro), gravada no encerramento. É a série que a
manutenção lê para saber o que os modelos de teste estão achando, onde a triagem erra e o que nunca é medido.

Colunas:

- **Classificação:** PARIDADE (encaminhada) · MISTA · NOVA.
- **Cenários:** verificados/total, e de onde vieram — `c` card, `l` legado, `m` modelos, `p` padrão, `t` testador.
- **Achados por origem:** de qual tipo de cenário saiu cada FAL/DIV — `card 1 · modelo 2 (cadastro C04, C14) ·
  legado 1`. É o que mostra se os modelos pagam o custo.
- **Triagem:** `confirmada` · `corrigida: <parte, de → para, por quê>` (correlação que mudou durante a validação).
- **Previsões erradas:** esperados que erraram por premissa (não por defeito do produto), com o que revelaram.
- **Não medido:** as dimensões do débito de cobertura que o card tocava e ficaram sem medir.

| Data | Testador | Card rN | Funcionalidade | Classificação | Cenários | FAL (A/M/B) | DIV | CONF pend. | Resultado | Responsividade | Achados por origem | Triagem | Previsões erradas | Não medido |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
