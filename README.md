# qa-gcpro-funcionalidades

Apoio de QA para as **funcionalidades novas do GCPro** com Claude Code — o que surgiu no sistema novo e não existia
na legado, ou existia só em parte. O par deste repositório é o [`qa-gcpro`](https://github.com/MsLVictor/qa-gcpro),
que confere a paridade (tela nova que substitui uma tela da legado).

**Repositório privado:** ele guarda o login de teste dos ambientes de homologação, para outro QA não ter
dificuldade. Senha de produção nunca entra aqui.

## Como funciona

Você informa o card; **o Claude testa por você** o que foi desenvolvido e postado em homologação, manda o passo a
passo do que ele não conseguir testar e, no fim, deixa os artefatos e publica no card se houve ou não aprovação
*(indicação do Matheus Nascimento, dev sênior, 2026-12-10)*.

1. **Triagem: tem correlação com a legado?** O Claude lê o card no Azure DevOps — critérios e comentário de entrega
   do dev —,
   divide a funcionalidade em partes — tela, ação, regra, cálculo, documento, integração, permissão, parâmetro — e
   verifica se cada parte tem correlação com a legado: no catálogo `padroes-legado/` do qa-gcpro, no texto do card,
   com você e, se você autorizar, na própria legado. Pode haver correlação ou não. **Aqui não se compara tela com a
   legado:** comparação de tela é da `qa-paridade-legado`, no qa-gcpro. O card sai classificado:
   - **PARIDADE** — todo ele troca de tela da legado: a validação é no qa-gcpro;
   - **MISTA** — parte troca de tela (vai para o qa-gcpro), parte nova (segue aqui);
   - **NOVA** — nada é troca de tela: segue aqui. A correlação que houver fica registrada como contexto.

   Você confirma a classificação quando ela manda algo para o qa-gcpro ou deixa dúvida; NOVA sem dúvida segue direto.
2. **Cenários.** A partir da triagem, o Claude monta os cenários: um por critério do card e por coisa que o dev diz
   ter entregue, e os cenários dos
   [modelos de teste](modelos-de-teste/) de cada tipo de parte (cadastro, consulta, relatório, processo com situação,
   parâmetro, importação, fiscal, permissão, cálculo, e o transversal das telas novas). Cada cenário tem a **fonte do
   esperado** (card, padrão das telas novas, modelo, testador — nunca a legado) e o esperado escrito
   **antes** de testar. Ele mostra a lista uma vez e já começa; o que precisa gravar espera o seu OK, de uma vez.
3. **O Claude testa na homolog** pelo Playwright. O que ele não consegue (celular físico, caixa de e-mail, perfil que
   ele não tem, julgamento que só você faz) vem num **passo a passo, tudo junto**: um bloco por teste — Link, Acesso,
   O que fazer, Saída esperada, Saída com erro, O que ignorar — dizendo o print a mandar. Você faz e **manda os
   prints**. Os achados vêm um por mensagem, com a imagem montada, e você decide: falha (FAL), a confirmar (CONF),
   padronização do #2078 (PAD) ou observação (OBS).
4. **Encerramento.** Pendências, a [responsividade](.claude/skills/qa-responsividade/) (janela menor, tablet e
   celular), o resultado (CONFORME, NÃO CONFORME ou INCONCLUSIVO) e o catálogo da funcionalidade. Depois:
   - **os artefatos** na pasta da rodada: `relatorio.md`, `relatorio-dev.md` (o retorno ao dev, no formato do
     qa-gcpro), o PDF `card-<N>-<data>-R<rodada>.pdf` com os prints e a página de correções;
   - **o comentário no card**, publicado pelo Claude: **APROVADO**, **REPROVADO** ou **INCONCLUSIVO** na primeira
     linha e, na reprovação, cada item detalhado. O MCP do Azure publica só texto, então os prints vão no PDF, que
     você anexa ao card; e o "@" vai como texto (refaça a menção pela lista do Azure se quiser avisar o dev). É a
     única escrita no Azure: nada de campo, coluna ou estado do card;
   - com a sua permissão, commit e push.

Quando o card voltar do dev, diga "reteste do card 3101": a triagem e os cenários vêm prontos, com o status antigo ao
lado (é assim que aparece regressão), e cada falha mantém o número entre rodadas.

## Como o repositório aprende e se mantém

O mesmo ciclo do `qa-conhecimento`, adaptado ao time ([evolucao/README.md](evolucao/README.md)):

- **Toda validação começa lendo o que já foi aprendido** — regras promovidas, terreno do GCPro e débito de
  cobertura ([evolucao/aprendizados.md](evolucao/aprendizados.md)).
- **Durante, só anota:** o atrito que a skill causou e a previsão que errou. Skill, modelo e script não mudam no
  meio de uma validação.
- **No encerramento,** uma linha de [métricas](evolucao/metricas.md) (inclusive de qual cenário saiu cada achado — é
  o que mostra se os modelos de teste pagam o custo), o débito de cobertura atualizado, os atritos comparados com os
  [candidatos](evolucao/candidatos.md) ("gravar como candidatos?", só o que é muito válido) e uma linha dizendo se a
  manutenção está devida.
- **A manutenção é uma etapa à parte** — diga "manutenção das skills" (skill `qa-manutencao`): auditoria dos
  candidatos a cada 5 rodadas, promoção com proveniência (3 rodadas de cards diferentes, com 2 testadores), revisão
  dos modelos pelas métricas, plano para o débito e a **sincronia com o qa-gcpro** — o que mudou lá nas skills e
  scripts que este repositório copiou ([evolucao/sincronia-qa-gcpro.md](evolucao/sincronia-qa-gcpro.md)). Tudo
  proposto em lote e aplicado só com o seu OK, uma manutenção por vez, com aviso ao time.

## Como mandar os prints do passo a passo

- **Win+Shift+S e Ctrl+V no chat** (o Windows 11 salva a captura sozinho), ou arraste para `entrada/`.
- Diga de qual teste do passo a passo é cada print (`M1`, `M2`…), ou mande na ordem. Os prints são da homolog: a legado
  não entra na validação.

## O que a validação autoriza

Pedir a validação de um card é o OK para o Claude abrir, logar, navegar e capturar as telas da funcionalidade **na
homolog**. O que grava (salvar, aprovar, transmitir, excluir) ele só faz com o seu OK, pedido de uma vez numa tabela.
A legado ele só abre na triagem, com OK à parte, para ver se ela tem aquilo — sem comparar. Fora de uma validação
pedida, nenhum teste. URLs e login dos ambientes: `.claude/skills/qa-funcionalidade-nova/references/navegador.md`.

## Instalação

1. Clone **este repositório e o qa-gcpro lado a lado** (a triagem lê o catálogo da legado de lá):
   ```
   cd ~/desenvolvimento/gspro          # ou a pasta onde fica o qa-gcpro
   git clone git@github.com:marcelojacint/qa-gcpro-funcionalidades-novas.git qa-gcpro-funcionalidades
   git clone git@github.com:MsLVictor/qa-gcpro.git           # se ainda não tiver
   ```
   Em outro lugar? Defina `QA_GCPRO_DIR` com o caminho do qa-gcpro.
2. Abra a pasta no VS Code com a extensão do Claude Code (ou rode `claude` dentro dela). As skills vêm junto, em
   `.claude/skills/`.
3. **Playwright**, para o Claude testar na homolog (sem ele, tudo vira passo a passo para você):
   ```
   claude mcp add playwright -s user -- npx -y @playwright/mcp@latest            # Linux e macOS
   claude mcp add playwright -s user -- cmd /c npx -y @playwright/mcp@latest     # Windows
   ```
4. **MCP do Azure DevOps** (org `SMNTECNOLOGIA`, projeto `GCPro`), para ler o card e publicar o comentário de
   resultado. Sem ele, cole a descrição, os critérios e o comentário de entrega do dev no chat, e o comentário de
   resultado fica em `comentario-card.md` para você colar.

## O que fica no repositório

| Caminho | Conteúdo |
|---|---|
| `validacoes/<card>-<funcionalidade>/r<N>-<data>-<testador>/` | `triagem.md`, `relatorio.md`, `responsividade.md`, `relatorio-dev.md`, `comentario-card.md`, o PDF `card-<N>-<data>-R<rodada>.pdf` e `prints/` de cada rodada |
| `modelos-de-teste/` | os cenários que toda funcionalidade de cada tipo precisa |
| `conhecimento/_geral.md` | decisões do time para as funcionalidades novas (e quais vêm do qa-gcpro) |
| `conhecimento/funcionalidades/` | o que cada funcionalidade faz, confirmado em validações |
| `conhecimento/achados-conhecidos.md` | defeitos vistos durante uma validação que não são do card |
| `evolucao/` | o aprendizado: regras promovidas e terreno, candidatos, métricas, origem das regras, sincronia com o qa-gcpro, planos |
| `.claude/skills/qa-manutencao/` | a manutenção das skills e dos modelos (auditoria, promoção, sincronia) |
| `.claude/skills/qa-triagem-legado/` | a triagem de correlação com a legado |
| `.claude/skills/qa-funcionalidade-nova/` | a validação: cenários, passo a passo, classificação, retorno ao dev |
| `.claude/skills/qa-responsividade/` | janela menor, tablet e celular (cópia da skill do qa-gcpro) |

## Regras para o time

- `git pull` antes de começar.
- Cada um mexe só na própria pasta de validação. `conhecimento/` e `modelos-de-teste/` são de todos: em conflito,
  mantenha o conteúdo dos dois lados.
- Commit só dos seus arquivos (a skill faz `git add` só da sua pasta e do que você mudou em `conhecimento/` e
  `modelos-de-teste/`). Nunca force-push.
- O qa-gcpro é só leitura daqui.

## Requisitos

- Git
- Python 3.10 ou mais novo (só a biblioteca padrão; o Pillow, se instalado, deixa os prints colados mais leves)
- Edge ou Chrome, para o PDF com os prints (artefato de toda rodada reprovada ou inconclusiva)
- Claude Code
- Node.js, para o Playwright e o MCP do Azure DevOps (rodam pelo `npx`)
