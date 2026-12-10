---
name: qa-triagem-legado
description: >-
  Triagem de correlação com a legado para funcionalidade nova do GCPro: antes de testar, divide o card em
  partes (tela, ação, regra, cálculo, documento, integração, permissão, parâmetro) e, para cada uma, verifica se
  existe correlação com a legado — no catálogo padroes-legado/ do qa-gcpro, no texto do card, com o testador e,
  com OK, na própria legado. Não compara telas: só diz se há correlação. A parte que é troca de tela da legado é
  comparação de tela e vai para a qa-paridade-legado do qa-gcpro; a correlação que não é troca de tela fica
  registrada como contexto. Classifica o card como PARIDADE (todo ele troca de tela: vai para o qa-gcpro), MISTA
  (parte troca de tela, parte nova) ou NOVA, indica os modelos de teste de cada parte nova, grava a triagem.md na
  pasta da rodada e entrega a parte nova para a qa-funcionalidade-nova. Use SEMPRE que alguém neste repositório
  informar um card de funcionalidade nova, pedir para validar, testar ou montar o QA de um card, colar a descrição
  ou os critérios de aceite de uma task, ou perguntar se uma funcionalidade "tem na legado" — mesmo sem usar a
  palavra "triagem". Validação já aberta, com a triagem confirmada, é continuidade da qa-funcionalidade-nova.
---

# Triagem de correlação com a legado — GCPro

O GCPro tem dois tipos de card: os que **trocam uma tela da legado por uma tela nova** (paridade) e os que trazem
**funcionalidade nova**. Esta skill decide qual é o caso antes de qualquer teste, porque o tipo muda a pergunta e o
lugar do teste:

- **comparação de tela** ("a tela nova faz tudo o que a legado faz?") é da `qa-paridade-legado`, no `qa-gcpro` —
  a skill apropriada já está pronta lá;
- **funcionalidade nova** ("a entrega faz o que o card pediu, no padrão das telas novas?") é daqui, e o oráculo é o
  card. Aqui **não há comparação de tela com a legado**: a legado só serve para dizer se existe correlação.

Pode haver correlação ou não — as duas são normais. Errar a triagem custa caro: tratar como nova uma troca de tela
deixa sem comparação o que a legado tinha; tratar como troca de tela o que é novo manda para a paridade algo que
não tem com o que comparar.

**Quem decide é o testador.** A skill propõe a classificação com a evidência de cada parte; ele confirma ou
corrige. Correlação sem evidência fica `A CONFIRMAR` — nunca por suposição.

## Repositório compartilhado

Valem as regras do `CLAUDE.md`: `git fetch` antes de tudo (main atrás: avise quantos commits e de quem, e
sincronize com `git pull --ff-only`), cada um só na própria pasta de `validacoes/`, commit só dos próprios
arquivos, nunca force-push. Nunca `reset --hard`, `checkout --`, `clean` nem stash por conta própria.

## 1. Sincronizar e localizar o qa-gcpro

1. `git fetch` aqui; `main` atrás → avise e `git pull --ff-only`.
2. Localize o `qa-gcpro` (catálogo da legado e decisões do time sobre as telas novas):
   `python .claude/skills/qa-triagem-legado/scripts/buscar_par_legado.py --onde`
   Ele procura em `QA_GCPRO_DIR`, depois ao lado deste repositório (`../qa-gcpro`). Não achou: diga ao testador
   para clonar ao lado (`git clone git@github.com:MsLVictor/qa-gcpro.git`) — sem ele, a triagem segue só com o
   card, o testador e a legado, e diz isso na conclusão.
3. `git -C <qa-gcpro> fetch`. Atrás do remoto: avise e, com o OK do testador, `git -C <qa-gcpro> pull --ff-only`
   — catálogo velho esconde par que já foi confirmado. **Daqui, o qa-gcpro é só leitura**: nada de editar,
   commitar ou abrir validação lá.
