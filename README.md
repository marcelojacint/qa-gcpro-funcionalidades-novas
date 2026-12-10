# qa-gcpro-funcionalidades

Apoio de QA para as **funcionalidades novas do GCPro** com Claude Code — o que surgiu no sistema novo e não existia
na legado, ou existia só em parte. O par deste repositório é o [`qa-gcpro`](https://github.com/MsLVictor/qa-gcpro),
que confere a paridade (tela nova que substitui uma tela da legado).

**Repositório privado:** ele guarda o login de teste dos ambientes de homologação, para outro QA não ter
dificuldade. Senha de produção nunca entra aqui.

## Como funciona

1. **Triagem: tem correlação com a legado?** Você informa o card. O Claude lê o card no Azure DevOps (só leitura),
   divide a funcionalidade em partes — tela, ação, regra, cálculo, documento, integração, permissão, parâmetro — e
   verifica se cada parte tem correlação com a legado: no catálogo `padroes-legado/` do qa-gcpro, no texto do card,
   com você e, se você autorizar, na própria legado. Pode haver correlação ou não. **Aqui não se compara tela com a
   legado:** comparação de tela é da `qa-paridade-legado`, no qa-gcpro. O card sai classificado:
   - **PARIDADE** — todo ele troca de tela da legado: a validação é no qa-gcpro;
   - **MISTA** — parte troca de tela (vai para o qa-gcpro), parte nova (segue aqui);
   - **NOVA** — nada é troca de tela: segue aqui. A correlação que houver fica registrada como contexto.

   Você confirma a classificação antes de qualquer teste.
2. **Cenários.** A partir da triagem, o Claude monta os cenários: um por critério do card e os cenários dos
   [modelos de teste](modelos-de-teste/) de cada tipo de parte (cadastro, consulta, relatório, processo com situação,
   parâmetro, importação, fiscal, permissão, cálculo, e o transversal das telas novas). Cada cenário tem a **fonte do
   esperado** (card, padrão das telas novas, modelo, testador — nunca a legado) e o esperado escrito
   **antes** de testar. Ele mostra a lista uma vez para você dizer se falta algo do negócio.
3. **Teste, um passo por vez.** Cada passo vem num bloco com Link, Acesso, O que fazer, Saída esperada, Saída com
   erro e O que ignorar — e o próximo só sai depois do resultado do atual. Achou algo? Ele para e mostra o achado
   com a imagem montada (homolog, com o critério do card ou a tela que segue o padrão), e você decide: falha (FAL),
   a confirmar (CONF), padronização do #2078 (PAD) ou observação (OBS).
4. **Encerramento.** Pendências, a [responsividade](.claude/skills/qa-responsividade/) (janela menor, tablet e
   celular), o resultado (CONFORME, NÃO CONFORME ou INCONCLUSIVO), o catálogo da funcionalidade e o **retorno ao
   dev** no mesmo formato do qa-gcpro: `relatorio-dev.md`, página de correções com o checklist para copiar e colar no
   Azure (em partes quando passa de 1 MB, ou o PDF como plano B). Com a sua permissão, commit e push.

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

## Como mandar os prints

- **Win+Shift+S e Ctrl+V no chat** (o Windows 11 salva a captura sozinho), ou arraste para `entrada/`.
- Diga de qual tela é cada print. Os prints são da homolog: a legado não entra na validação.

## Ou deixe o Claude operar as telas (opcional)

Com o Playwright instalado, o Claude pergunta o modo: **prints** ou **navegador** (ele opera a homolog). Na
triagem, com o seu OK, ele pode abrir a legado — que só abre na rede do trabalho ou na VM — só para ver se ela tem
aquilo, sem comparar. Escolher navegador autoriza navegar e capturar as telas do card; o que grava (salvar, aprovar,
transmitir, excluir) ele só faz com o seu OK, a cada vez.

```
claude mcp add playwright -s user -- npx -y @playwright/mcp@latest            # Linux e macOS
claude mcp add playwright -s user -- cmd /c npx -y @playwright/mcp@latest     # Windows
```

URLs e login dos ambientes: `.claude/skills/qa-funcionalidade-nova/references/navegador.md`.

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
3. Para ler o card no Azure DevOps, o MCP `azure-devops` (org `SMNTECNOLOGIA`, projeto `GCPro`). Sem ele, cole a
   descrição e os critérios do card no chat.

## O que fica no repositório

| Caminho | Conteúdo |
|---|---|
| `validacoes/<card>-<funcionalidade>/r<N>-<data>-<testador>/` | `triagem.md`, `relatorio.md`, `responsividade.md`, `relatorio-dev.md`, `prints/` de cada rodada |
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
- Edge ou Chrome, para o PDF do relatório do dev (plano B)
- Claude Code
- Node.js, só para o modo navegador
