---
name: qa-manutencao
description: >-
  Manutenção das skills de QA de funcionalidades novas do GCPro (qa-triagem-legado, qa-funcionalidade-nova,
  qa-responsividade), dos scripts e dos modelos de teste: audita os candidatos de evolução (promove os confirmados
  com proveniência, funde duplicados, descarta os contraditos), revisa os modelos de teste pelas métricas das
  validações, quita ou replaneja o débito de cobertura, consolida o texto das skills e traz do qa-gcpro o que mudou
  nas cópias. Etapa separada da validação, sempre pedida e aprovada item a item. Use quando alguém neste
  repositório pedir "manutenção das skills", "auditoria dos candidatos", "promover candidato", "o que está devido",
  "revisar os modelos de teste", "sincronizar com o qa-gcpro" ou "atualizar a responsividade/navegador do qa-gcpro",
  ou quando o encerramento de uma validação disser que a manutenção está devida e o testador quiser fazê-la.
---

# Manutenção — skills e modelos de teste das funcionalidades novas

O repositório aprende em duas velocidades (ciclo completo em `evolucao/README.md`): cada validação **observa e
registra** (métricas, débito de cobertura, candidatos com o OK do testador); só esta etapa **muda** skill, script ou
modelo. A separação existe para uma ocorrência isolada não virar regra de todo o time.

## Regras

- **Só com pedido explícito**, fora de uma validação em andamento — nunca no meio de uma.
- **Uma manutenção por vez.** Antes de editar, `git pull`; ponha em "Avisos para um testador" de
  `conhecimento/_geral.md` a linha "Manutenção das skills em andamento por <quem> desde <data> — não edite skills nem
  modelos até o aviso sair" (commit e push só desse aviso); no fim, tire o aviso. Em conflito, mantenha os dois lados.
- **Proposta em lote, aplicação com OK.** Levante tudo, mostre numa mensagem e aplique só o que o testador aprovar.
- **Vale para todo o time:** toda mudança aprovada é avisada no fim (o que mudou e onde), e regra que contradiz uma
  decisão do time vai antes ao testador como conflito.

## 1. Levantar

1. `git fetch` e `git pull --ff-only` aqui; `git -C <qa-gcpro> fetch` e, com OK, `pull --ff-only` lá.
2. `python .claude/skills/qa-manutencao/scripts/manutencao_devida.py` — os gatilhos acesos.
3. Leia `evolucao/candidatos.md`, as linhas de `evolucao/metricas.md` desde a "Última auditoria", o débito de
   cobertura e as regras promovidas de `evolucao/aprendizados.md`, e os planos abertos em `evolucao/planos/`.
4. `python .claude/skills/qa-manutencao/scripts/conferir_sincronia.py` (com `--diff` para ver o que mudou) — as
   cópias do qa-gcpro com mudança na origem desde a base.

## 2. Analisar

- **Candidatos:** para cada ativo, o estado pelos critérios de `evolucao/candidatos.md` (3 rodadas independentes com
  2 testadores; Playwright 2; integridade 1 com aprovação). Proponha: `PROMOVER` (com o arquivo, a seção e o texto
  pronto), `FUNDIR` (qual absorve qual), `MANTER` (ainda testável), `DESCARTAR` (contradito, obsoleto, sem
  recorrência útil — com o porquê), `TERRENO` (fato do ambiente → `aprendizados.md`).
- **Modelos de teste**, pela coluna "Achados por origem" das métricas:
  - cenário de modelo que achou falha ou divergência: manter, e reforçar se o achado se repetiu;
  - cenário que o testador pediu e nenhum modelo tinha, ou cuja falta fez o card voltar: propor no modelo do tipo;
  - cenário que nunca se aplica (tirado em toda montagem) não sai só por não achar nada — sai se nunca couber no tipo;
  - triagem corrigida durante a validação (coluna "Triagem"): o par que a triagem errou vira candidato da
    `qa-triagem-legado` (sinal de correlação, armadilha nova).
- **Previsões erradas** recorrentes (o mesmo tipo de premissa errada em cards diferentes): candidato de regra de
  montagem ou de modelo.
- **Débito de cobertura** com 3 ou mais rodadas: proponha como quitar (massa a preparar, card que vai tocar a
  dimensão, pedido ao testador) ou, se a dimensão não faz sentido, tirá-la da tabela com o motivo.
- **Sincronia com o qa-gcpro:** para cada cópia com mudança, leia o diff e proponha `TRAZER` (o que se aplica às
  funcionalidades novas, adaptado) ou `NÃO TRAZER` (o que é só da paridade), com o commit de lá.
- **Consolidação** (na auditoria): regras irmãs no corpo de uma skill viram uma; detalhe operacional vai para
  `references/`; o corpo fica com o que precisa estar ativo o tempo todo; o porquê vai para
  `evolucao/origem-das-regras.md`.

## 3. Propor, numa mensagem só

```
Manutenção <data> — <quantos itens>
Gatilhos: <a saída do manutencao_devida.py>

| # | Item | Proposta | Onde muda | Evidência |
|---|---|---|---|---|
| 1 | CAND-004 — <formulação> | PROMOVER | qa-funcionalidade-nova/SKILL.md §3 | 3 rodadas: 3101 r1 (fulano), 3120 r2 (ciclano), 3150 r1 (fulano) |
| 2 | modelo cadastro — C14 (editar com a regra da inclusão) | REFORÇAR | modelos-de-teste/cadastro.md | achou FAL em 3101 r1 e 3150 r1 |
| 3 | navegador.md — tropeço novo no qa-gcpro (abc1234) | TRAZER | qa-funcionalidade-nova/references/navegador.md | commit abc1234 |

Aprova tudo, só alguns (diga os números) ou nenhum?
```

O texto proposto de cada mudança vai junto, pronto para aplicar — ninguém aprova regra sem ler a regra.

## 4. Aplicar o que foi aprovado

- **Promoção:** o texto entra no arquivo alvo com a marca `*(CAND-NNN, promovida em AAAA-MM-DD: <cards e
  testadores>)*`; o porquê completo, em `evolucao/origem-das-regras.md`; o candidato fica `PROMOVIDO em <data>
  (<onde>)`. Regra que depende de um mecanismo do GCPro leva `depende-de:` (vocabulário de `aprendizados.md`).
- **Modelo de teste:** o cenário entra com a fonte `(CAND-NNN, card rN, AAAA-MM-DD, testador)`.
- **Sincronia:** trouxe → atualize a Base da linha em `evolucao/sincronia-qa-gcpro.md` para o HEAD do qa-gcpro;
  não trouxe → registre em "Decisões" (data, quem, commit de lá, por quê).
- **Débito:** quitado só quando a dimensão for medida numa validação; aqui, só o plano para quitar (em
  `evolucao/planos/`, se tiver mais de uma frente).
- **Auditoria concluída:** troque a linha "Última auditoria:" de `evolucao/candidatos.md` por
  `Última auditoria: AAAA-MM-DD (<quem>: <o que foi promovido, fundido, descartado>)` — é ela que zera a contagem.
- Depois de mexer em script, rode-o no exemplo de teste (uma cópia no scratchpad) antes de commitar.

## 5. Publicar

Commits por assunto — um por promoção ou por arquivo de modelo, outro para a sincronia, outro para a auditoria
(`qa(manutencao): CAND-004 promovida — <regra>`, `qa(manutencao): sincronia com o qa-gcpro até <hash>`,
`qa(manutencao): auditoria <data>`). Mostre os commits e peça o OK para o push. Com o push feito, tire o aviso de
"Avisos para um testador" e diga ao testador, numa lista curta, o que mudou para o time.
