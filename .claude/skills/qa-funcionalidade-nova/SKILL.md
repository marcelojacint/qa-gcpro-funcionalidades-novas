---
name: qa-funcionalidade-nova
description: >-
  QA de funcionalidade nova do GCPro (o que não existia na legado, ou só existia em parte): a partir da triagem
  de correlação com a legado (qa-triagem-legado), monta os cenários — critérios do card, partes com par na legado e
  modelos de teste —, conduz o teste na homolog um passo por vez, com o esperado escrito antes de cada passo,
  registra falhas (FAL), divergências da legado (DIV), itens a confirmar (CONF), padronização (PAD) e observações
  (OBS), chama a qa-responsividade no fim e gera o retorno ao dev no formato do comentário do Azure, numa pasta
  versionada por card. Use SEMPRE que neste repositório houver validação de funcionalidade nova em andamento ou a
  abrir depois da triagem: montar ou revisar os cenários, mandar o próximo passo, analisar prints ou o que o
  testador relatou, registrar um achado, retestar um card que voltou do dev, retomar ou complementar uma
  validação, ou encerrar e gerar o relatório — mesmo sem usar essas palavras. Card sem triagem começa pela
  qa-triagem-legado.
---

# Funcionalidade nova — GCPro

Paridade (no `qa-gcpro`) pergunta se a tela nova faz tudo o que a legado faz. Aqui a pergunta é outra: **a entrega
faz o que o card pediu, no padrão das telas novas — e, onde já existia algo na legado, sem perder o que a legado
fazia?** Não há uma tela inteira para copiar; o esperado de cada cenário vem de uma fonte, e a fonte decide o que
um desvio vira:

| Fonte do esperado | De onde | Desvio vira |
|---|---|---|
| **Card** | critério de aceite, descrição, comentário do dev que fixa a regra | `FAL` |
| **Legado** | parte que a triagem deu como `MESMA` ou `PARECIDA NA LEGADO` | `DIV` (critério da paridade) |
| **Padrão** | decisão do time sobre as telas novas, item do #2078 | `FAL`, ou `PAD` se for formato/componente do #2078 |
| **Modelo** | regra universal de um modelo de teste: sem erro do sistema, sem dado perdido, sem gravar inválido | `FAL` |
| **Testador** | regra de negócio que o testador informou | `FAL` |
| **Sem fonte** | ninguém diz como deve ser | `CONF` — nunca `FAL` |

**Falha precisa de fonte.** "Eu faria diferente" não é falha: sem fonte, é pergunta (CONF). Com fonte, é falha
mesmo que pareça detalhe — e a fonte vai escrita no item, para o dev não discutir gosto.

**O que conta e o que não conta** está em "Decisões do time": as deste repositório (`conhecimento/_geral.md`) e as
do `qa-gcpro` (`padroes-legado/_geral.md`) que tratam das telas novas — layout livre, teste pelo olhar do usuário,
campo digitado tecla por tecla, moeda numa linha, filtros sempre visíveis, paginação, impressões, #2078… A lista
fica só lá, para não haver duas versões. Leia as duas antes de toda validação (passo 1).

**Avise o que foge do padrão.** Regra repetida ou contraditória entre a skill, `conhecimento/_geral.md` e o
`_geral.md` do qa-gcpro; a mesma diferença decidida de jeitos opostos em cards parecidos; trabalho de outra rodada
sem commit: diga ao testador na hora. Quem decide é ele.

**A skill aprende, mas não durante a validação** (ciclo em `evolucao/README.md`). No início, ela lê o que já foi
promovido (`evolucao/aprendizados.md`); durante, só anota o atrito que a skill causou e a previsão que errou; no
encerramento, registra a rodada nas métricas, atualiza o débito de cobertura, compara os atritos com os candidatos
(`evolucao/candidatos.md`) e diz se a manutenção está devida. Mudar skill, modelo ou script é da `qa-manutencao`, numa
etapa separada — nunca no meio de uma validação (exceção: risco de dado na base, com OK e aviso ao time).

## Repositório compartilhado

- Cada validação vive em `validacoes/<card>-<funcionalidade>/r<N>-<data>-<testador>/`; ninguém edita a pasta de
  outra pessoa. A estrutura de pastas é o índice.
- O que cresce e é de todos: `conhecimento/` (decisões, catálogo das funcionalidades, achados conhecidos) e
  `modelos-de-teste/`. Em conflito, mantenha o conteúdo dos dois lados.
