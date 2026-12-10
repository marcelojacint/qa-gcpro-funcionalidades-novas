---
name: qa-triagem-legado
description: >-
  Triagem de correlação com a legado para funcionalidade nova do GCPro: antes de testar, divide o card em
  partes (tela, ação, regra, cálculo, documento, integração, permissão, parâmetro) e, para cada uma, procura o
  par na legado — no catálogo padroes-legado/ do qa-gcpro, no texto do card, com o testador e, com OK, na
  própria legado. Classifica o card como PARIDADE (refaz uma tela da legado: vai para o qa-gcpro), MISTA (parte
  tem par na legado, parte é nova) ou NOVA (sem par), diz de onde vem o esperado de cada parte e quais modelos de
  teste se aplicam, grava a triagem.md na pasta da rodada e entrega para a qa-funcionalidade-nova. Use SEMPRE
  que alguém neste repositório informar um card de funcionalidade nova, pedir para validar, testar ou montar o
  QA de um card, colar a descrição ou os critérios de aceite de uma task, ou perguntar se uma funcionalidade
  "tem na legado" — mesmo sem usar a palavra "triagem". Validação já aberta, com a triagem confirmada, é
  continuidade da qa-funcionalidade-nova.
---

# Triagem de correlação com a legado — GCPro

O GCPro tem dois tipos de card: os que **trocam uma tela da legado por uma tela nova** (paridade, no
repositório `qa-gcpro`) e os que trazem **funcionalidade que não existia, ou que só existia em parte**. Esta
skill decide qual é o caso antes de qualquer teste, porque o tipo muda a pergunta que o QA faz:

- na paridade, a pergunta é "a tela nova faz tudo o que a legado faz?" — a legado é o oráculo;
- na funcionalidade nova, é "a entrega faz o que o card pediu, no padrão das telas novas?" — o oráculo é o
  card, e a legado só entra nas partes que já existiam lá.

Errar a triagem custa caro nos dois sentidos: tratar como nova uma regra que a legado já tinha deixa passar a
regra que sumiu; tratar como paridade o que é novo gera divergência falsa ("a legado não tem isso").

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
`System.AssignedTo`; numa segunda chamada, `expand=Relations` para pai e filhos; os comentários). **Nunca
escreva no Azure**: nem comentário, nem campo, nem vínculo. Sem o MCP, peça ao testador para colar descrição,
critérios e o comentário de entrega do dev.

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

## 5. Procurar o par na legado, parte por parte

Fontes, nesta ordem — pare na primeira que responde com evidência:

1. **O próprio card.** "Como na legado", "igual ao sistema antigo", "substitui a tela X", nome de menu ou de
   tela da legado.
2. **O catálogo do qa-gcpro.** `buscar_par_legado.py --termos "comissão,vendedor,prazo"` procura em
   `padroes-legado/*.md`, nos nomes das validações do qa-gcpro e no catálogo local (`conhecimento/funcionalidades/`),
   e devolve arquivo, linha e trecho. Abra o arquivo citado e leia o trecho inteiro antes de concluir.
3. **O testador.** "Isso existe na legado? Em qual tela?" — ele conhece o negócio; a resposta é evidência
   ("relato do testador").
4. **A legado no navegador**, só com o OK explícito do testador naquele momento e só na rede do trabalho ou na
   VM (`homologlegado.gcpro.com.br`): menu e a tela, sem gravar nada, com print `P01-legado-<estado>.png` em
   `prints/`. Regras de operação em `qa-funcionalidade-nova/references/navegador.md`.

Para cada parte, a **correlação**:

- `MESMA NA LEGADO` — a legado tem a mesma coisa: o mesmo campo, a mesma regra, a mesma ação, o mesmo
  documento. O esperado vem da legado (formato, mensagem, validação, resultado).
- `PARECIDA NA LEGADO` — a legado chega ao mesmo resultado por outro caminho (o relatório que lá era PDF e aqui
  é painel; o cálculo que lá era feito à mão e aqui é automático). O esperado é o **resultado** da legado — o
  número, o dado, o documento —, comparado com o mesmo registro; o caminho e a tela são livres.
- `SEM PAR` — não existe na legado. O esperado vem do card e dos padrões das telas novas.
- `A CONFIRMAR` — há indício, mas não evidência. Pergunte; sem resposta, a parte segue como `SEM PAR`, com a
  dúvida registrada — e a validação abre o cenário "Conferir se a legado tem <a parte>", que mantém a pergunta viva
  até o encerramento, em vez de deixá-la só na triagem.

**Pode haver correlação ou não — as duas são normais.** A triagem não procura par a qualquer custo:

