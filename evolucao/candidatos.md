# Candidatos a evolução — skills e modelos de teste

Registro de hipóteses, não de instruções. Ler só no encerramento (para comparar) e na manutenção; nunca usar um
candidato para mudar o resultado da validação em andamento. Vale para as três skills (`qa-triagem-legado`,
`qa-funcionalidade-nova`, `qa-responsividade`), os scripts e `modelos-de-teste/`. O ciclo está no
[README](README.md).

**Quem escreve:** o encerramento, só com o OK do testador à pergunta "gravar como candidatos?" (cria candidato
`NOVA` ou soma ocorrência ao `RECORRENTE`); e a manutenção (estados, fusões, promoções, descartes).

## Estados

- `CANDIDATO` — observação ainda sem recorrência suficiente.
- `CONFIRMADO` — atingiu o critério de promoção; aguarda a manutenção.
- `PROMOVIDO` — incorporado (diga onde); sai da lista ativa na auditoria seguinte.
- `DESCARTADO` — contradito, obsoleto, específico demais ou sem recorrência útil (diga por quê).

## Critérios de promoção

| Escopo | Evidência mínima |
|---|---|
| Regra de QA (skill ou modelo) | 3 rodadas independentes (cards diferentes), com pelo menos 2 testadores |
| Playwright | 2 rodadas independentes com a ferramenta |
| Integridade da evidência ou risco à base | 1 ocorrência grave, com aprovação explícita e o motivo registrado |
| Terreno do GCPro (fato do ambiente) | vai para o terreno em `aprendizados.md` quando confirmado; nunca vira regra geral |
| Defeito do produto, indisponibilidade ocasional, preferência isolada | não entra |

## Campos obrigatórios

```
### CAND-NNN — <formulação estreita: o atrito e a mudança, em uma linha>

- **Estado:** CANDIDATO | CONFIRMADO | PROMOVIDO em <data> (<onde>) | DESCARTADO em <data> (<por quê>)
- **Categoria:** TRIAGEM | CENÁRIOS | MODELO | EXECUÇÃO | CLASSIFICAÇÃO | ENTREGA | SCRIPT | NAVEGADOR
- **Escopo:** <arquivo e seção que mudariam>
- **Ocorrências:**
  - <card rN>, <data>, <testador> — <o que aconteceu, com o impacto>
- **Contradições:** <regra ou candidato que diz o contrário, ou "nenhuma">
- **Mudança proposta:** <o texto ou o comportamento novo, pronto para aplicar>
```

Numere em sequência (`CAND-001`, `CAND-002`…) e não renumere: o número é citado nas regras promovidas.

## Candidatos ativos

Última auditoria: nenhuma (repositório criado em 2026-12-10).

### CAND-001 — Modal aberta bloqueia a navegação e os prints da leva seguinte mostram a tela anterior, sem erro: fechar e confirmar o fechamento antes de sair da tela

