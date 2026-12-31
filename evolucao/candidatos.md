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
| Regra de QA (skill ou modelo) | 3 rodadas independentes (cards diferentes). Com mais de um testador usando o repositório, de pelo menos 2 testadores; enquanto só um usar, o OK explícito dele na manutenção, item a item, faz as vezes do segundo *(Matheus Nascimento, 2026-12-30)* |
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

Última auditoria: 2026-12-30 (Matheus Nascimento: promovidas CAND-019, CAND-021 e CAND-025; CAND-004 descartada,
coberta pela C63 do `navegador.md`; CAND-010 com a 2ª ocorrência; critério de promoção ajustado para um testador só;
reforçados o C14 do modelo de cadastro e a regra de máscara do modelo de catálogo; terreno novo do `<fieldset
disabled>`. Ativos que seguem CANDIDATO: 007, 008, 010, 011, 012, 013, 014, 015, 018, 022, 023, 024).

### CAND-001 — Modal aberta bloqueia a navegação e os prints da leva seguinte mostram a tela anterior, sem erro: fechar e confirmar o fechamento antes de sair da tela

- **Estado:** PROMOVIDO em 2026-12-28 (fundida com a CAND-009 e a CAND-016 em `qa-funcionalidade-nova/references/navegador.md`, "Prove que a ação aconteceu antes de ler o resultado")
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

- **Estado:** DESCARTADO em 2026-12-28 — virou terreno do GCPro em `aprendizados.md` (fato do ambiente, não regra de QA). Confirmado uma 3ª vez na manutenção de 28/12: a busca por `ParametrosUnidadeNegocioEsquadrias` voltou vazia e a árvore de arquivos resolveu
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

- **Estado:** PROMOVIDO em 2026-12-28 (`scripts/gerar_pagina_dev.py` grava documento HTML completo, com `claude:search`)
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

- **Estado:** DESCARTADO em 2026-12-30 — já coberta pela C63 do `navegador.md` ("Navegador em uso: descubra de quem é antes de perguntar", herdada do qa-gcpro). Na 2674 r2 o mesmo caso se resolveu seguindo a C63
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

- **Estado:** PROMOVIDO em 2026-12-28 (`assets/modelo-relatorio.md`, IDs de exemplo agora CEN-NN; `scripts/conferir_relatorio.py` avisa medição dentro de `<!-- -->`)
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

- **Estado:** PROMOVIDO em 2026-12-28 (`qa-funcionalidade-nova/references/navegador.md`, "Evidência efêmera se captura no instante", ampliada para o campo assíncrono e a requisição de rede)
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
  - card 3045 r2, 2026-12-27, Matheus Nascimento — o mesmo erro do outro lado: o **print** do aviso saiu vazio.
    Tirei-o com `waitForSelector` mais uma espera fixa de 800 ms, e o toast já tinha sumido. Só esperando a
    condição (`waitForFunction`) e fotografando **sem** espera adicional a mensagem apareceu. Custou refazer o
    teste e quase deixou a prova da correção da r1 FAL-01 sem evidência. A regra proposta precisa valer também
    para o print, não só para a leitura.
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