4. Leia `conhecimento/_geral.md`: os "Avisos para um testador" primeiro (havendo aviso para quem está testando,
   mostre antes de tudo) e as "Decisões do time". Depois, `evolucao/aprendizados.md`: regras promovidas (inclusive as
   da triagem: sinais de correlação, armadilhas) e o terreno do GCPro.

## 2. Abrir a rodada

```
python .claude/skills/qa-funcionalidade-nova/scripts/iniciar_validacao.py --card <N> --funcionalidade "<nome curto>" [--tela "<tela onde ela fica>"] [--homolog <url>]
```

O script cria `validacoes/<card>-<funcionalidade>/r<N>-<data>-<testador>/` com a `triagem.md` (o
`relatorio.md` só nasce quando a triagem manda para a `qa-funcionalidade-nova`) e devolve um JSON:

- `acao: "criada"` → triagem nova; em reteste (`rodadas_anteriores`), a triagem da rodada anterior já vem
  copiada: reveja só o que o card mudou (critério novo, comentário do dev que mexe no escopo) e siga.
- `acao: "retomada"` → leia a `triagem.md` e, se existir, o `relatorio.md`; diga em uma linha onde parou. Triagem
  já `CONFIRMADA` com relatório aberto: é a `qa-funcionalidade-nova` que continua.
- `outros_nomes_do_card` com itens → pode ser o mesmo card com outro nome: pergunte antes de seguir.

## 3. Ler o card — só leitura

Azure DevOps, org `SMNTECNOLOGIA`, projeto `GCPro`, pelo MCP `azure-devops` (`wit_work_item`, ação `get`, com
`System.WorkItemType`, `System.Title`, `System.BoardColumn`, `System.Description`, critérios de aceite e
`System.AssignedTo`; numa segunda chamada, `expand=Relations` para pai e filhos; os comentários). A triagem só lê o
Azure; o único texto que vai para lá é o comentário de resultado, no encerramento da `qa-funcionalidade-nova`. Sem o MCP, peça ao testador para colar descrição,
critérios e o comentário de entrega do dev.

Os testes partem do **que foi desenvolvido e postado em homologação** *(Matheus Nascimento, 2026-12-10)*: o
comentário de entrega do dev (o que ele diz ter feito) entra inteiro, ao lado dos critérios.

Na `triagem.md`, seção "O card": critérios de aceite **colados na íntegra e numerados** (critério composto se
divide depois, nos cenários — resumir aqui apaga o detalhe), o relato do dev, o que o card exclui e o responsável
(vai no "@" do retorno). Card Feature/Epic: leia os filhos e proponha o que está na coluna de teste. Comentário de
QA anterior no card (lista de ajustes em [X]/[ ]): registre — ele vira cenário.

**Discriminante candidato.** Algo visível que só existe depois da entrega (o botão novo, a coluna nova, o menu
novo). Ele é o primeiro cenário: sem ele na homolog, a entrega não chegou ao ambiente, e o que falhar é
ambiente, não produto.

## 4. Dividir em partes

Uma linha por parte testável — o que o usuário vê ou faz, não o que o código tem:

| Tipo | Exemplos | Modelo de teste |
|---|---|---|
| cadastro | novo cadastro, nova aba de um cadastro | `modelos-de-teste/cadastro.md` |
| consulta | filtro novo, grid nova, coluna nova | `consulta-e-grid.md` |
| relatório | PDF, impressão, exportação para planilha | `relatorio-e-impressao.md` |
| processo | fluxo com situação (aprovar, faturar, cancelar) | `processo-com-situacao.md` |
| parâmetro | configuração que muda o comportamento de outra tela | `parametro-e-configuracao.md` |
| importação | arquivo que entra ou sai | `importacao-e-exportacao.md` |
| fiscal / integração | NF-e, NFC-e, CF-e, marketplace, e-mail | `fiscal-e-integracao.md` |
| permissão | quem vê, quem faz | `permissoes-e-acesso.md` |
| cálculo | comissão, custo, preço, imposto, total | `calculo-e-totalizacao.md` |