- **Estado:** CANDIDATO
- **Categoria:** NAVEGADOR
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/references/navegador.md`, "Tropeços conhecidos" — e o
  "Leitura honesta" do passo 3 da `qa-funcionalidade-nova`, que já manda provar que o instrumento mede.
- **Ocorrências:**
  - card 3041 r1, 2026-12-21, Matheus Nascimento — com a modal "EDITAR UNIDADE DE NEGOCIO" ainda aberta, a navegação
    para Matéria-Prima, Linha e Etapa não aconteceu: a página ficou na anterior e os prints saíram **sem erro
    nenhum**, com aparência de tela legítima. Os prints P12, P13 e P14 foram apagados e a leva refeita. Se o
    título de cada tela não tivesse sido conferido print a print, a ausência da aba "Esquadrias" teria sido lida
    em três telas que nunca abriram — achado falso, com evidência aparentemente boa.
- **Contradições:** nenhuma.
- **Mudança proposta:** no `navegador.md`, em "Tropeços conhecidos": "Modal aberta trava a navegação e **não dá
  erro**: a página segue na tela de trás e o print parece válido. Antes de sair de uma tela, feche a modal
  ("CANCELAR" ou o X) e confirme que ela fechou; depois de navegar, confira o título da tela no próprio print antes
  de registrar qualquer cenário daquela leva."

### CAND-002 — A busca de código do MCP do Azure DevOps não responde no projeto GCPro: conferir critério de código navegando a árvore de arquivos

- **Estado:** CANDIDATO
- **Categoria:** EXECUÇÃO
- **Escopo:** "Terreno do GCPro" em `evolucao/aprendizados.md` (`depende-de: azure-devops`); se confirmado, vira fato
  de terreno, não regra geral.
- **Ocorrências:**
  - card 3041 r1, 2026-12-21, Matheus Nascimento — `search_code` devolveu `infoCode` 15 e 17 e nenhum resultado, em
    duas tentativas. A conferência dos critérios 5, 6 e 7 (constante, serviço e regressão do Veículos) foi feita
    abrindo a árvore caminho por caminho. Somou-se ao fato de o card apontar `src/GCPro.Web.*` quando a árvore real
    é `NETCore/GCPro.Web/src/...`.
  - card 2955 r1, 2026-12-22, Matheus Nascimento — `repo_search_commits` não achou o commit da entrega, nem por
    "2955" nem por "impostos", em dois repositórios. A mudança proposta deste candidato manda "ir direto pelo commit
    vinculado ao card", e foi justamente o commit vinculado que não se localizou: a conferência do que o dev mexeu
    foi feita lendo o JavaScript da própria tela no navegador (`esconderModalidade`, `#btnSalvar`, `formValid`), o
    que só dá para fazer porque a tela do legado serve o script em claro. Numa tela do sistema novo, não daria.
- **Contradições:** nenhuma.
- **Mudança proposta:** no terreno, "No projeto GCPro a busca de código do MCP do Azure (`search_code`) não responde
  (`infoCode` 15 e 17). Para conferir critério de código, vá direto pelo commit vinculado ao card e navegue a
  árvore; a raiz do código é `NETCore/GCPro.Web/src/`, e os caminhos escritos nos cards costumam começar em
  `src/`."

### CAND-003 — A página do `gerar_pagina_dev.py` sai sem `<!DOCTYPE html>` e sem a meta que o Artifact exige, e precisa ser remendada à mão antes de publicar

- **Estado:** CANDIDATO
- **Categoria:** SCRIPT
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/scripts/gerar_pagina_dev.py` (montagem do HTML) — e a cópia
  equivalente no qa-gcpro, que tem o mesmo script.
- **Ocorrências:**
  - card 3041 r1, 2026-12-21, Matheus Nascimento — o arquivo começa em `<title>`, sem `<!DOCTYPE html>`, sem
    `<html>`/`<head>` e sem `<meta name="claude:search">`. O servidor de artefatos recusa conteúdo que não se leia
    como HTML e pede a meta em toda página nova, então o arquivo teve de ser remendado à mão no scratchpad antes
    de publicar. Acontece em toda rodada que gera a página.
- **Contradições:** nenhuma.
- **Mudança proposta:** o script passa a abrir o HTML com `<!DOCTYPE html>`, `<html lang="pt-BR">`, `<head>`,
  `<meta charset="utf-8">` e o `viewport`, e a gravar logo depois do `<title>` uma
  `<meta name="claude:search">` montada do card, da rodada e dos itens (sem nome de pessoa).

### CAND-004 — Chrome preso por outra sessão do Claude trava o Playwright e o `browser_close` não solta: conferir de quem é o processo antes de matar

- **Estado:** CANDIDATO
- **Categoria:** NAVEGADOR
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/references/navegador.md`, "Tropeços conhecidos".
- **Ocorrências:**
  - card 3042 r1, 2026-12-21, Matheus Nascimento — toda chamada do Playwright devolveu "Browser is already in use
    (mcp-chrome-7717e3f)" e o `browser_close` também falhou: o lock não é da conexão, é do perfil do Chrome. O
    processo (PID 32520) pertencia ao servidor MCP de **outra sessão** do Claude, do card 3041, ociosa havia três
    horas. Custou a abertura da rodada. Resolveu-se mandando mensagem àquela sessão pelo `SendMessage`, que fechou
    o navegador — matar o processo chegou a ser autorizado pelo testador e não foi preciso.
