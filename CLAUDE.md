# qa-gcpro-funcionalidades

Repositório do time de QA do GCPro para **funcionalidades novas** — o que não existia na legado, ou só existia em
parte. O par dele é o `qa-gcpro`, que cuida da paridade (tela nova que substitui uma tela da legado).

- Todo card começa pela `qa-triagem-legado` (`.claude/skills/`): ela verifica se cada parte tem correlação com a
  legado e classifica o card como PARIDADE (vai para o qa-gcpro, `qa-paridade-legado`), MISTA ou NOVA. **Aqui não há
  comparação de tela com a legado — só se há correlação**; comparação de tela é da `qa-paridade-legado` (na MISTA, a
  parte que é troca de tela vai para lá). MISTA e NOVA seguem na `qa-funcionalidade-nova`, que no encerramento chama
  a `qa-responsividade`. Skills pessoais de QA de outros projetos que alguém tenha instaladas (ex.: `montar-qa`,
  `qa-guiado-relatorio`) não se aplicam aqui.
- O repositório aprende pelo ciclo de `evolucao/` (README lá): a validação lê `evolucao/aprendizados.md`, anota
  atritos e, no encerramento, registra métricas, débito e candidatos; skill, modelo e script só mudam pela
  `qa-manutencao`, numa etapa separada, pedida e aprovada — nunca no meio de uma validação.
- O `qa-gcpro` fica clonado ao lado (`../qa-gcpro`, ou `QA_GCPRO_DIR`) e é **só leitura** daqui: catálogo da legado
  (`padroes-legado/`) e decisões do time sobre as telas novas.
- Mais de uma pessoa usa este repositório: cada um mexe só na própria pasta em `validacoes/`; `git pull` antes de
  começar; commit só dos próprios arquivos; nunca force-push.
- Antes de qualquer ação, `git fetch`: se a `main` local estiver atrás do remoto, avise o testador primeiro (quantos
  commits e de quem) e sincronize antes de seguir.
- Quem testa é o agente, na homolog *(Matheus Nascimento, dev sênior)*: pedir a validação de um card é o OK para
  operar as telas dele; o que grava pede OK; o que o agente não consegue vira passo a passo para o testador, que
  devolve os prints. Fora de uma validação pedida, nenhum teste nos ambientes do GCPro.
- No Azure DevOps o card se lê; a única escrita é o comentário de resultado no fim da rodada (aprovado ou não, com o
  detalhe da reprovação), publicado pelo agente. Nada de campo, coluna, vínculo ou link do Claude.
- Escreva em português, com acentos.