- **Estado:** PROMOVIDO em 2026-12-28 (fundida na CAND-001 — mesma regra do `navegador.md`)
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
  - card 2674 r2, 2026-12-29, Matheus Nascimento — o dev publicou uma entrega nova (id 3422617) com a rodada em
    andamento: o cálculo da nota passou a somar o IBS/CBS ao total e entrou uma trava para cinco CSTs. Os esperados
    do CEN-104 e do CEN-105 foram reescritos antes de executar, o CEN-106 ficou sem objeto (o CST 620 deixou de
    ser cadastrável) e entraram 12 cenários novos. Desta vez a entrega foi achada porque a rodada foi retomada
    relendo o card; nada no encerramento mandava. *(somada na auditoria de 2026-12-30, lendo a coluna "Previsões
    erradas" das métricas)*
  - card 2674 r3, 2026-12-31, Matheus Nascimento — o passo a passo M2 (notas da FRAN PLUS, transmitem à SEFAZ) foi ao
    testador com o esperado do comentário do dev de 12:55 no card irmão 2072 ("Simples e MEI: a nota sai sem
    IBS/CBS"). O PR 794, vinculado aos cards 2072 e 2674, entrou na homolog quase ao mesmo tempo e inverteu a regra
    (Simples marcado passa a levar o IBS/CBS sem somar). Quem avisou foi o testador ("Houve um ajuste de regra"); a
    releitura dos **PRs vinculados** achou o plano novo e o M2 foi reenviado antes de qualquer nota emitida. A fonte
    da mudança não foi comentário do card, e sim o PR e o plano versionado nele.
- **Contradições:** nenhuma. A `qa-triagem-legado` já manda ler o comentário de entrega do dev, mas só no começo:
  o que falta é a releitura no fim.
- **Mudança proposta:** no passo 1 do encerramento da `qa-funcionalidade-nova`, antes de montar a mensagem de
  pendências: "releia os comentários do card (`wit_work_item`, comentários) e compare com os critérios que geraram
  os cenários. Comentário novo desde a triagem — entrega do dev, ajuste, resposta do gestor — pode mudar o
  esperado: registre a diferença no Histórico e corrija o cenário antes de encerrar. Comentário que chegou depois
  de o passo a passo ter ido ao testador exige avisá-lo do que mudou." *(estendida em 2026-12-31, card 2674 r3: reler
  também os PRs vinculados ao card e aos cards irmãos — `repo_pull_request` com `includeWorkItemRefs` — e fazer essa
  releitura também **antes de mandar um passo a passo que grava ou transmite**, não só no encerramento)*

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

### CAND-012 — Massa compartilhada entre cards da mesma entrega esconde a trava que se quer medir: criar o registro só do teste antes de medir uma trava de exclusão

- **Estado:** CANDIDATO
- **Categoria:** EXECUÇÃO
- **Escopo:** "Leitura honesta" do passo 3 da `qa-funcionalidade-nova` e a regra "Ação destrutiva … só num registro
  criado para o teste" do mesmo passo.
- **Ocorrências:**
  - card 3043 r2, 2026-12-27, Matheus Nascimento — o CEN-30 media "Existe uma matéria-prima vinculada a este
    banho, verifique." ao excluir o "QA BANHO 3043". Veio outra mensagem: "Existe uma etapa vinculada a este
    banho, verifique." A massa do card 3045, da mesma entrega, tinha ligado uma etapa àquele banho, e a trava da
    etapa dispara antes. A mensagem esperada **existe** e funciona — o teste é que não a alcançava. Isolei criando
    o "QA BANHO 3043 R2", apontando a cor da matéria-prima para ele, medindo e devolvendo a cor. Custou uma leva
    inteira, e um relatório apressado teria registrado FAL numa trava que está certa.
  - card 3043 r2, 2026-12-27, Matheus Nascimento — o mesmo na Linha, pelo avesso: a trava da matéria-prima da "QA
    LINHA 3043" dispara antes das três do CV-7, e as três só puderam ser medidas numa linha livre, ligando e
    desligando um vínculo de cada vez.
- **Contradições:** nenhuma. A regra de ação destrutiva já manda usar registro criado para o teste; o que falta é
  dizer que **um registro de teste de outro card não é registro só seu**, e que travas em cadeia escondem umas às
  outras.
- **Mudança proposta:** na "Leitura honesta": "**Travas em cadeia:** quando o esperado é uma mensagem de trava,
  o registro tem de ter **só** o vínculo que se quer medir. Vínculo de outro card da mesma entrega conta como
  vínculo: a primeira trava dispara e esconde as outras. Crie o registro do teste, ligue um vínculo de cada vez e
  desfaça antes do seguinte — e nunca desfaça vínculo da massa de outro card para medir o seu."

### CAND-013 — Bloco de evidência montado em lote a partir do texto do cenário afirma o que o print não mostra: a legenda sai da imagem, não do relatório

- **Estado:** CANDIDATO
- **Categoria:** ENTREGA
- **Escopo:** passo 5 do encerramento da `qa-funcionalidade-nova` ("Prints certos") e a seção "Escrita do
  relatório" (o texto alternativo depois de "—").
- **Ocorrências:**
  - card 3043 r2, 2026-12-27, Matheus Nascimento — os 37 blocos de Evidências foram montados por um script, a
    partir do texto de cada cenário, sem reabrir as imagens. A legenda do P05 ficou "a aba ESQUADRIAS com os
    valores digitados, entre eles a margem no teto da máscara", e o print tinha os campos de mm com "9999" e a
    "Margem própria (%)" **vazia** — era o print citado como evidência da CONF-01, o único item a confirmar da
    rodada. Só o passo 5 pegou, no fim do encerramento; precisei voltar à homolog para capturar o P44.
- **Contradições:** nenhuma. O passo 5 já existe e funcionou — o candidato é sobre não criar o erro antes.
- **Mudança proposta:** no passo 5, acrescentar: "a conferência vale **em dobro** para print cuja legenda foi
  escrita sem a imagem aberta (bloco montado em lote, por script)". E na "Escrita do relatório": "o texto depois
  de '—' descreve **o que se vê na imagem**, não o que o cenário mediu; se a frase precisar de algo que o print
  não mostra, o print está errado ou falta um."

### CAND-014 — Falta nos modelos o cenário de duas sessões gravando ao mesmo tempo: o T13 só cobre o duplo clique, que a tela resolve desabilitando o botão

- **Estado:** CANDIDATO
- **Categoria:** MODELO
- **Escopo:** `modelos-de-teste/transversal-telas-novas.md`, ao lado do T13 (duplo clique em gravar).
- **Ocorrências:**
  - card 3043 r2, 2026-12-27, Matheus Nascimento — a r1 tinha reprovado o card pelo T13, e o dev corrigiu
    desabilitando o botão "SALVAR". A correção resolve o duplo clique, mas é **da tela**: nada ali prova que a
    unicidade do nome existe no servidor, que era o segundo ajuste pedido (`c01b`) e o que de fato impede o dado
    duplicado. O único cenário que separou as duas coisas foi o CEN-39, escrito na hora: duas abas do navegador
    salvando o mesmo nome em paralelo — uma gravou, a outra recebeu a mensagem pelo retorno do POST. Nenhum modelo
    pede esse cenário.
- **Contradições:** nenhuma. Complementa o T13 em vez de substituí-lo: o T13 continua medindo o que o usuário faz
  sem querer; este mede se a regra existe onde ela vale.
- **Mudança proposta:** acrescentar ao transversal, depois do T13: "**T13b — duas sessões gravando o mesmo
  registro.** Onde a tela proíbe duplicata (nome, código, chave), abra a mesma tela em duas abas, preencha o mesmo
  valor nas duas e dispare o salvamento junto. Esperado: um grava e o outro recebe a mensagem de duplicidade da
  própria tela, com um registro só na lista. Se as duas gravarem, a validação está só no navegador. Vale sempre
  que o T13 tiver apontado algo, porque a correção do T13 costuma ser de tela."

### CAND-015 — A massa que o passo a passo criou em outra tela não sobrevive ao reteste, e a skill não manda registrá-la no catálogo: anotar no catálogo a massa que a rodada seguinte vai precisar

- **Estado:** CANDIDATO
- **Categoria:** ENTREGA
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/SKILL.md`, encerramento passo 6 (catálogo da funcionalidade) e
  o passo do passo a passo; `assets/modelo-catalogo-funcionalidade.md`, seção "Massa útil".
- **Ocorrências:**
  - card 3045 r2, 2026-12-27, Matheus Nascimento — a "QA REFERENCIA 3045" que o testador criou na r1, pelo passo a
    passo M5, não estava mais na base no reteste (busca com "Todos" nos dois filtros: "Nenhum registro
    encontrado"). Sem ela, o CEN-33, o CEN-49 e o CEN-50 não tinham como ser medidos, e os três voltaram para o
    passo a passo. Para seguir foi preciso criar do zero uma categoria (o campo "Categoria" da referência é
    obrigatório e a base não tinha nenhuma), a referência, a ficha técnica e o vínculo da etapa — boa parte da
    rodada. O catálogo da funcionalidade citava a referência da r1 como massa, mas sem dizer que ela some nem
    como refazê-la.
- **Contradições:** nenhuma. O CAND-012 é vizinho mas trata de outra coisa: lá, criar o registro só do teste para
  a trava não medir a massa de outro uso; aqui, **registrar** a massa criada para que a rodada seguinte a
  encontre ou saiba refazê-la.
- **Mudança proposta:** no encerramento, item 6, acrescentar: "Massa criada em **outra** tela para destravar um
  cenário (referência, pedido, nota, catálogo) vai para a 'Massa útil' do catálogo com o id, a tela, como foi
  criada e os campos obrigatórios que ela exigiu — e com a decisão de mantê-la ou não na base. Massa que o passo a
  passo pediu ao testador conta igual: ela não é do agente e some sem aviso." E, no modelo de catálogo, deixar a
  "Massa útil" com as colunas id · tela · como refazer · fica na base?

### CAND-016 — Os botões da confirmação variam por tela e o `navegador.md` fixa "CANCELAR"/"OK": clicar no botão errado não confirma nada e o teste passa como se a ação tivesse sido feita

- **Estado:** PROMOVIDO em 2026-12-28 (fundida na CAND-001 — mesma regra do `navegador.md`)
- **Categoria:** NAVEGADOR
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/references/navegador.md`, "Tropeços conhecidos" e o trecho da
  confirmação (e a cópia equivalente no qa-gcpro).
- **Ocorrências:**
  - card 3045 r2, 2026-12-27, Matheus Nascimento — o `navegador.md` diz que a confirmação da homolog tem
    "CANCELAR"/"OK". A confirmação de exclusão de PCP > Produção > Etapa tem **"CANCELAR"/"EXCLUIR"**. O clique
    procurando "OK" não achou botão nenhum, a confirmação ficou aberta e nada foi confirmado — o teste da trava de
    exclusão precisou ser refeito. O risco é maior que o custo: um clique que não confirma, seguido da leitura "a
    etapa continua na grid", é indistinguível de uma trava funcionando. Nesta rodada havia três travas a medir e o
    resultado passaria por bom.
- **Contradições:** nenhuma.
- **Mudança proposta:** no `navegador.md`, trocar o texto fixo por: "A confirmação tem **dois** botões, e o rótulo
  do que confirma **muda por tela** ('OK', 'EXCLUIR', 'CONFIRMAR', 'SIM'). Nunca procure um rótulo fixo: leia os
  botões do diálogo aberto, clique no que **não** é o de cancelar e **confirme que o diálogo fechou** antes de ler
  o resultado. Diálogo ainda aberto depois do clique significa que nada foi confirmado — e a tela inalterada não
  prova trava nenhuma."

### CAND-017 — O `gerar_relatorio_dev.py` escreve "Card aprovado, não há nada a ajustar" sempre que a contagem de itens é zero, mesmo com Resultado INCONCLUSIVO

- **Estado:** PROMOVIDO em 2026-12-28 (`scripts/gerar_relatorio_dev.py` lê o Resultado do cabeçalho: INCONCLUSIVO não diz "aprovado", NÃO CONFORME sem item recusa gerar)
- **Categoria:** ENTREGA
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/scripts/gerar_relatorio_dev.py` (e a cópia equivalente no
  qa-gcpro), o trecho que monta o texto quando não há FAL, CONF pendente, PAD, OBS nem item de responsividade.
- **Ocorrências:**
  - card 3044 r1, 2026-12-27, Matheus Nascimento — a rodada fechou **INCONCLUSIVO** com 8 de 44 cenários não
    verificados, e o script gerou um `relatorio-dev.md` de duas linhas: "Card aprovado, não há nada a ajustar. Os
    cenários do card e a responsividade não apontaram mais nada." O relatório teve de ser reescrito à mão. O risco
    não é o retrabalho: é o dev ler "aprovado" num card cuja persistência em banco, isolamento entre unidades e
    idempotência do script ninguém tinha medido. Zero item encontrado e zero cenário pendente são estados
    diferentes, e o script trata os dois igual.
- **Contradições:** nenhuma. O aviso que o script imprime no terminal ("Revise o relatorio-dev.md… e, na última
  frase, o que ficou fora do teste") reconhece o problema, mas o arquivo gravado já afirma o contrário, e é o
  arquivo que vira comentário do card.
- **Mudança proposta:** o script lê o Resultado declarado no cabeçalho. Com `CONFORME`, mantém o texto de
  aprovação. Com `INCONCLUSIVO`, abre com "Nada a ajustar nos cenários verificados — **a rodada não fecha como
  aprovada**: N de M cenários não puderam ser verificados", seguido da lista dos NÃO VERIFICADO com o motivo que
  está na coluna Homolog. Com `NÃO CONFORME` e zero item, recusar-se a gravar e dizer que os números e o Resultado
  não batem.

### CAND-018 — "NÃO VERIFICADO" declarado sem esgotar o instrumento: o combo de uma tela e o seletor de sessão mostram rótulos diferentes para as mesmas unidades, e a leitura apressada condena um cenário testável

- **Estado:** CANDIDATO
- **Categoria:** NAVEGADOR
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/SKILL.md`, "Leitura honesta", o parágrafo do NÃO VERIFICADO;
  e `references/navegador.md`, "Tropeços conhecidos".
- **Ocorrências:**
  - card 3044 r1, 2026-12-27, Matheus Nascimento — o CT-21 (os valores de uma unidade não vazam para outra) foi
    declarado impossível de medir, "porque nenhum login alcança duas unidades". Era falso. O seletor de unidade da
    barra lateral mostra as **siglas** (LOJA, FÁBRICA, BIJU) e o combo da própria tela mostra as **razões sociais**
    (L A MASO ME, METALVALE, FERNANDA AOUDE): as duas listas foram lidas como conjuntos diferentes de unidades. O
    `admin1` sempre bastou. Pior: o cenário nem precisava de duas unidades do segmento — precisava de uma dentro e
    uma fora, que o `admin1` tinha desde o começo. Três cenários (CEN-27, CEN-28, CEN-29) ficaram NÃO VERIFICADO
    por isso, a rodada fechou INCONCLUSIVO e só foi reaberta porque o testador perguntou "mas você precisa de duas
    unidades com Esquadrias, é isso?".
- **Contradições:** nenhuma. A regra "antes de um 'vazio' ou 'zero' virar falha, prove que o instrumento mede" já
  existe para a **falha**; falta a simétrica para o **NÃO VERIFICADO**, que hoje sai sem prova nenhuma.
- **Mudança proposta:** em "Leitura honesta", acrescentar: "`NÃO VERIFICADO` por falta de massa ou de acesso exige
  a mesma prova que uma falha: diga **qual lista você leu e onde**, e confira que a coisa que falta não está ali
  com outro rótulo. Dois lugares do GCPro nomeiam a mesma entidade de jeitos diferentes — o seletor de sessão usa
  a sigla ou o nome fantasia, o combo da tela usa a razão social. Antes de condenar o cenário, releia o enunciado:
  o que ele pede costuma ser menos do que você supôs."

### CAND-019 — A montagem dos cenários não levanta o terreno antes: o "ok" do dev sobre a base vira premissa, e a consulta sai antes da estrutura da tabela

- **Estado:** PROMOVIDO em 2026-12-30 (`qa-funcionalidade-nova/references/montar-cenarios.md`, "Pré-condições e massa")
- **Categoria:** MONTAGEM
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/references/montar-cenarios.md` e o passo 2 da SKILL.md.
- **Ocorrências:**
  - card 3041 r1, 2026-12-21, Matheus Nascimento — a massa que o dev indicou no comentário de entrega estava fora
    do alcance do login do QA. O esperado foi escrito a partir do relato dele, e o cenário teve de ser remontado
    com outra massa. *(somada na auditoria de 2026-12-28, lendo a coluna "Previsões erradas" das métricas)*
  - card 2955 r1, 2026-12-22, Matheus Nascimento — supus que o CT-01 do card bastasse como roteiro; a tela exige
    mais quatro campos na aba IPI/PIS/COFINS, que nenhum passo previa. O roteiro do card não é o terreno da tela.
    *(somada na auditoria de 2026-12-28)*
  - card 3044 r1, 2026-12-27, Matheus Nascimento — duas previsões erradas com a mesma raiz. (a) O dev declarou o
    CT-20 "ok" no comentário de entrega; ao medir, as quatro grades da unidade (e-mail de NF-e, autorizados de
    XML) estavam **vazias**, e a série de nota fiscal exigia uma cadeia de três cadastros que a base não tinha.
    O "ok" do dev descrevia a base **dele**, não a da homolog, e isso não foi conferido antes de escrever o
    esperado. (b) As consultas do passo a passo M8 foram escritas com `WHERE IdUnidadeNegocio = 149` numa tabela
    cuja chave é `IdParametroUnidadeNegocio` — a consulta de estrutura (`INFORMATION_SCHEMA.COLUMNS`) existia no
    mesmo arquivo, mas **depois** das consultas de dado. Custou uma segunda ida ao testador no meio da rodada.
- **Contradições:** nenhuma. Vizinho do CAND-012 e do CAND-015, que tratam de criar e de registrar massa; aqui o
  ponto é **olhar** o terreno antes de escrever o esperado que depende dele.
- **Mudança proposta:** no `montar-cenarios.md`, acrescentar um passo antes de escrever os esperados: "Cenário cujo
  esperado depende do estado da base (grade que já tem linha, registro que já existe, cadastro de apoio) não sai
  sem antes olhar esse estado na homolog, nem que seja abrindo a tela. Relato do dev sobre o que está na base é
  contexto, não evidência: a base dele não é a da homolog. Em consulta ao banco, a de **estrutura** vem sempre
  antes da de **dado** — nome de coluna suposto é a forma mais barata de gastar uma ida ao testador."

### CAND-020 — Máscara suposta a partir do campo vizinho, do bloco ou do catálogo: a leitura erra e a restauração da base grava valor errado

- **Estado:** PROMOVIDO em 2026-12-28 (`qa-funcionalidade-nova/references/navegador.md`, "A máscara é de cada
  campo, e se mede nele"; e `assets/modelo-catalogo-funcionalidade.md`, "Regras confirmadas")
- **Categoria:** NAVEGADOR
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/references/navegador.md`, "Tropeços conhecidos";
  `assets/modelo-catalogo-funcionalidade.md`, seção "Regras confirmadas".
- **Nasceu na auditoria** de 2026-12-28, da coluna "Previsões erradas" de `evolucao/metricas.md`: quatro rodadas em
  três cards diferentes erraram a mesma premissa, sem que nenhuma virasse candidato na hora.
- **Ocorrências:**
  - card 3042 r1, 2026-12-21, Matheus Nascimento — supus máscara decimal em "peso" e "tamanho da barra"; são
    campos livres, e a conversão que parecia errada estava certa. O CONF quase nasceu de uma premissa.
  - card 3043 r1, 2026-12-23, Matheus Nascimento — supus que "22,5" ficasse "22,5" no campo de margem; a máscara de
    percentual move a vírgula ("2250" fica "22,50"). Conferido depois numa tela nova já aceita: é padrão da casa.
  - card 3043 r2, 2026-12-27, Matheus Nascimento — **pelo próprio catálogo da funcionalidade**, esperei que os três
    campos de mm usassem a máscara de percentual; não usam. A r1 tinha medido certo e o texto do catálogo
    generalizou a máscara da margem para os campos de medida. Catálogo errado é mais perigoso que a ausência dele,
    porque o reteste confia nele.
  - card 3044 r1, 2026-12-28, Matheus Nascimento — **risco à base materializado**: ao restaurar a "Folga padrão
    (mm)" da REPUBLICA, digitei "500" esperando "5,00"; o campo gravou "500,00", e "777" virou "777,00". A base de
    homologação ficou com valor errado até a conferência campo a campo. É o mesmo comportamento do 3043 r2, que não
    tinha sido trazido para o catálogo desta tela.
  - card 3045 r3, 2026-12-28, Matheus Nascimento — **ocorrência depois da promoção, no mesmo dia**: o catálogo
    dizia "o peso formata sozinho (225 → 2,25)" e previ máscara da direita para a esquerda em qualquer tamanho.
    Medido: com 1–2 dígitos o valor fica inteiro ("12" = 12%, "50" = 50%, comprovado pelo medidor da soma) e só
    com 3 ou mais a máscara age. A regra promovida existia e não impediu o erro — porque ela manda medir a máscara
    **no campo**, e o que enganou foi a frase do catálogo, que descreve a máscara sem dizer a partir de quantos
    dígitos ela age. Sinal para a auditoria seguinte: talvez falte ao modelo de catálogo exigir **a faixa** em que
    a máscara atua, não só que ela existe.
- **Contradições:** nenhuma. A regra "campo digitado tecla por tecla" (decisão do time) trata de **como** digitar;
  esta trata de **o que o campo faz** com o que foi digitado.
- **Mudança proposta:** aplicada — ver Estado.

### CAND-021 — O `gerar_relatorio_dev.py` conta cenários e pontos do checklist de um jeito que o `conferir_relatorio.py` não confirma, e o retorno ao dev sai errado

- **Estado:** PROMOVIDO em 2026-12-30 (`scripts/gerar_relatorio_dev.py`: status pela última célula; "O que foi corrigido" do `checklist-dev.json` anterior; e `references/reteste.md`)
- **Categoria:** SCRIPT
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/scripts/gerar_relatorio_dev.py`, a contagem de cenários não
  verificados (linha 345) e o bloco "O que foi corrigido".
- **Ocorrências:**
  - card 3045 r3, 2026-12-28, Matheus Nascimento — dois erros na mesma geração. **(a)** o filtro
    `^\| (CEN-\d+) \|.*\| NÃO VERIFICADO \|` casa com qualquer célula da linha, e as tabelas de reteste têm a
    coluna "Antes": contou 4 cenários não verificados quando eram 2, incluindo o CEN-52 e o CEN-69, que vinham
    NÃO VERIFICADO da r2 e fecharam CONFORME nesta rodada. O `conferir_relatorio.py`, que lê a última coluna,
    dizia 67 de 69 na mesma hora. **(b)** o bloco "O que foi corrigido" conta **itens do relatório**, não pontos
    do checklist que foi entregue ao dev: saiu "rodada r2, 1 ponto" quando o checklist de 27/12 tinha dois
    (`c01a` e `c01b`), e o `c01a` **não foi feito**. Publicado como veio, o comentário diria ao dev que ele
    cumpriu os dois. Os dois foram corrigidos à mão, e o retorno teve de ser reescrito inteiro.
  - card 2674 r2, 2026-12-30, Matheus Nascimento — reteste NÃO CONFORME com checklist de 11 pontos na r1: o
    rascunho saiu direto em "Falhas", **sem** o "O que foi corrigido" que o `reteste.md` manda pôr logo depois do
    "@" — o script só monta essa parte no card aprovado. Os 11 pontos foram escritos à mão. *(somada na manutenção
    de 2026-12-30)*
- **Contradições:** nenhuma. É vizinho da CAND-017 (promovida em 2026-12-28), que fez o script recusar "card
  aprovado" com resultado inconclusivo — e que funcionou nesta rodada. O defeito aqui é de contagem, não de
  veredito.
- **Mudança proposta:** ler o status do cenário na **última** célula da linha, como o `conferir_relatorio.py` faz
  (`\| ([^|]+) \|\s*$`), em vez de procurar o texto em qualquer posição; e montar o "O que foi corrigido" a
  partir do `checklist-dev.json` da rodada anterior, um ☑/☐ por ponto, deixando em ☐ o que o relatório não
  confirma — nunca em ☑ por omissão.

### CAND-022 — O `conferir_relatorio.py` não aceita `FORA DO ESCOPO` como status de cenário, mas o da responsividade aceita: a decisão do testador obriga a apagar linhas da tabela

- **Estado:** CANDIDATO
- **Categoria:** CLASSIFICAÇÃO
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/scripts/conferir_relatorio.py` (`STATUS_CENARIO`, linha 32) e
  `SKILL.md`, passo 4 ("Status de cada cenário").
- **Ocorrências:**
  - card 3045 r3, 2026-12-28, Matheus Nascimento — a rodada fechou 0 falhas com dois cenários NÃO VERIFICADO
    (CEN-50, inalcançável por desenho; CEN-53, sem massa na base). O testador decidiu, no encerramento, pôr os
    dois fora do escopo e encerrar CONFORME. O `conferir_relatorio.py` só aceita seis status, e `FORA DO ESCOPO`
    não é um deles, enquanto o `conferir_responsividade.py` o aceita no checklist. A saída foi **tirar as duas
    linhas das tabelas de cenários** e abrir uma seção "Fora do escopo desta rodada" com o motivo e o que seria
    preciso para medi-los. Funcionou, mas apagar linha de tabela é o jeito mais fácil de informação sumir sem
    ninguém notar — e a decisão do testador fica guardada em prosa, não no status, de modo que o reteste seguinte
    não a encontra olhando a tabela.
- **Contradições:** nenhuma. As métricas já registram "tirados do escopo pelo testador" em texto livre desde o
  3041 r1, o que mostra que a situação é recorrente e hoje não tem onde morar no relatório.
- **Mudança proposta:** aceitar `FORA DO ESCOPO` nos dois conferidores, exigindo o motivo na coluna Homolog (como
  já se exige do NÃO VERIFICADO) e contando o cenário como verificado para efeito de resultado; e dizer no passo 4
  da skill que só o testador põe um cenário nesse status, com a decisão no Histórico.

### CAND-023 — Esperado tirado de um critério ambíguo do card passa como CONFORME: a ambiguidade deveria virar pergunta ao testador na montagem dos cenários

- **Estado:** CANDIDATO
- **Categoria:** CENÁRIOS
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/references/montar-cenarios.md` (como escrever o Esperado) e
  `SKILL.md`, passo 2.
- **Ocorrências:**
  - card 2674 r2, 2026-12-28, Matheus Nascimento — o RF-16 e o CA-09 dizem "exibir Código Situação Tributária e
    Classificação Tributária quando a configuração for de reforma", sem dizer se é no lugar das colunas antigas ou
    além delas. Os CEN-50 (legada) e CEN-98 (.NET Core) foram escritos com o esperado colado nessa letra e passaram
    CONFORMES. Só quando o testador olhou a tela apareceu a regra de negócio ("as duas tributações convivem; o
    detalhe tem de mostrar as duas tabelas"), e os dois cenários viraram a **FAL-05 (MÉDIA)** — a falha principal da
    rodada. Sem o olhar do testador, o card teria sido aprovado com o defeito.
- **Contradições:** nenhuma. A skill já diz "sem fonte, o esperado é pergunta"; aqui havia fonte, mas ela admitia
  dois desfechos.
- **Mudança proposta:** na montagem, quando o critério do card admitir mais de um desfecho ("exibir X" sem dizer
  se substitui ou acrescenta, "e afins", "quando necessário"), o Esperado não escolhe um: o cenário entra na lista
  curta marcado "ambíguo — qual dos dois?" e a pergunta vai ao testador junto com a tabela dos testes que gravam.
  Até a resposta, o cenário não fecha CONFORME.

### CAND-024 — O `checklist-dev.json` não diz de onde vem cada item, e no reteste um pedido do QA sem fonte no card vira falso achado

- **Estado:** CANDIDATO
- **Categoria:** ENTREGA
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/references/entrega-dev.md` (passo 3, formato do checklist) e
  `references/reteste.md` (como conferir os pontos da rodada anterior).
- **Ocorrências:**
  - card 2674 r2, 2026-12-28, Matheus Nascimento — o checklist da r1 (item c02a) pediu o select fechado nos **três**
    campos de unidade tributável, quando o RF-22 do card só cobre o do IS. No reteste, os de IBS e CBS continuavam
    texto livre, e isso apareceu como "não corrigido" — foi preciso reler o card para desfazer, e o item terminou
    como CONF-09 aceito. Custou uma leva de leitura e quase reprovou o card por algo que o card não pede.
- **Contradições:** nenhuma.
- **Mudança proposta:** cada ajuste do `checklist-dev.json` leva a fonte — `["c02a", "ajuste", "card RF-22"]`,
  `"modelo"`, `"padrão"` ou `"sugestão do QA"` —, e o relatório do dev separa o que faz o card voltar do que é
  recomendação. No reteste, ponto com fonte "sugestão do QA" que não foi feito não vira falha.

### CAND-025 — O `gerar_relatorio_dev.py` perde o print quando o texto alternativo tem `\|` e não avisa: a falha vai ao dev com imagem quebrada

- **Estado:** PROMOVIDO em 2026-12-30 (`scripts/gerar_relatorio_dev.py`: `\|` é texto dentro de célula e do texto alternativo; aviso de print citado fora de `anexos-dev/`)
- **Categoria:** SCRIPT
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/scripts/gerar_relatorio_dev.py` (leitura das imagens dos
  itens).
- **Ocorrências:**
  - card 2674 r2, 2026-12-30, Matheus Nascimento — o P44 da FAL-05 estava numa célula de tabela com o texto
    alternativo `"Código Situação Tributária \| Classificação Tributária"` (a barra escapada que a skill manda
    usar dentro de tabela). O script cortou a imagem no `\|`, escreveu no `relatorio-dev.md` um "![P44 …" sem fim e
    **não copiou o print para `anexos-dev/`**, sem aviso. Só se notou lendo o rascunho; o print da principal falha
    da rodada teria ido ao dev quebrado. Corrigido à mão (trocando `\|` por "/" no texto alternativo).
- **Contradições:** a própria skill pede `\|` dentro de célula de tabela ("Escrita do relatório").
- **Mudança proposta:** o script reconhece `\|` dentro do texto alternativo (casar até `](prints/`), e avisa quando
  um print citado num item não foi parar em `anexos-dev/`.
