# Decisões gerais — funcionalidades novas do GCPro

Compartilhado pelo time. Vale para toda validação deste repositório. Cada item traz a fonte:
`(card NNNN rN, AAAA-MM-DD, testador)`. Se duas pessoas editarem ao mesmo tempo, mantenha o conteúdo das duas e
junte.

## Avisos para um testador

Recado de um testador para outro. As skills leem esta seção no início de toda validação: havendo aviso para quem
está validando, mostre-o antes de qualquer outra ação e, depois que ele ler, apague o aviso (commit próprio). Seção
sem aviso fica só com esta explicação.

## Decisões herdadas do qa-gcpro

As "Decisões do time" de `padroes-legado/_geral.md` do **qa-gcpro** valem aqui para tudo o que é das telas novas —
layout livre e defeito visual como observação; teste pelo olhar do usuário; campo digitado tecla por tecla;
responsividade só na homolog; moeda numa linha; botões e categorias no celular; menu lateral; texto que só conta se
mudar o sentido; unidade de negócio pelo nome curto; ordem das listas livre; melhoria com critério; sair sem salvar
sem confirmação; maiúsculas só na exibição; filtros sempre visíveis e "Total: N registro(s)"; paginação; data
impossível no "Buscar"; relatório vazio com cabeçalho e aviso; impressões no modelo das telas novas; desvio de
formato que se repete vai para o #2078. As que comparam com a legado não se aplicam aqui: nas funcionalidades novas
não há comparação de tela com a legado.

Elas ficam só lá, para não haver duas versões: leia o arquivo de lá a cada validação (as skills dizem quando). Uma
decisão daqui que contradiga uma de lá: avise o testador — quem decide é ele, e a decisão fica registrada aqui, com
a fonte e a citação da regra de lá que ela substitui para as funcionalidades novas.

## Decisões do time

O que conta e o que não conta, só para as funcionalidades novas. Decisão nova entra aqui com data e quem decidiu, e
passa a valer para todo mundo. Antes de gravar, procure regra igual ou contrária aqui, nas skills e no `_geral.md`
do qa-gcpro.

- **Toda funcionalidade nova começa pela triagem de correlação com a legado.** Antes de testar, a
  `qa-triagem-legado` divide o card em partes e verifica se cada uma tem correlação com a legado; o card é PARIDADE
  (vai para o qa-gcpro), MISTA ou NOVA. Pode haver correlação ou não — as duas são normais. Correlação sem evidência
  fica "A CONFIRMAR". *(marcelojacint, 2026-12-10, criação do repositório)*
- **Aqui não há comparação de tela com a legado — só se há correlação.** A legado serve apenas para a triagem dizer
  se existe correlação. A parte que é troca de tela da legado é comparação de tela e vai para a `qa-paridade-legado`,
  no qa-gcpro, que já é a skill apropriada; a correlação que não é troca de tela fica registrada como contexto e não é
  oráculo. Nenhum cenário daqui tem a legado como fonte do esperado, e não existe DIV neste repositório.
  *(marcelojacint, 2026-12-10 — "nessa skill não existe comparação de tela com legado, apenas se a correlação"; "se for
  comparação de tela a skill apropriada já está pronta". Substitui a decisão do mesmo dia "Correlação parcial se
  confere aqui, numa validação só", que comparava as partes com par na legado dentro desta skill.)*
- **Repositório do time, skills no próprio repositório.** As skills ficam em `.claude/skills/` e as decisões aqui:
  quem clona recebe tudo. O que vale para o time não fica só na memória de uma máquina. *(marcelojacint, 2026-12-10,
  criação do repositório)*
- **Produção é só leitura.** No banco de produção do GCPro, o QA só consulta (`SELECT`), e quem roda a consulta é o
  testador; correção de dado vai como sugestão ao dev, nunca executada pelo QA. Senha de produção não vai para o
  repositório. *(marcelojacint, 2026-12-02 — trazida da memória pessoal para o time na criação do repositório)*

## Padrões observados nas funcionalidades novas

Comportamentos que se repetiram em funcionalidades novas de áreas diferentes (o mesmo tipo de aviso, a mesma
convenção de situação…). Só entra o que foi visto em pelo menos dois cards, com as fontes.
