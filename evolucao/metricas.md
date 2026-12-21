# Métricas das validações — funcionalidades novas do GCPro

Uma linha por rodada encerrada (e por triagem encaminhada ao qa-gcpro), gravada no encerramento. É a série que a
manutenção lê para saber o que os modelos de teste estão achando, onde a triagem erra e o que nunca é medido.

Colunas:

- **Classificação:** PARIDADE (encaminhada) · MISTA · NOVA.
- **Cenários:** verificados/total, e de onde vieram — `c` card, `m` modelos, `p` padrão, `t` testador.
- **Achados por origem:** de qual tipo de cenário saiu cada FAL — `card 1 · modelo 2 (cadastro C04, C14) · padrão 1`.
  É o que mostra se os modelos pagam o custo.
- **Triagem:** `confirmada` · `corrigida: <parte, de → para, por quê>` (correlação que mudou durante a validação);
  na MISTA, também as partes que foram para a paridade (troca de tela).
- **Previsões erradas:** esperados que erraram por premissa (não por defeito do produto), com o que revelaram.
- **Não medido:** as dimensões do débito de cobertura que o card tocava e ficaram sem medir.

| Data | Testador | Card rN | Funcionalidade | Classificação | Cenários | FAL (A/M/B) | PAD | CONF pend. | Resultado | Responsividade | Achados por origem | Triagem | Previsões erradas | Não medido |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-21 | Matheus Nascimento | 3041 r1 | Segmento Esquadrias e regra de exibição da aba | NOVA | 22/25 (c 20 · m 5 · p 1) | 0/1/0 | 0 | 0 | NÃO CONFORME | dispensada — o card não criou nem mudou tela | card 1 (CEN-23, crit. 1) | confirmada | 3 — a massa indicada pelo dev fora do alcance do login do QA; campo oculto lido antes do carregamento assíncrono; menu vazio da unidade confundido com efeito do segmento | nenhuma — persistência reaberta foi medida; as demais o card não toca |
