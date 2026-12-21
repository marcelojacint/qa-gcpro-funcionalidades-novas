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
| 2026-12-21 | Matheus Nascimento | 3041 r1 | Segmento Esquadrias e regra de exibição da aba | NOVA | 22/22 (c 18 · m 3 · p 1; 3 tirados do escopo pelo testador) | 0/0/0 | 0 | 0 | CONFORME | dispensada — o card não criou nem mudou tela | nenhum — o único desvio (CEN-23, crit. 1: id de produção não registrado) virou OBS depois que o testador restringiu o escopo a homologação, e o dev registrou o id no card na mesma tarde | confirmada | 3 — a massa indicada pelo dev fora do alcance do login do QA; campo oculto lido antes do carregamento assíncrono; menu vazio da unidade confundido com efeito do segmento | nenhuma — persistência reaberta foi medida; as demais o card não toca. Fora do escopo por decisão do testador: CEN-06, CEN-13 e CEN-22 |
| 2026-12-21 | Matheus Nascimento | 3042 r1 | aba Esquadrias na Matéria-Prima | NOVA | 39/39 (c 22 · m 12 · p 5; 2 tirados do escopo pelo testador) | 0/0/0 | 0 | 0 | CONFORME | CONFORME — 15/15 itens | nenhum — o único desvio (CEN-31, crase na mensagem da Linha) virou OBS-01, e o CONF-02 (três campos além dos oito de RF-02) foi aceito pelo testador. Dois cenários de modelo valeram muito sem gerar FAL: cadastro C02/C03 (CEN-41, obrigatórios com envio bloqueado) e a persistência reaberta (CEN-05, CEN-19) | confirmada | 2 — supus máscara decimal em peso e tamanho da barra (são campos livres, e a conversão que parecia errada estava certa); afirmei no CONF-01 que o auxiliar "Equivale a R$ … por kg" continuava com "Barra" marcado sem ter medido esse ponto — remedido, ele some, o CONF-01 foi retirado e o CEN-12 ficou CONFORME | celular físico (só emulado). Fora do escopo por decisão do testador: CEN-33 (POST forjado) e CEN-34 (banco) |
