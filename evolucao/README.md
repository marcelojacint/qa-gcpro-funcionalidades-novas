# Evolução — como este repositório aprende e se mantém

Adaptado do ciclo do `qa-conhecimento` (skill `qa-guiado-relatorio`, `references/evolucao.md`) para um repositório
de time. As skills e os modelos de teste não mudam sozinhos durante uma validação: a validação **observa**, o
encerramento **registra**, e a mudança só acontece na **manutenção**, uma etapa separada, pedida e aprovada.

## O ciclo

| Quando | O que | Onde | Quem decide |
|---|---|---|---|
| Início de toda validação | ler as regras promovidas, o terreno do GCPro e o débito de cobertura | [aprendizados.md](aprendizados.md) | — |
| Durante a validação | anotar, sem interromper, o atrito causado pela skill (não pelo produto) e a previsão que errou | Histórico do `relatorio.md` (`atrito:`, `previsão errada:`) | — |
| Encerramento | uma linha de métricas; o débito de cobertura atualizado; os atritos comparados com os candidatos e, se passarem no filtro, "gravar como candidatos?"; a higienização curta; "a manutenção está devida?" | [metricas.md](metricas.md), [aprendizados.md](aprendizados.md), [candidatos.md](candidatos.md) | testador (OK para gravar) |
| Manutenção (skill `qa-manutencao`) | auditoria dos candidatos, promoção com proveniência, revisão dos modelos pelas métricas, consolidação das skills, sincronia com o qa-gcpro | as skills, `modelos-de-teste/`, [origem-das-regras.md](origem-das-regras.md), [sincronia-qa-gcpro.md](sincronia-qa-gcpro.md) | quem pediu a manutenção, com OK item a item |

## Regras do ciclo

- **Nunca alterar skill, modelo ou script durante uma validação.** A validação termina com recomendações, não com
  autorreescrita. Exceção: risco de dado na base, com o OK do testador e aviso ao time.
- **Candidato não governa validação.** Só o que foi promovido (o texto das skills, dos modelos e das regras de
  `aprendizados.md`) vale; candidato é hipótese.
- **Filtro antes de oferecer.** No encerramento só vira sugestão o que é muito válido: risco à evidência ou ao
  resultado, atrito que custou parte da rodada, regra que aprovaria algo errado, cenário que faltou e fez o card
  voltar, triagem que errou o par. O resto fica só no Histórico. No máximo três por rodada.
- **Promoção (na manutenção):** 3 rodadas independentes (cards diferentes) — com mais de um testador usando o
  repositório, de pelo menos 2 testadores; enquanto só um usar, o OK explícito dele na manutenção, item a item, faz
  as vezes do segundo (decisão de Matheus Nascimento, 2026-12-30); regra de
  Playwright, 2 rodadas com a ferramenta; integridade da evidência ou risco à base, 1 ocorrência grave, com aprovação
  explícita e o motivo registrado. Fato do ambiente do GCPro vai para o terreno, não vira regra geral.
- **Proveniência:** regra promovida termina com `*(CAND-NNN, promovida em AAAA-MM-DD: <cards e testadores>)*`; o
  porquê completo vai para [origem-das-regras.md](origem-das-regras.md), para o corpo da skill ficar curto.
- **Uma manutenção por vez.** Quem faz avisa o time em "Avisos para um testador" (`conhecimento/_geral.md`), faz
  `git pull` antes e `git push` logo depois, e tira o aviso no fim. Em conflito, mantenha os dois lados.
- **Auditoria a cada 5 rodadas** registradas desde a `Última auditoria` (topo de [candidatos.md](candidatos.md)).

## Arquivos

| Arquivo | Conteúdo | Quem escreve |
|---|---|---|
| [aprendizados.md](aprendizados.md) | regras promovidas, terreno do GCPro, gatilhos de revalidação, débito de cobertura | manutenção (regras e terreno); encerramento (só o débito) |
| [candidatos.md](candidatos.md) | `CAND-NNN`: hipóteses de melhoria, com estado e ocorrências | encerramento (com OK) e manutenção |
| [metricas.md](metricas.md) | uma linha por rodada encerrada | encerramento |
| [origem-das-regras.md](origem-das-regras.md) | por que cada regra promovida existe, com os precedentes | manutenção |
| [sincronia-qa-gcpro.md](sincronia-qa-gcpro.md) | o que foi copiado do qa-gcpro e de qual commit | manutenção |
| [planos/](planos/) | planos de manutenção com frentes e critério de pronto — nenhuma validação os lê | manutenção |