- **Contradições:** nenhuma.
- **Mudança proposta:** nos "Tropeços conhecidos": "**'Browser is already in use'**: o lock é do perfil do Chrome,
  não da conexão — o `browser_close` não resolve. Antes de matar o processo, descubra de quem ele é
  (`Get-CimInstance Win32_Process` pelo PID, subindo até o processo pai) e veja em `ListAgents` se há outra sessão
  do Claude viva: pedir a ela, pelo `SendMessage`, que feche o navegador é mais seguro do que matar, porque pode ser
  uma validação de outra pessoa no meio de uma leva. Matar só com o OK do testador."

### CAND-005 — A tabela de exemplo do modelo de relatório usa IDs reais (CEN-01, CEN-02, CEN-03) e atrai a medição para dentro do comentário

- **Estado:** CANDIDATO
- **Categoria:** MODELO
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/assets/modelo-relatorio.md`, seção "Cenários" (e as tabelas de
  exemplo das outras seções, que já usam "NN"); a cópia equivalente no qa-gcpro.
- **Ocorrências:**
  - card 3042 r1, 2026-12-21, Matheus Nascimento — a medição do discriminante foi gravada na **linha de exemplo**
    dentro do comentário `<!-- -->`, que começa com "| CEN-01 | (exemplo) Menu ...", enquanto a linha verdadeira do
    CEN-01, logo abaixo em "### Discriminante", ficou vazia. O relatório passou pelo conferidor sem erro (a linha
    comentada não é lida) e o cenário seguiu marcado NÃO VERIFICADO até a conferência final. Evidência real num
    lugar que não vale, e um cenário medido contado como não medido.
  - card 3043 r1, 2026-12-23, Matheus Nascimento — agora pelo outro lado: o script escrito para atualizar o status
    dos 36 cenários casou `^\| (CEN-\d\d) \|` e **sobrescreveu as três linhas de exemplo** CEN-01, CEN-02 e CEN-03
    de dentro do comentário `<!-- -->`, que tiveram de ser restauradas à mão. O conferidor não acusa (não lê o
    comentário), então o estrago só aparece numa leitura atenta do arquivo. Mesma causa da primeira ocorrência:
    IDs reais numa tabela de exemplo. Custou parte da rodada e exigiu uma guarda `dentro_comentario` no script.
- **Contradições:** nenhuma — a própria `qa-funcionalidade-nova` já alerta para isso em "Escrita do relatório"
  ("os exemplos ... usam 'NN' no título"), mas a tabela de cenários do modelo não segue a própria regra.
- **Mudança proposta:** trocar os IDs da tabela de exemplo por `CEN-NN`, `CEN-NN+1` e `CEN-NN+2` (ou `CEN-XX`), de
  modo que nenhuma linha de exemplo possa ser confundida com um ID real; e o `conferir_relatorio.py` avisar quando
  encontrar, dentro de um bloco `<!-- -->`, uma linha começando por "| CEN-" com Status preenchido.

### CAND-006 — Aviso efêmero lido depois de sumir vira "a tela não avisa nada" no relatório: ler o `#toast-container` no instante do clique