Toda parte com tela recebe também `transversal-telas-novas.md`. Os modelos ficam em `modelos-de-teste/` — leia
o `README.md` de lá antes da primeira triagem da conversa.

## 5. Verificar a correlação, parte por parte

Fontes, nesta ordem — pare na primeira que responde com evidência:

1. **O próprio card.** "Como na legado", "igual ao sistema antigo", "substitui a tela X", nome de menu ou de
   tela da legado.
2. **O catálogo do qa-gcpro** (o que a legado tem, confirmado em validações de paridade). `buscar_par_legado.py --termos "comissão,vendedor,prazo"` procura em
   `padroes-legado/*.md`, nos nomes das validações do qa-gcpro e no catálogo local (`conhecimento/funcionalidades/`),
   e devolve arquivo, linha e trecho. Abra o arquivo citado e leia o trecho inteiro antes de concluir.
3. **O testador.** "Isso existe na legado? Em qual tela?" — ele conhece o negócio; a resposta é evidência
   ("relato do testador").
4. **A legado no navegador**, só com o OK explícito do testador naquele momento e só na rede do trabalho ou na
   VM (`homologlegado.gcpro.com.br`): só para ver **se** ela tem aquilo e onde (menu e tela), sem gravar e sem
   comparar nada, com print `T01-legado-<estado>.png` em `prints/` ("T" de triagem, citado na `triagem.md`). Regras
   de operação em `qa-funcionalidade-nova/references/navegador.md`.

Para cada parte, a **correlação**:

- `TROCA DE TELA` — a parte refaz uma tela ou função que a legado já tem (a mesma tela com outro layout). É
  **comparação de tela**: vai para a `qa-paridade-legado`, no qa-gcpro. Aqui ela fica só registrada, fora dos cenários.
- `COM CORRELAÇÃO` — a legado tem algo relacionado (a mesma regra, o mesmo dado, o mesmo objetivo por outro
  caminho), mas a parte é nova. Fica registrado **como contexto** — onde, na legado — e não se compara: o esperado
  vem do card, dos padrões das telas novas e dos modelos. Se a correlação levantar uma dúvida que o card não
  responde (a legado fazia de um jeito, o card não diz como deve ser), é pergunta ao testador (CONF), nunca
  divergência.
- `SEM CORRELAÇÃO` — a legado não tem nada disso.
- `A CONFIRMAR` — há indício, mas não evidência. Pergunte; sem resposta, a parte segue como nova, com a dúvida
  registrada — e a validação abre o cenário "Conferir se a legado tem <a parte>", que mantém a pergunta viva até o
  encerramento (se a resposta for "é troca de tela", a parte vai para a paridade).

**Pode haver correlação ou não — as duas são normais.** A triagem não procura par a qualquer custo:

- **Sem indício de correlação** (o GCPro nunca fez aquilo: integração nova, tela sem antecessora, regra que o card
  diz ser nova): a triagem é curta — a busca no catálogo (barata, pega o "nome parecido" que ninguém lembrou) e a
  pergunta ao testador bastam; não abra a legado. Saiu nada nos dois: `SEM CORRELAÇÃO`, evidência "catálogo sem
  resultado para '<termos>' + relato do testador".
- **Com indício:** siga as fontes até a evidência; a legado no navegador só quando o catálogo e o testador não
  resolvem — e só para ver se ela tem, não para comparar.
- **A correlação pode mudar depois.** Viu durante o teste que uma parte é troca de tela, ou que a correlação
  registrada não existe? É a `qa-funcionalidade-nova` que corrige a triagem, com o testador.

Armadilhas:

- **Nome parecido não é correlação.** "Comissão" num card novo pode ser outra regra; correlação é o mesmo objetivo
  para o usuário, confirmado pelo que a legado faz, não pelo nome.
- **O catálogo é o que já foi confirmado.** O que está em "Ainda não visto" num `padroes-legado/<tela>.md` não é
  evidência.