- `git fetch` antes de começar (main atrás: avise quantos commits e de quem, e `git pull --ff-only`); no fim, commit
  só do que é seu. Nunca `git add -A`, force-push, `reset --hard`, `checkout --`, `clean` nem stash por conta própria.
  Pull recusado por commits locais: commit só do seu, `git pull --rebase`, conflito mantendo os dois lados, e confira
  que nada sumiu — como no passo 1 da `qa-paridade-legado` do qa-gcpro.
- O `qa-gcpro` é **só leitura** daqui.

Scripts: só biblioteca padrão do Python, rodados da raiz do repositório (`python`; sem ele, `python3` ou `py`).

## Fluxo

1. Abrir, retomar ou reabrir
2. Montar os cenários
3. Executar na homolog, um passo por vez
4. Classificar os achados
5. Resolver o que ficou a confirmar
6. Encerrar

### 1. Abrir, retomar ou reabrir

1. **Sincronizar:** `git fetch` aqui e no qa-gcpro (regras da `qa-triagem-legado`, passo 1).
2. **Triagem primeiro.** Sem `triagem.md` confirmada na rodada, chame a `qa-triagem-legado` e volte daqui quando ela
   entregar. Com a triagem `CONFIRMADA` (MISTA ou NOVA) e sem `relatorio.md`:
   `python .claude/skills/qa-funcionalidade-nova/scripts/iniciar_validacao.py --card <N> --funcionalidade "<nome>" --relatorio`
   O JSON diz `acao` (`relatorio_criado`, `retomada`, `reaberta`, `criada`), os caminhos, os próximos números
   (`proximo_cen`, `proxima_fal`…) e o contexto: `conhecimento_geral`, `catalogo` da funcionalidade, `qa_gcpro_geral`,
   `qa_gcpro_padronizacao`.
   - `retomada` → leia `triagem.md` e `relatorio.md`; diga em uma linha onde parou ("12 de 20 cenários verificados,
     falta a impressão") e continue.
   - `rodadas_anteriores` com relatório → é reteste: veja [references/reteste.md](references/reteste.md).
   - Complementar uma validação encerrada, sem mexida do dev (print que faltou, decisão que chegou): `--reabrir`.
3. **Ler:** "Avisos para um testador" e "Decisões do time" de `conhecimento/_geral.md` (aviso para quem está testando:
   mostre antes de tudo); as "Decisões do time" do `_geral.md` do qa-gcpro; `evolucao/aprendizados.md` (regras
   promovidas, terreno do GCPro e débito de cobertura); o catálogo da funcionalidade, se existir; e, nas partes com
   par na legado, o `padroes-legado/<tela>.md` do qa-gcpro de cada uma. Retomada em conversa nova relê tudo isso.
4. **Achados conhecidos:** leia em `conhecimento/achados-conhecidos.md` as entradas da área do card. Se um reaparecer,
   é ocorrência do achado conhecido, não falha nova deste card.

### Modo: prints, navegador ou híbrido

Com o Playwright na sessão, pergunte como seguir: `prints` (o testador opera e manda prints), `navegador` (você opera
a homolog — e a legado, nas partes com par, só na rede do trabalho ou na VM) ou `híbrido` (você opera a homolog; os
prints da legado vêm do testador). Sem Playwright, `prints`, sem perguntar. Antes da primeira ação no navegador, leia
[references/navegador.md](references/navegador.md): o que a escolha autoriza, o que pede OK a cada vez, ambientes e
login, como medir sem se enganar. **Nada de navegador, login ou chamada autenticada sem o OK do testador.**

Prints que o testador manda (Win+Shift+S e Ctrl+V no chat, ou arrastados para `entrada/`):
`python .claude/skills/qa-funcionalidade-nova/scripts/buscar_prints.py --desde "<AAAA-MM-DD HH:MM>"` (ou
`--so-entrada`), abra cada candidato, case com o que foi enviado e copie para `prints/` como
`PNN-homolog-<estado>.png` (`PNN-legado-…` na parte com par; `PNN-padrao-…` para a tela nova que já segue o padrão).
Da `entrada/`, mova; das pastas pessoais, copie. Registre o mapeamento no Histórico. Item só se marca com o print
salvo ou com relato explícito do testador.

### 2. Montar os cenários

Leia [references/montar-cenarios.md](references/montar-cenarios.md) antes da primeira montagem da conversa. Em
resumo, a partir da `triagem.md`:

1. **Discriminante primeiro** (`CEN-01`): algo que só existe com a entrega. Ausente na homolog → a entrega não
   chegou; o resto espera, e nada vira falha.
2. **Um ou mais cenários por critério do card**, dividindo critério composto ("salva e envia e-mail" são dois).
3. **Partes com par na legado:** o inventário só do que a parte toca (campos, colunas, mensagens, validações,
   resultado), com o esperado tirado da legado — o mesmo jeito do checklist da paridade.
4. **Modelos de teste** de cada parte (`modelos-de-teste/`, indicados na triagem): os cenários que o card não
   escreveu mas que toda funcionalidade daquele tipo precisa (obrigatório, inválido, limite, permissão, persistência,
   impressão). Tire os que não se aplicam; não invente regra de negócio — sem fonte, o esperado é pergunta.
5. **Transversal das telas novas** (`modelos-de-teste/transversal-telas-novas.md`) para toda parte com tela.
6. **Débito de cobertura:** dimensão com 3 ou mais rodadas sem medir (`evolucao/aprendizados.md`) que cai
   naturalmente no escopo deste card (ele grava, imprime, tem permissão…) — proponha absorvê-la nesta rodada, com os
   cenários que a medem. Não force dimensão que o card não toca.
7. **Correlação em aberto:** parte que a triagem deixou `A CONFIRMAR` ganha o cenário "Conferir se a legado tem
   <a parte>" (fonte `Triagem (A CONFIRMAR)`), que só fecha com a resposta do testador ou com a legado vista.

Escreva na seção Cenários, uma tabela por parte (`### <parte>`), com o **Esperado escrito antes de executar**: um
desfecho só, com o texto literal da tela quando houver. Cenário que grava leva "(grava)". Diga ao testador numa linha
o tamanho ("montei 22 cenários: 9 do card, 6 da legado, 7 dos modelos") e mostre a lista **uma vez**, curta (ID ·
cenário · fonte), perguntando se falta algo que ele sabe do negócio — numa funcionalidade nova, ele é quem conhece o
uso. Depois disso, siga.

### 3. Executar na homolog, um passo por vez

Escolha o próximo passo que verifica mais cenários pendentes e passe ao testador **um passo por mensagem**:

```
Link:            <URL da tela, ou "a mesma aba">
Acesso:          <usuário, empresa, unidade de negócio — sem senha>
O que fazer:     1. <ação, dizendo em qual tela> → print
                 2. <ação> → print (ou "basta dizer")
                 3. <como sair sem gravar: "CANCELAR, sem salvar">
Saída esperada:  <UM desfecho, com o texto literal da tela — e a fonte: "(crit. 3 do card)">
Saída com erro:  <o que, neste passo, vira falha — nomeado antes do clique>
O que ignorar:   <o que é livre (layout) ou já está registrado (FAL-NN, AC-NN)>
```

- O esperado sai **antes** do teste, sempre: escrito depois, qualquer tela vira "esperada". Errar a previsão é
  informação — corrige a premissa ou mostra que o teste não media o que se pensava.
- Próximo passo só depois do resultado do atual (print ou relato). Se o testador fez outra coisa, aproveite e repita
  no passo seguinte o que faltou.
- Passo que grava diz isso, com o registro de teste (prefixo `QA`) e como desfazer. Legado e homolog usam o mesmo
  banco: o que se grava numa aparece na outra. **A legado é só leitura** — o teste que grava se faz na homolog.
- Ação destrutiva (excluir, cancelar, estornar) só num registro criado para o teste, nunca na massa de outro uso.
- Linhas curtas, quebradas com recuo.

No modo navegador, quem executa é você: o bloco diz o que vai fazer, e o que grava espera o OK (tabela "Testes que
gravam" de `references/navegador.md`).

**Achou? Pare e mostre — um por mensagem**, com a imagem já montada e aberta, e espere a decisão:

```
Achado <N>: <título curto>
Onde:      <tela → caminho até o ponto>
Esperado:  <o que deveria — e a fonte: crit. 3 do card · legado (tela X) · padrão (decisão Y)>
Homolog:   <o que acontece>
Proposta:  FAL <ALTA|MÉDIA|BAIXA> — <o que o usuário perde>
           (ou DIV <sev.> — parte com par na legado; CONF — <pergunta>; PAD — #2078 "<item>"; OBS — visual)
Prints:    <comparação aberta> · <print da homolog> · <print da legado ou do padrão, se houver>
```

- Monte a imagem em `comparacoes/` da pasta da validação, em painéis, com o ponto contornado em vermelho e, quando
  houver, o modelo a seguir em verde (legado, ou tela nova que segue o padrão):
  `python .claude/skills/qa-funcionalidade-nova/scripts/montar_comparacao.py <pasta>/comparacoes/<nome>.png --config <json> --abrir`.
  Falha cuja fonte é o card: um painel da homolog, com o critério do card no texto do painel. Sem a imagem à vista,
  não peça decisão; a decisão vem escrita no chat.
- Respostas: "validar <severidade>" → FAL (ou DIV); "pergunta ao dev" → CONF `PENDENTE`; "é melhoria (aceitar)" →
  `ACEITO — só este card`; "vai para o 2078" → PAD; "visual" → OBS; "descartar" → o cenário fica `CONFORME`, com a
  decisão no Histórico. Só depois grave o item, o status do cenário e o Histórico, e rode o conferidor.
- **Varredura do desvio:** achou um defeito? Procure o mesmo nos elementos do mesmo tipo (todas as datas, todos os
  campos de valor, todas as ações da grid) e registre todas as ocorrências no mesmo item. Ocorrência esquecida faz o
  card voltar.
- **Achado que não é deste card** (defeito em outra tela, que já existia antes da entrega): mostre ao testador e,
  com o OK, registre em `conhecimento/achados-conhecidos.md` (AC-NN). Não vai para o relatório do card.

**Avançar.** Depois de cada passo, grave o relatório e responda curto: o resultado ("Bate com o esperado: … —
P05 salvo"), o progresso ("14 de 22 cenários verificados") e "Próximo passo (N):" com o bloco. Repita até não
sobrar cenário que dê para verificar agora.

**Anotar para aprender, sem interromper.** Uma linha no Histórico, na hora:

- `atrito: <o quê>` — o que a skill, um script ou um modelo causou: passo que confundiu o testador, pergunta mal
  entendida, script que pediu trabalho à mão, cenário que faltou (o testador trouxe ou o card voltou por ele), par na
  legado que a triagem errou. Defeito do produto não é atrito.
- `previsão errada: <esperado> → <o que aconteceu> — <o que revelou>` — quando o esperado errou por premissa (massa,
  regra mal lida, instrumento que não media), não por defeito. A previsão errada costuma ser o achado mais valioso.
- `triagem corrigida: <parte>, <de> → <para>, <por quê>` — também na `triagem.md`.

**A correlação pode aparecer ou cair no meio da validação** — a triagem é a melhor leitura do começo, não uma
certeza. Viu que a legado tem uma parte dada como `SEM PAR` (a mensagem é a mesma da tela antiga, o testador lembra
de onde vem), ou que o par da triagem não era par? Mostre ao testador, com a evidência, e só com a confirmação dele:

- **apareceu o par** (SEM PAR ou A CONFIRMAR → MESMA ou PARECIDA): atualize a parte na `triagem.md` (evidência, quem
  confirmou) e, se a funcionalidade era NOVA, a Classificação e a linha "Correlação com a legado" do relatório para
  MISTA; acrescente os cenários da legado daquela parte (montar-cenarios, item 3), com o par de prints legado ×
  homolog. Daí em diante, desvio da legado nessa parte é DIV.
- **o par caiu** (MESMA ou PARECIDA → SEM PAR): atualize a triagem (e a Classificação, se não sobrou parte com par:
  NOVA); os cenários com fonte `Legado` daquela parte passam a ter a fonte que sobrar (card, padrão) ou saem, com uma
  linha no Histórico; cada DIV dela é revista com o testador — vira FAL se o card ou um padrão diz o esperado, CONF se
  ninguém diz.
- Nos dois casos, `triagem corrigida:` no Histórico — é sinal para a manutenção afinar a triagem.

**Leitura honesta:**

- Veredito só com a ação feita e o resultado visto (print, leitura da página, relato do testador). Ler o código diz
  o que deveria acontecer; só o teste diz o que acontece. O código serve para saber se um teste grava e para a
  "Sugestão ao dev".
- **Persistência:** mensagem de sucesso não prova gravação. Reabra o registro (grid e "Editar") e confira campo a
  campo; o que a tela não mostra, só uma consulta prova — e na homolog quem roda consulta é o testador.
- **Ausência:** antes de dizer que algo não existe, espere carregar, procure rolagem, filtre por visível. Antes de um
  "vazio" ou "zero" virar falha, prove que o instrumento mede: o mesmo teste onde o resultado existe tem de dar positivo.
- Detalhe miúdo em print grande: amplie (`recortar_print.py <print> <saida> --regiao x,y,l,a --zoom 2`). Ilegível:
  não adivinhe — peça o print de perto.
- Não dá para testar agora (sem permissão, sem dado na base): `NÃO VERIFICADO`, com o motivo e o que falta na coluna
  Homolog. Antes, procure o dado por navegação e leitura (outra unidade, outro registro).
- O teste é pelo olhar do usuário: nada aberto pelo console, por chamada direta ou com valor simulado na página.

### 4. Classificar os achados

Definições, severidade e exemplos em [references/classificacao.md](references/classificacao.md). Status de cada
cenário: `CONFORME` · `FALHA (FAL-NN)` · `DIVERGENTE (DIV-NN)` · `A CONFIRMAR (CONF-NN)` · `ACEITO (CONF-NN)` ·
`PADRONIZAÇÃO (PAD-NN)` · `NÃO VERIFICADO`.

- **FAL:** a entrega não faz o que o card ou um padrão decidido diz. ALTA (o critério não é cumprido no caminho
  principal, dado errado ou perdido, erro do sistema, ação sem permissão), MÉDIA (cumpre, mas não do jeito pedido),
  BAIXA (detalhe que não muda o uso).
- **DIV:** só nas partes com par na legado — o critério e a severidade da paridade.
- **CONF:** sem fonte, ambíguo, ou pode ser intencional. **PAD:** formato ou componente do #2078. **OBS:** visual em
  1920×1080 ou sugestão; vai para o dev e não pesa no resultado.
- Um item = um desvio (o mesmo aspecto com o mesmo problema); aspectos diferentes do mesmo elemento são itens
  diferentes. Numere na ordem em que surgem e não renumere.

### 5. A confirmar

Cada CONF traz uma pergunta objetiva; quem decide é o testador — nunca aceite por conta própria, porque aceitar
tira a diferença da frente do dev. Recomende com critério (o que o usuário ganha ou perde) e ofereça as saídas:
`VIROU FAL-NN` (ou `DIV-NN`), `ACEITO — só este card`, `ACEITO — todas as funcionalidades` (vira regra em
`conhecimento/_geral.md`, com data e quem decidiu — antes, procure regra igual ou contrária aqui e no qa-gcpro) ou
`PENDENTE` com "**Aguardando:**" (dev, gestor). Com várias pendentes, pergunte tudo numa mensagem só.

### 6. Encerrar

Quando o testador pedir, ou quando não sobrar cenário a verificar (aí proponha encerrar):

1. **Pendências numa mensagem só:** as CONF sem decisão, os cenários NÃO VERIFICADO (com o motivo e o que faltaria
   para testar) e a correlação que ficou em aberto ("a legado tem <a parte>?"). Espere a resposta.
2. **Responsividade:** chame a skill `qa-responsividade` na mesma pasta (`--pasta <rodada>`), no mesmo modo, para as
   telas que a funcionalidade criou ou mudou. Dispensada pelo testador: Histórico e "Responsividade: NÃO VERIFICADA"
   no Resumo.
3. **Conferir, ainda EM ANDAMENTO:**
   `python .claude/skills/qa-funcionalidade-nova/scripts/conferir_relatorio.py <relatorio.md>` — corrija os erros.
4. **Cabeçalho e Resumo:** Status `ENCERRADA`; Resultado `NÃO CONFORME` (ao menos uma FAL ou DIV), `INCONCLUSIVO`
   (nenhuma, mas CONF pendente ou cenário não verificado) ou `CONFORME`. No Resumo, `**Resultado:** <RESULTADO> —
   <frase>`, a linha de contagem exatamente como o script imprimiu e a lista do modelo; por último, "Responsividade:
   <RESULTADO> — <contagem>". O card volta se a funcionalidade **ou** a responsividade sair NÃO CONFORME.
5. **Prints certos:** abra uma última vez os prints citados nos itens e confirme que mostram o que o texto afirma.
6. **Catálogo da funcionalidade:** crie ou atualize `conhecimento/funcionalidades/<funcionalidade>.md` (modelo em
   [assets/modelo-catalogo-funcionalidade.md](assets/modelo-catalogo-funcionalidade.md)) com o que se confirmou: regras,
   mensagens literais, telas e menus, parâmetros que mudam o comportamento, massa útil. É o que deixa o reteste e o
   próximo card da mesma área mais rápidos. Cenário que se mostrou útil e não estava em nenhum modelo vira `atrito:`
   no Histórico (categoria MODELO): o modelo só muda pela `qa-manutencao`.
7. **Histórico** com a data e o resultado; **conferir de novo** até sair sem erro.
8. **Retorno ao dev** — o mesmo formato e a mesma entrega do qa-gcpro, detalhados em
   [references/entrega-dev.md](references/entrega-dev.md): `gerar_relatorio_dev.py` (com `--dev` do responsável no
   card e `--ordem` na ordem de uso), revisão do `relatorio-dev.md` em frases corridas, `checklist-dev.json`, página
   de correções publicada pelo Artifact (`gerar_pagina_dev.py`) e `preparar_entrega_dev.py --abrir` (cabe ou não num
   comentário de 1 MB; partes; PDF como plano B). Nenhum link do Claude vai para o Azure.
9. **Aprendizado da rodada** (`evolucao/README.md`) — depois do retorno ao dev pronto, nunca antes:
   1. **Métricas:** uma linha em `evolucao/metricas.md` (colunas descritas lá), com os "Achados por origem" (de qual
      tipo de cenário saiu cada FAL e DIV: card, modelo — com o código do cenário —, legado), a triagem (confirmada
      ou corrigida), as previsões erradas e as dimensões não medidas.
   2. **Débito de cobertura** em `evolucao/aprendizados.md`: +1 na dimensão que o card tocava e ficou sem medir, zero
      na que foi medida, nada na que o card não toca; data na última coluna.
   3. **Candidatos:** leia `evolucao/candidatos.md` e compare cada `atrito:` do Histórico — `NOVA`, `RECORRENTE`
      (cite o CAND) ou sem evidência suficiente. **Filtro:** só o muito válido (risco à evidência ou ao resultado,
      atrito que custou parte da rodada, regra que aprovaria algo errado, cenário que faltou e fez o card voltar,
      triagem que errou o par), no máximo três. Passou no filtro: pergunte "gravar como candidatos?" e, com o OK,
      crie o `CAND-NNN` ou some a ocorrência ao existente. Nada passou: não toque no assunto.
   4. **Higienização curta**, em poucas linhas: candidatos duplicados (qual absorve qual) e os que atingiram o
      critério de promoção com esta rodada — só a proposta; aplicar é da `qa-manutencao`.
   5. **Manutenção devida?** `python .claude/skills/qa-manutencao/scripts/manutencao_devida.py` — leve a saída, em
      uma ou poucas linhas, para a resposta final.
10. **Git:** mostre o que vai no commit (pasta da rodada + o que você mudou em `conhecimento/`, `modelos-de-teste/` e
    `evolucao/`) e pergunte se pode commitar e subir. Com o OK: `git add` só desses caminhos;
    `git commit -m "qa(<card>): funcionalidade <nome> r<N> — <RESULTADO>"`; `git pull --rebase`; `git push`. Conflito
    em `evolucao/` ou `conhecimento/` (outro testador encerrou junto): mantenha as duas linhas; `CAND-NNN` repetido —
    renumere o seu antes do push.
11. **Resposta final:** resultado e contagem, o link da página de correções (quantas partes e como colar), se cabe
    num comentário, uma linha por FAL e DIV, o resultado da responsividade, o que ficou pendente, os candidatos
    gravados e a linha "Manutenção: …" do passo 9. Feche o navegador, se foi usado.

## Escrita do relatório

Quem lê é o dev que vai corrigir e quem retestar — gente que não estava na conversa. Cada item se sustenta sozinho:
onde, o esperado e a fonte dele, o observado, as outras ocorrências, o print e um critério de correção verificável.
Textos da tela e do card entre aspas, literais. Português com acentos. Edite o `relatorio.md` direto; os comentários
`<!-- -->` do modelo são guia e podem ficar. Os exemplos dentro deles usam "NN" no título ("### FAL-NN —"): ao
inserir um bloco por script, procure o título real, nunca o primeiro "### FAL-" do arquivo. Barra vertical dentro de
célula de tabela se escreve `\|`.

**Como reproduzir** (em toda FAL, DIV e OBS) é o roteiro manual: caminho de menu e passos separados por "→", com o
registro usado — o dev chega ao ponto sem perguntar. Vai para o dev a partir do nome da tela.

**Prints do item** são os que vão para o dev: o que mostra o defeito — e, na DIV, o par legado × homolog; na FAL com
fonte no padrão, a tela que segue o padrão × a homolog. Mais de um par só se for necessário; os outros ficam em
Evidências. No texto alternativo, depois de "—", o que o print mostra.
