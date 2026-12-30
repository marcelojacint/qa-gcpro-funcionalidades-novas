# Reteste — o card voltou do dev

O `iniciar_validacao.py` monta a rodada nova a partir da anterior (rodando sem `--relatorio`: a rodada nova já vem
com a triagem copiada e, se ela estava confirmada como MISTA ou NOVA, com o relatório pronto para reconferir).

## O que vem pronto

- **A triagem**, copiada. Ela vale enquanto o card não mudar: leia os comentários novos do card (só leitura) e o
  relato do dev; critério novo ou escopo mexido → atualize a triagem com o testador antes de seguir (parte nova,
  correlação nova) e acrescente os cenários.
- **Os cenários**, com o mesmo `CEN-NN`, Homolog e Evidência vazios, Status `NÃO VERIFICADO` e o status anterior na
  coluna **Antes**. Reconfira todos — correção costuma quebrar o vizinho. Cenário que estava `CONFORME` e agora não
  está é **regressão**: item novo com "(regressão)" no título, mesmo que pareça um antigo.
- **A tabela "Rodada anterior"**, uma linha por FAL antiga e por CONF que ficou pendente. Situação:
  `CORRIGIDA` · `PERSISTE (FAL-NN)` · `PARCIAL (FAL-NN)` · `ACEITA (CONF-NN)` · `PADRONIZAÇÃO (PAD-NN)` ·
  `NÃO VERIFICADA`; CONF pendente: `REAPRESENTADA (CONF-NN)`. Comentário curto depois de " — ".
- **As CONF aceitas** (inclusive melhoria), com o mesmo número e a mesma decisão: se a diferença continua a mesma, o
  cenário volta a `ACEITO (CONF-NN)` sem perguntar; se mudou, é questão nova. Exceção: decisão do time registrada
  depois da rodada anterior prevalece sobre a do card — avise o testador da troca. A CONF que ficou **pendente**
  também vem copiada, com o mesmo número e a linha "Reapresentada da": pergunte de novo (na tabela,
  `REAPRESENTADA (CONF-NN)`).
- **Os PAD**, com o mesmo número: desvio que continua fica `PADRONIZAÇÃO (PAD-NN)`; corrigido, o cenário volta a
  `CONFORME` e o bloco sai (anote no Histórico).

## Regras

- **O que persiste mantém o número.** `r1 FAL-03` que continua é `PERSISTE (FAL-03)`: copie o bloco, atualize o
  "Homolog (observado)" e reavalie a severidade. Item novo continua a numeração (`proxima_fal`, `proxima_conf` no JSON).
- **Item antigo que o testador aceita no reteste** (o dev diz que foi intencional e o testador concorda): CONF nova
  com a diferença, o motivo e a decisão; a linha fica `ACEITA (CONF-NN)`.
- **Prints:** os da homolog se refazem nesta rodada; print de outro card nunca serve.
- **Cite a rodada antiga com o prefixo:** "r1 FAL-02". Outro card: o número dele antes ("245 r3 CONF-06").
- **Foco pedido pelo testador** ("só o que o dev fez", "só o que eu pedi no último comentário"): confira os pontos
  do último comentário de QA, ponto a ponto e contra o pedido (não contra o relato do dev), e o que o dev diz ter
  mexido, com o vizinho de cada mudança. Os outros cenários ficam com o status da rodada anterior na coluna Antes e
  `NÃO VERIFICADO` no Status, com o motivo "reteste pontual — fora do foco pedido" — o resultado sai INCONCLUSIVO se
  sobrar algum, e o testador decide se encerra assim.

## O retorno ao dev no reteste

O `relatorio-dev.md` começa, logo depois do "@", por **"O que foi corrigido (checklist de <dd/mm>, N pontos)"**:
cada ajuste do `checklist-dev.json` da rodada anterior, na mesma ordem e com o mesmo texto, ☑ no corrigido ou aceito
e ☐ no que continua, com " — " e o que se viu (no ☐, o item novo que trata dele); a contagem ("5 dos 6 pontos estão
resolvidos"); e então **"O que precisa ser ajustado (K pontos)"**, com os itens. Nunca só os itens novos: o dev
precisa ver o que deu certo e o que falta. Card sem nada a ajustar: "Card aprovado, não há nada a ajustar.", com os
☑. O `gerar_relatorio_dev.py` monta as duas formas a partir do `checklist-dev.json` da rodada anterior: ☑ só no que a
tabela "Rodada anterior" dá como CORRIGIDA ou ACEITA, ☐ com o item novo no que persiste, e ☐ "(conferir)" no que o
relatório não confirma (observações, por exemplo) — esses a revisão decide, olhando o que se mediu, e nunca viram ☑
por omissão. *(CAND-021, promovida em 2026-12-30: 3045 r3, 2674 r2 — Matheus Nascimento)*