- **Estado:** CONFIRMADO
- **Categoria:** NAVEGADOR
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/references/navegador.md`, seção de medir sem se enganar (e a
  cópia equivalente no qa-gcpro); "Leitura honesta" da `qa-funcionalidade-nova`, no item da ausência.
- **Ocorrências:**
  - card 2955 r1, 2026-12-22, Matheus Nascimento — li o `#toast-container` cerca de 10 s depois de clicar em
    "Salvar" e registrei no relatório que a tela barrava a gravação "sem nenhuma mensagem". **Era falso:** o toastr
    da tela some em ~5 s, e o que a tela mostra são quatro avisos, um por campo obrigatório ("O preenchimento do
    campo "CST IPI" é obrigatório." e os outros três). A afirmação errada chegou ao relatório e só não foi ao
    comentário do card porque o testador pediu para aprofundar o achado. Remediado lendo a 300 ms, 1 s, 1,7 s e
    2,4 s do clique (print P12).
- **Contradições:** nenhuma — a regra da ausência ("antes de dizer que algo não existe, espere carregar, procure
  rolagem") trata do contrário: do elemento que ainda vai aparecer, não do que já sumiu.
- **Mudança proposta:** no `navegador.md`, "Mensagem que some sozinha (toastr, alerta de topo) se mede **no instante
  do clique**, não depois: leia o `#toast-container` (ou o contêiner equivalente) em várias leituras curtas a partir
  de ~300 ms, não numa leitura só alguns segundos depois. Contêiner vazio numa leitura tardia **não** é evidência de
  que a tela não avisou — é instrumento que não mede." E, na "Leitura honesta", acrescentar à regra da ausência:
  "aviso efêmero, além disso, tem de ser lido cedo; senão o 'vazio' é do relógio, não da tela."

### CAND-007 — A triagem não tem categoria para a parte que **é** a própria tela legada (card que corrige a legado), e a validação para à espera de decisão do testador

- **Estado:** CANDIDATO
- **Categoria:** TRIAGEM
- **Escopo:** `.claude/skills/qa-triagem-legado/SKILL.md`, passo 5 (lista de correlações) e passo 6 (classificação);
  `assets/modelo-triagem.md`.
- **Ocorrências:**
  - card 2955 r1, 2026-12-22, Matheus Nascimento — card de back-end do legado: corrige uma regressão de 29/10/2025
    **na própria tela legada** (Configuração de Impostos), e o próprio card declara a tela do sistema novo correta.
    Nenhuma das quatro correlações descreve isso: não é `TROCA DE TELA` (não há tela nova substituindo nada), não é
    `COM CORRELAÇÃO` nem `SEM CORRELAÇÃO` (a parte não é nova — ela é a legado), e não é `A CONFIRMAR` (não falta
    evidência; a evidência é clara). A armadilha escrita na skill ("card de correção de defeito numa tela que veio
    da legado → `TROCA DE TELA`, para o qa-gcpro") é o caso oposto: lá a tela nova existe e o certo é o da legado;
    aqui a tela corrigida é a legado. A validação parou, foi preciso levar a decisão ao testador sem precedente, e
    as oito partes ficaram registradas como "É A PRÓPRIA LEGADO", fora do vocabulário.
  - card 2674 r1, 2026-12-23, Matheus Nascimento — o caso inverso, e com o mesmo buraco: o card pede a aba na
    tela **.NET Core** (e descreve a legada como "não tem"), mas o dev entregou **na legada**. A triagem
    classificou NOVA sem ter onde dizer isso, e o relatório também não tem campo para "em que tela a entrega
    está": o cabeçalho tem só uma linha "Homolog", que eu tive de adaptar à mão. A ausência da aba na .NET Core
    chegou a ser gravada como falha e só caiu depois que o testador restringiu o escopo ("foque testar na versão
    do legado"), virando OBS-01 — meia leva de retrabalho. As duas ocorrências mostram o mesmo: falta vocabulário
    para **onde** a entrega está, não só para o que ela é.
- **Contradições:** nenhuma; a armadilha citada é vizinha, e a mudança precisa distingui-la, não removê-la.
- **Mudança proposta:** acrescentar ao passo 5 a correlação `É A PRÓPRIA LEGADO` — "a parte não é tela nova nem
  funcionalidade nova: é a própria tela legada sendo corrigida (card de back-end do legado, regressão da legado).
  Não há comparação possível, porque não há duas telas: o oráculo é só o card" — e, ao passo 6, a rota: card em que
  **todas** as partes são `É A PRÓPRIA LEGADO` valida aqui, classificado `LEGADO`, com o card como único oráculo,
  sem os padrões das telas novas e sem a `qa-responsividade`. Distinguir da armadilha: se existe tela nova no
  assunto e o certo é o comportamento da legado, continua `TROCA DE TELA`, para o qa-gcpro.

### CAND-008 — Falta no modelo de cadastro o cenário "o registro que já estava certo sobrevive a uma reedição que não toca no campo"

- **Estado:** CANDIDATO
- **Categoria:** MODELO
- **Escopo:** `modelos-de-teste/cadastro.md` (e a cópia equivalente no qa-gcpro).
- **Ocorrências:**
  - card 2955 r1, 2026-12-22, Matheus Nascimento — o cenário que mais provou a correção (CEN-03: abrir uma
    configuração que já tinha o CST `00`, mudar **só** a Natureza de Operação e salvar, conferindo que o `00`
    continua lá) é o único que exercita a rotina de alteração sem tocar no campo em questão — é ele que separa
    "o cadastro grava certo" de "a alteração não apaga o que já estava certo". Ele veio de uma regra do próprio card
    (RN-08); nenhum modelo o traz. O modelo tem "persistência reaberta", que é outra coisa: reabrir e conferir o que
    acabou de ser gravado.
- **Contradições:** nenhuma.
- **Mudança proposta:** no `cadastro.md`, um cenário ao lado da persistência: "**Reedição que não toca no campo** —
  abra um registro já gravado com o valor de interesse, altere **outro** campo qualquer e salve; reabra e confira
  que o valor de interesse continua como estava. Pega a rotina de alteração que reescreve o registro inteiro a
  partir do formulário e perde (ou zera) o que não foi mexido."

### CAND-009 — A sessão da legada cai no meio da leva e o print seguinte mostra a tela de login, sem erro: reconferir a sessão antes de cada leva e antes de salvar o print

- **Estado:** CANDIDATO
- **Categoria:** NAVEGADOR
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/references/navegador.md`, seções de login e de "Tropeços
  conhecidos"; vale para a legada, única com sessão curta.
- **Ocorrências:**
  - card 2674 r1, 2026-12-23, Matheus Nascimento — a sessão caiu **duas vezes** na mesma rodada, sempre depois de
    alguns minutos de navegação, e nas duas o teste em andamento se perdeu. Numa delas o print saiu com a tela de
    login no lugar da tela medida e foi salvo assim: o arquivo parecia bom (1920×1080, nome certo) e só não entrou
    no relatório porque eu o reabri. O `navegador.md` não fala em reentrar nem em reconferir a sessão, e em tela de
    cadastro longa — a aba IBS/CBS/IS tem 22 campos — cair no meio custa o preenchimento todo.
- **Contradições:** nenhuma. O CAND-001 (modal aberta faz o print mostrar a tela anterior) é o mesmo risco por
  outra causa: print que parece válido e mostra outra coisa. Se os dois forem promovidos, cabe uma regra só sobre
  conferir o que o print mostra antes de salvá-lo.
- **Mudança proposta:** no `navegador.md`, antes de cada leva na legada, uma verificação barata de sessão (ler um
  elemento que só existe logado, como `#linkConfiguracaoImpostoIndex`, e reentrar se não houver); e, na regra de
  captura, "antes de salvar o print, confirme que ele mostra a tela que o cenário descreve — sessão caída e modal
  aberta produzem arquivos com a aparência certa e o conteúdo errado".

### CAND-010 — O comentário de entrega do dev chega depois da triagem e muda o esperado: reler os comentários do card antes de encerrar

- **Estado:** CANDIDATO
- **Categoria:** CENÁRIOS
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/SKILL.md`, passo 1 do encerramento ("Pendências numa mensagem
  só") — e a nota do passo 3 da `qa-triagem-legado` que manda ler o comentário de entrega do dev junto dos
  critérios.
- **Ocorrências:**
  - card 3045 r1, 2026-12-24, Matheus Nascimento — na triagem o card veio com `totalCount: 0` comentários e os
    cenários foram escritos só a partir dos critérios de aceite. Às 13:29, com a rodada em andamento, o dev
    publicou a entrega (id 3415878) dizendo que o banco mudou de forma em relação ao CV-1: em vez de três colunas
    em `Producao_Etapa`, "os dados ficam numa tabela própria, `Producao_EtapaEsquadrias`, ligada 1 para 1 à
    etapa". O esperado do CEN-52 (banco), mandado ao testador no M4, apontava para a tabela errada, e o cenário
    **ficou NÃO VERIFICADO** — o único dos 62. O comentário também fechou o CEN-54 e confirmou o AC-01. A skill
    lê o card uma vez, na triagem, e não manda reler antes de encerrar; num card cuja entrega o dev ainda estava
    descrevendo, isso custou um cenário e mandou ao testador um passo a passo com o alvo errado.
- **Contradições:** nenhuma. A `qa-triagem-legado` já manda ler o comentário de entrega do dev, mas só no começo:
  o que falta é a releitura no fim.
- **Mudança proposta:** no passo 1 do encerramento da `qa-funcionalidade-nova`, antes de montar a mensagem de
  pendências: "releia os comentários do card (`wit_work_item`, comentários) e compare com os critérios que geraram
  os cenários. Comentário novo desde a triagem — entrega do dev, ajuste, resposta do gestor — pode mudar o
  esperado: registre a diferença no Histórico e corrija o cenário antes de encerrar. Comentário que chegou depois
  de o passo a passo ter ido ao testador exige avisá-lo do que mudou."

### CAND-011 — Filtro de combo "provado" com um só registro do lado filtrado: o cenário passa com filtro e sem, e o passo a passo não pede a segunda massa

- **Estado:** CANDIDATO
- **Categoria:** EXECUÇÃO
- **Escopo:** "Leitura honesta" do passo 3 da `qa-funcionalidade-nova` (o parágrafo "Ausência", que já manda provar
  que o instrumento mede) e o bloco de seis campos do passo a passo.
- **Ocorrências:**
  - card 3045 r1, 2026-12-24, Matheus Nascimento — o CEN-44 conferia se o combo da aba lista só o que pertence ao
    grupo econômico da unidade. A base de teste tinha **um** registro do lado filtrado: o combo listando aquele
    item é o mesmo resultado com filtro e sem filtro nenhum, e o cenário foi dado CONFORME pelo relato do testador
    sem que nada separasse as duas hipóteses. Só apareceu na hora de escrever o resultado. É o mesmo risco que a
    regra da "Ausência" já cobre para vazio e zero, pelo avesso: aqui o instrumento não mostra que **exclui**.
- **Contradições:** nenhuma. Aproxima-se do CAND-005 (medição atraída pelo exemplo do modelo) só no efeito:
  resultado com aparência de verificado.
- **Mudança proposta:** na "Leitura honesta", ao lado de "Ausência": "**Filtro:** antes de dar por verificado um
  filtro (combo, grid, permissão), confira que existe na base pelo menos um registro que o filtro **deve excluir**.
  Sem ele, o teste passa com filtro e sem filtro, e não prova nada: o cenário fica NÃO VERIFICADO, com 'falta massa
  do lado excluído' no motivo, ou o passo a passo pede ao testador que crie o registro excluído antes de olhar o
  combo."