- **A correlação é com a legado, não com a homolog de outro card.** Tela nova que ainda está em paridade noutro
  card não conta — cada card é isolado.
- **Card de correção de defeito numa tela que veio da legado** (bug numa tela de paridade já entregue): se o
  comportamento certo é o da legado, é comparação de tela — `TROCA DE TELA`, para o qa-gcpro.

## 6. Classificar e confirmar com o testador

- **PARIDADE** — todas as partes são `TROCA DE TELA`. **Não é deste repositório:** diga ao testador para abrir o
  `qa-gcpro` e pedir a paridade ("card <N>, tela <nome>"), que é a `qa-paridade-legado`. Grave a triagem com
  Status `ENCAMINHADA` — ela fica de registro, sem relatório aqui.
- **MISTA** — parte `TROCA DE TELA`, parte nova. As partes de troca de tela vão para a `qa-paridade-legado` (o
  testador as valida no qa-gcpro); aqui se validam só as partes novas.
- **NOVA** — nenhuma parte é troca de tela. As partes `COM CORRELAÇÃO` ficam registradas como contexto.

Mostre ao testador, numa mensagem só:

```
Triagem do card <N> — <funcionalidade>
Proposta: <PARIDADE | MISTA | NOVA> — <por quê, em uma frase>

| # | Parte | Correlação | Onde na legado (evidência) | Destino |
|---|---|---|---|---|
| 1 | ... | TROCA DE TELA | Tela X — padroes-legado/x.md:42 | qa-gcpro (paridade) |
| 2 | ... | COM CORRELAÇÃO | a mesma regra na tela Y — relato do testador | aqui (contexto, sem comparar) |
| 3 | ... | SEM CORRELAÇÃO | — | aqui |

Discriminante: <o que só existe com a entrega>
Dúvidas: <partes A CONFIRMAR, com a pergunta>
Confirma a classificação?
```

Só depois da resposta: grave a `triagem.md` (classificação, rota, quem confirmou e quando, a decisão no
Histórico). Exceção, para o agente seguir testando sozinho: **NOVA sem parte A CONFIRMAR** não espera — mostre a
triagem e siga para os testes na mesma mensagem ("se algo estiver errado, me diga"); a confirmação fica como "não
contestada" no cabeçalho. Correção do testador ("isso é a tela Y da legado") é evidência: registre com "relato do testador".

## 7. Entregar

- **PARIDADE:** Status `ENCAMINHADA`, Rota `qa-gcpro — qa-paridade-legado`. Com o OK do testador, commit da
  `triagem.md` (`qa(<card>): triagem <funcionalidade> — PARIDADE, encaminhada ao qa-gcpro`).
- **MISTA ou NOVA:** Status `CONFIRMADA`, Rota `qa-funcionalidade-nova` (na MISTA, "+ qa-gcpro — paridade de
  <partes>": diga ao testador quais partes validar lá). Crie o relatório na mesma rodada:
  `python .claude/skills/qa-funcionalidade-nova/scripts/iniciar_validacao.py --card <N> --funcionalidade "<nome>" --relatorio`
  e siga com a skill `qa-funcionalidade-nova` (ferramenta `Skill`), a partir de "Montar os cenários". Não peça
  outra confirmação: o testador já pediu para validar.

## Registro

Modelo em [assets/modelo-triagem.md](assets/modelo-triagem.md) (o script já o copia). Português com acentos;
textos do card e da tela entre aspas, literais.

**Aprender com a triagem** (ciclo em `evolucao/README.md`): atrito com a triagem (pergunta mal entendida, correlação que
se mostrou errada depois, fonte que não respondeu) vira linha `atrito:` no Histórico da `triagem.md`, e o encerramento
da `qa-funcionalidade-nova` o leva aos candidatos. A triagem não muda a si mesma: isso é da `qa-manutencao`.
Triagem encaminhada ao qa-gcpro (PARIDADE) também deixa a sua linha em `evolucao/metricas.md` (Classificação
PARIDADE, Resultado ENCAMINHADA), junto do commit da `triagem.md`.