- **Sem indício de par** (o GCPro nunca fez aquilo: integração nova, tela sem antecessora, regra que o card diz ser
  nova): a triagem é curta — a busca no catálogo (barata, pega o "nome parecido" que ninguém lembrou) e a pergunta ao
  testador bastam; não abra a legado. Saiu nada nos dois: `SEM PAR`, evidência "catálogo sem resultado para
  '<termos>' + relato do testador".
- **Com indício:** siga as fontes até a evidência; a legado no navegador só quando o catálogo e o testador não
  resolvem.
- **A correlação pode mudar depois.** Achou o par (ou viu que não era par) durante o teste? É a
  `qa-funcionalidade-nova` que corrige a triagem, com o testador (seção "A correlação pode aparecer ou cair").

Armadilhas:

- **Nome parecido não é par.** "Comissão" num card novo pode ser outra regra; par é o mesmo objetivo para o
  usuário, confirmado pelo que a legado faz, não pelo nome.
- **O catálogo é o que já foi confirmado.** O que está em "Ainda não visto" num `padroes-legado/<tela>.md` não é
  evidência.
- **A referência é a legado, não a homolog de outro card.** Tela nova que ainda está em paridade noutro card não
  serve de oráculo — cada card é isolado.
- **Card de correção de defeito** (bug numa tela nova já entregue): a triagem pergunta se o comportamento
  esperado existia na legado; se existia, a parte é `MESMA NA LEGADO` e o esperado vem de lá.

## 6. Classificar e confirmar com o testador

- **PARIDADE** — o card refaz uma tela ou um fluxo da legado, e todas as partes são `MESMA NA LEGADO` (o que muda
  é layout e design). **Não é deste repositório:** diga ao testador para abrir o `qa-gcpro` e pedir a paridade
  ("card <N>, tela <nome>"), que é a `qa-paridade-legado`. Grave a triagem com Status `ENCAMINHADA` — ela fica de
  registro, sem relatório aqui.
- **MISTA** — ao menos uma parte `MESMA` ou `PARECIDA NA LEGADO` e ao menos uma `SEM PAR`. A parte com par se
  confere aqui mesmo, com o esperado da legado; o resto, com o card *(decisão do time, `conhecimento/_geral.md`)*.
- **NOVA** — todas as partes `SEM PAR`.

Mostre ao testador, numa mensagem só:

```
Triagem do card <N> — <funcionalidade>
Proposta: <PARIDADE | MISTA | NOVA> — <por quê, em uma frase>

| # | Parte | Correlação | Par na legado (evidência) | Esperado vem de |
|---|---|---|---|---|
| 1 | ... | MESMA NA LEGADO | Tela X — padroes-legado/x.md:42 | Legado |
| 2 | ... | SEM PAR | — | Card (crit. 3) |

Discriminante: <o que só existe com a entrega>
Dúvidas: <partes A CONFIRMAR, com a pergunta>
Confirma a classificação?
```

Só depois da resposta: grave a `triagem.md` (classificação, rota, quem confirmou e quando, a decisão no
Histórico). Correção do testador ("isso tem na legado, na tela Y") é evidência: registre com "relato do
testador".

## 7. Entregar

- **PARIDADE:** Status `ENCAMINHADA`, Rota `qa-gcpro — qa-paridade-legado`. Com o OK do testador, commit da
  `triagem.md` (`qa(<card>): triagem <funcionalidade> — PARIDADE, encaminhada ao qa-gcpro`).
- **MISTA ou NOVA:** Status `CONFIRMADA`, Rota `qa-funcionalidade-nova`. Crie o relatório na mesma rodada:
  `python .claude/skills/qa-funcionalidade-nova/scripts/iniciar_validacao.py --card <N> --funcionalidade "<nome>" --relatorio`
  e siga com a skill `qa-funcionalidade-nova` (ferramenta `Skill`), a partir de "Montar os cenários". Não peça
  outra confirmação: o testador já pediu para validar.

## Registro

Modelo em [assets/modelo-triagem.md](assets/modelo-triagem.md) (o script já o copia). Português com acentos;
textos do card e da tela entre aspas, literais.

**Aprender com a triagem** (ciclo em `evolucao/README.md`): atrito com a triagem (pergunta mal entendida, par que se
mostrou errado depois, fonte que não respondeu) vira linha `atrito:` no Histórico da `triagem.md`, e o encerramento
da `qa-funcionalidade-nova` o leva aos candidatos. A triagem não muda a si mesma: isso é da `qa-manutencao`.
Triagem encaminhada ao qa-gcpro (PARIDADE) também deixa a sua linha em `evolucao/metricas.md` (Classificação
PARIDADE, Resultado ENCAMINHADA), junto do commit da `triagem.md`.
