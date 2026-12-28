# Triagem de correlação com a legado — card 3045 · aba Esquadrias na Etapa

| Campo | Valor |
|---|---|
| Card | 3045 |
| Funcionalidade | aba Esquadrias na Etapa |
| Tela | PCP > Produção > Etapa |
| Tipo do card | Task (filha da User Story #3040) |
| Responsável (dev) | Rodrigo Diniz |
| Testador | Matheus Nascimento |
| Data | 2026-12-28 |
| Rodada | r3 |
| Status | CONFIRMADA |
| Classificação | NOVA |
| Rota | qa-funcionalidade-nova |
| Confirmada por | Matheus Nascimento, 2026-12-24 (não contestada — NOVA sem parte A CONFIRMAR) |

## O card

- **Título:** "[Task 5] [PCP] Aba Esquadrias no cadastro de Etapa"
- **Coluna no board:** State `Active` (Sprint 2); o board deste projeto não usa `System.BoardColumn`
- **Discriminante:** a barra de abas na janela de Etapa, com a aba **"Esquadrias"** em último lugar, numa unidade
  do segmento ESQUADRIAS. O card diz que o formulário desta tela **não tem abas hoje** ("Criar a estrutura de abas
  no formulário, que hoje não tem") e o card 3041 r1 confirmou que "nenhuma aba 'Esquadrias' aparece em
  Matéria-Prima, Linha, Etapa ou Parâmetros - Unidade de Negócio". Sem a barra de abas na homolog, a entrega não
  chegou ao ambiente, e o que falhar é ambiente, não produto.

### Atenção — entrega não declarada pelo dev

Diferente das Tasks 2 e 3 (cards 3042 e 3043, que vieram com comentário de entrega), **este card não tem nenhum
comentário** (`totalCount: 0`) e está em State `Active`, não `Resolved`. O que existe de sinal de entrega são os
vínculos de código do próprio card:

- PR **755** (2026-12-23 17:24)
- commits `9f7863bb` e `c46be5c2` (2026-12-23 17:21), `f1a843e6` (18:08) e `d504ce4d` (**2026-12-23 23:53**, o
  mais recente — a última alteração do card)

Não há, portanto, "o que o dev diz ter feito" para entrar ao lado dos critérios, nem declaração de que o script de
banco foi aplicado em homologação, nem de qual unidade ele usou. O escopo desta rodada é **só o card**. O
discriminante decide se há o que validar.

### Critérios de aceite

O card não tem campo de critérios de aceite preenchido: traz **"Critérios de verificação"** (8 itens),
**"Cenários de teste"** (CT-23 a CT-29) e as **Regras aplicáveis**, colados na íntegra e numerados abaixo.

**Critérios de verificação (CV), verbatim:**

1. [ ] "Três colunas criadas, anuláveis, com script idempotente em `scripts/Modelagem/`"
2. [ ] "Formulário com abas, a aba *Esquadrias* em último lugar nas duas listas, sob o mesmo `@if`"
3. [ ] "Nenhum método de combo do repositório de etapa foi alterado"
4. [ ] "Soma dos pesos avisa quando difere de 100% e não impede salvar"
5. [ ] "Salvar sem preencher nada na aba continua válido"
6. [ ] "As quatro travas de exclusão de etapa continuam valendo com as mesmas mensagens"
7. [ ] "Registrado no card que os três campos são por grupo econômico, não por unidade"
8. [ ] "Os dois ícones de ajuda, com o texto verbatim, e as frases cinza do bloco preservadas"

**Regras aplicáveis (RF/RN), verbatim:**

- **RF-05** — "A tela de Etapa deve ter uma aba *Esquadrias* com: ordem no acompanhamento, peso no acompanhamento e
  indicação de que a etapa é marcada na obra."
- **RN-01** — "A aba *Esquadrias* só aparece quando a unidade de negócio pertence ao segmento *Esquadrias*."
- **RN-02** — "Para unidade de qualquer outro segmento, e para unidade sem segmento, as quatro telas devem ficar
  **idênticas** às de hoje: nenhuma aba, nenhum campo, nenhuma coluna de grid, nenhum filtro e nenhuma mensagem nova."
- **RN-03** — "Dado já gravado nos campos de esquadria **permanece gravado** quando a unidade sai do segmento. Ele
  some da tela, não do banco, e volta a aparecer se a unidade for marcada de novo."
- **RN-05** — "Todos os campos novos são **opcionais**. Salvar qualquer um dos quatro cadastros sem preencher nenhum
  campo de esquadria continua válido, inclusive para unidade do segmento Esquadrias."
- **RN-06** — "Nenhuma regra de negócio existente nas quatro telas muda: as validações, as travas de exclusão e as
  mensagens atuais continuam as mesmas."
- **RN-07** — "A soma dos pesos das etapas de acompanhamento deve fechar 100%. A soma diferente de 100 **avisa, mas
  não impede** salvar."
- **RN-08** — "Etapa sem peso de acompanhamento não participa do painel de andamento. Os combos de etapa das telas
  que já existem **não são alterados**: a etapa de acompanhamento aparece neles como qualquer outra."

**Cenários de teste do card (CT), verbatim:**

- **CT-23 — A aba aparece e grava.** "1. Na unidade de esquadrias, abrir PCP > Produção > Etapa e editar uma etapa.
  2. Preencher ordem, peso e a marcação de obra; salvar; reabrir." — **Esperado:** "aba presente, valores gravados e
  relidos iguais."
- **CT-24 — A tela de quem não é de esquadrias está intacta.** "1. Na unidade de outro cliente, abrir cadastro e
  edição de etapa." — **Esperado:** "nenhuma aba e nenhum campo novo. Conferir no inspetor que a aba não é
  renderizada."
- **CT-25 — O dado sobrevive à saída do segmento.** "1. Tirar o segmento da unidade, abrir a etapa e salvar sem
  mexer em nada. 2. Marcar a unidade de novo e reabrir." — **Esperado:** "ordem, peso e marcação permanecem."
- **CT-26 — A soma avisa sem travar.** "1. Cadastrar pesos que somem 96%." — **Esperado:** "aviso informando a soma
  e a diferença; o salvamento acontece."
- **CT-27 — Os combos das telas vizinhas não mudaram** *(o cenário de não regressão desta task)*. "1. Cadastrar uma
  etapa com peso e marcada na obra. 2. Abrir o combo de etapa em: Banho-Etapa, Complemento-Etapa, Serviço,
  Referência (aba Etapas), Acompanhamento de Produção, Relatório de Ocorrência, Produto de Terceiro (combo do
  formulário), Relatório de Ficha Técnica e Parâmetros da Unidade de Negócio (aba PCP, campo Etapa Final)." —
  **Esperado:** "a etapa nova aparece em todos eles, como qualquer outra, e nenhum deles mudou de comportamento."
- **CT-28 — Gravação de vínculo continua passando.** "1. Em Banho-Etapa, vincular uma etapa já existente a um banho
  e salvar; repetir em Complemento-Etapa." — **Esperado:** "grava normalmente. É a verificação de que a allowlist do
  anti-tamper não foi estreitada."
- **CT-29 — Não regressão do cadastro atual.** "1. Repetir o que a tela já fazia: nome vazio, nome com mais de 50
  caracteres, posto não informado, posto de outro grupo, nome duplicado, e exclusão de etapa vinculada a banho, a
  complemento, a referência e a passo de execução." — **Esperado:** "as mesmas mensagens de antes."

**Texto verbatim dos dois ícones de ajuda** (padrão `<i class="fas fa-circle-info"></i>` com `uk-tooltip`, **à
direita do rótulo**, nunca dentro nem depois do campo, texto no próprio `title`, em português e sem HTML; o mesmo
padrão dos "i" de NCM e Origem do Produto de Consumo, ajuste de homologação #295):

1. **Peso no acompanhamento (%):** "Quanto esta etapa vale no percentual do item. A soma dos pesos de todas as
   etapas tem de fechar 100%."
2. **Marcada na obra:** "Desmarcada, a etapa é marcada sozinha pela Baixa da Ficha de Produção, com a data da baixa.
   Marcada, ela é preenchida à mão na tela de Acompanhamento, que grava data, hora e usuário."

Mais, verbatim: o texto de abertura do bloco ("Preencha quando esta etapa tiver de aparecer no painel de andamento
da gerência. Etapa sem peso não entra no painel.") e "a frase cinza abaixo da caixa, que troca com o estado,
**continuam onde estão**". O ícone "não pode mudar a altura do campo nem desalinhar o rótulo, inclusive em 768 px e
360 px".

### Relato do dev e comentários

**Não há.** O card está sem comentário nenhum (ver "Atenção — entrega não declarada pelo dev", acima) e sem
comentário de QA anterior.

Rodadas anteriores deste repositório na mesma User Story #3040: **3041 r1** (Task 1, segmento e regra de exibição,
APROVADO em 2026-12-21), **3042 r1** (Task 2, aba na Matéria-Prima, CONFORME em 2026-12-21) e **3043 r1** (Task 3,
aba na Linha, NÃO CONFORME em 2026-12-23). Os catálogos
`conhecimento/funcionalidades/segmento-esquadrias-e-regra-de-exibicao-da-aba.md`,
`aba-esquadrias-na-materia-prima.md` e `aba-esquadrias-na-linha.md` são o ponto de partida daqui.

### O que o card exclui

- **Os combos de etapa** — "Não alterar nenhum combo de etapa" (item 4 do "O que fazer", RN-08) e
  "`IEtapaRepository` e a implementação — **não alterar nenhum método de combo**". Aqui a exclusão é o avesso do
  habitual: combo **alterado** é falha, e o CT-27 existe para medir isso.
- **O trigger de código de `Producao_Etapa`** — "**Não mexer** na declaração do trigger que já está lá".
- **O descasamento de granularidade** (item 6 do "O que fazer"): `Producao_Etapa` não tem coluna de unidade nem de
  grupo, então os três campos novos são **por grupo econômico** enquanto a aba é condicionada **por unidade**. O card
  pede só que isso **fique registrado**, não que seja corrigido — o CV-7 cobra o registro. Não reprova aqui.
- **A frase cinza que troca com o estado da caixa "Marcada na obra" e o texto de abertura do bloco** — "continuam
  onde estão": o que se confere é a **preservação**, não a criação.
- **`_Grid.cshtml`** — só entra "se as colunas de ordem e peso forem exibidas, e então sob a mesma condição de
  segmento". Exibi-las é opcional; exibi-las **fora** da condição de segmento é falha (RN-02).
- **O painel de andamento da gerência e a tela de Acompanhamento de Produção** — o card as cita como o destino do
  peso e da marcação, mas esta task entrega **só o cadastro**. A tela de Acompanhamento entra apenas como uma das
  nove do CT-27 (o combo não mudou).
- **Tasks 2, 3 e 4** — "Sem dependência das Tasks 2, 3 e 4, e pode correr em paralelo a elas". A aba das outras
  telas não é desta rodada. **Depende da Task 1** (card 3041, já aprovado).
- **Produção** — produção é só leitura para o QA. Sem relato do dev, não há declaração de onde o script foi
  aplicado; se o discriminante não aparecer, é o primeiro suspeito.

## Partes da funcionalidade

| # | Parte | Tipo | Correlação | Onde na legado | Evidência | Destino | Modelos |
|---|---|---|---|---|---|---|---|
| 1 | Aba *Esquadrias* na Etapa: "ordem no acompanhamento", "peso no acompanhamento (%)" e a marcação "marcada na obra"; preencher, salvar e reler (RF-05, CT-23) | cadastro | SEM CORRELAÇÃO | — | não existe `padroes-legado/etapa.md` no qa-gcpro (67 arquivos, nenhum do cadastro de Etapa) e a busca por "etapa, posto, produção, acompanhamento, peso, ordem, ficha de produção" não traz nenhum campo de esquadria; os conceitos (painel de andamento, percentual do item, marcação na obra) nasceram no módulo de esquadrias (card 3041 r1) | aqui | `cadastro.md`, `transversal-telas-novas.md` |
| 2 | "Ordem no acompanhamento" como campo do **cadastro** da Etapa | cadastro | COM CORRELAÇÃO | Comercial > Referência > aba "FICHA TECNICA", bloco "ORDENAÇÃO DAS ETAPAS" | `padroes-legado/referencia.md:79-81` (qa-gcpro): a legado ordena etapas arrastando quadros, com "Dependente da: Etapa N" e "Reordenação bem sucedida." — mas **por ficha técnica de uma referência** (o roteiro de fabricação daquele produto), não no cadastro da etapa, e não para percentual de painel. Objetivo diferente para o usuário: lá é a sequência de produção, aqui é a posição no painel de andamento | aqui (contexto, sem comparar) | `cadastro.md` |
| 3 | Estrutura de abas no formulário de Etapa, que hoje não tem, com *Esquadrias* **em último** lugar nas duas listas, sob o mesmo `@if` (CV-2) | cadastro | COM CORRELAÇÃO | PCP > Produção > Etapa | a tela de Etapa **já é a tela nova**: o card 3041 r1 a abriu na homolog e registrou que nenhuma aba "Esquadrias" aparece nela, e o card diz que o `_Form.cshtml` existe e é "100% EF Core" — este card só reorganiza em abas o que já está lá, **não é troca de tela**. Ressalva: diferente da Linha (paridade encerrada CONFORME no card 238 r2), a paridade da tela Etapa **nunca foi validada** no qa-gcpro — não há `padroes-legado/etapa.md` nem validação `*-etapa`. É débito de outro card, não deste | aqui (contexto, sem comparar) | `transversal-telas-novas.md`, `cadastro.md` |
| 4 | Regra de exibição da aba pelo segmento da unidade (RN-01, RN-02, CT-24), inclusive a aba **não renderizada** fora do segmento, e o controller passando a usar a unidade de negócio (item 3 do "O que fazer") | parâmetro | SEM CORRELAÇÃO | — | o segmento ESQUADRIAS nasceu no card 3041 (triagem SEM CORRELAÇÃO, confirmada pelo catálogo e pelo testador): nenhuma ocorrência de "segmento" em `padroes-legado/`; `conhecimento/funcionalidades/segmento-esquadrias-e-regra-de-exibicao-da-aba.md` | aqui | `parametro-e-configuracao.md`, `transversal-telas-novas.md` |
| 5 | Dado de esquadria sobrevive à saída do segmento (RN-03, CT-25) | cadastro | SEM CORRELAÇÃO | — | regra criada por este card, sobre campos que a legado não tem; já confirmada nas Tasks 2 e 3 (3042 r1, 3043 r1) | aqui | `cadastro.md` |
| 6 | Campos novos opcionais: salvar a aba vazia, no cadastro e na edição (RN-05, CV-5) | cadastro | SEM CORRELAÇÃO | — | regra criada por este card | aqui | `cadastro.md` |
| 7 | Soma dos pesos fecha 100%: **avisa e deixa salvar** quando difere, com o medidor da soma na tela (RN-07, CT-26, CV-4) | cálculo | SEM CORRELAÇÃO | — | regra criada por este card; nada equivalente no catálogo da legado para percentual de etapas | aqui | `calculo-e-totalizacao.md`, `cadastro.md` |
| 8 | Os **dois** ícones de ajuda, texto verbatim, à direita do rótulo, sem mudar a altura do campo nem desalinhar o rótulo (inclusive 768 px e 360 px); texto de abertura do bloco e frase cinza que troca com o estado da caixa **preservados** (CV-8) | cadastro | SEM CORRELAÇÃO | — | padrão das telas novas (ajuste de homologação #295, os "i" de NCM e Origem do Produto de Consumo), citado pelo próprio card; a legado não tem tooltip de ajuda | aqui | `transversal-telas-novas.md` |
| 9 | Os combos de etapa das **nove** telas vizinhas não mudaram: Banho-Etapa, Complemento-Etapa, Serviço, Referência (aba Etapas), Acompanhamento de Produção, Relatório de Ocorrência, Produto de Terceiro, Relatório de Ficha Técnica e Parâmetros da Unidade de Negócio (aba PCP, "Etapa Final") (RN-08, CT-27, CV-3) | consulta | COM CORRELAÇÃO | Administração > Parâmetros - Unidade de Negócio (aba PCP, "Etapa Final"); Comercial > Referência (aba "ETAPAS"); Tabela de Preço Referência ("Regra de Formação de Preço": Etapas) | `padroes-legado/parametros-unidade-negocio.md:74` ("Etapa Final", 111 etapas na unidade 2), `referencia.md:38` (aba "ETAPAS") e `tabela-de-preco-referencia.md:33` — a legado tem listas de etapa nessas telas, mas o esperado **aqui** é "o mesmo de antes da entrega", não "igual à legado" | aqui (contexto, sem comparar) | `consulta-e-grid.md`, `transversal-telas-novas.md` |
| 10 | Gravação de vínculo continua passando em Banho-Etapa e Complemento-Etapa — a allowlist do anti-tamper não foi estreitada (CT-28) | cadastro | SEM CORRELAÇÃO | — | defesa de tela nova (validação do que foi postado), criada fora da legado; o próprio card a explica no item 4 do "O que fazer" | aqui | `cadastro.md`, `permissoes-e-acesso.md` |
| 11 | Não regressão do cadastro de Etapa: nome vazio, nome com mais de 50 caracteres, posto não informado, **posto de outro grupo**, nome duplicado (RN-06, CT-29) | cadastro | A CONFIRMAR → SEM CORRELAÇÃO | — | não há `padroes-legado/etapa.md`: o catálogo **não tem** as mensagens nem os limites da legado para esta tela. O esperado vem do card ("as mesmas mensagens de antes"), que remete ao estado de hoje da homolog, não à legado | aqui (contexto, sem comparar) | `cadastro.md`, `transversal-telas-novas.md` |
| 12 | As **quatro** travas de exclusão de etapa — vinculada a banho, a complemento, a referência e a passo de execução — com as mesmas mensagens (CV-6, CT-29) | cadastro | A CONFIRMAR → SEM CORRELAÇÃO | — | mesma lacuna de catálogo da parte 11; o oráculo é o estado de hoje da homolog. Precedente próximo: as travas de Linha da Task 3 vinham com crase indevida (OBS-01 do 3043 r1) | aqui (contexto, sem comparar) | `cadastro.md` |
| 13 | Banco: as **três colunas anuláveis** na própria `Producao_Etapa`, script idempotente em `scripts/Modelagem/`, trigger de código intacto (CV-1) | cadastro | SEM CORRELAÇÃO | — | estrutura de banco criada por este card. Diferente das Tasks 2 e 3, que criaram tabela complementar: aqui as colunas entram na tabela existente | aqui (depende de acesso ao banco — passo a passo para o testador) | `cadastro.md` |
| 14 | Colunas de ordem e peso no grid de Etapa, **se** forem exibidas, e então sob a mesma condição de segmento (`_Grid.cshtml`, `EtapaPesquisaResult`) | consulta | SEM CORRELAÇÃO | — | o card deixa a exibição opcional, mas a condição de segmento obrigatória (RN-02) | aqui | `consulta-e-grid.md`, `transversal-telas-novas.md` |
| 15 | Registro no card de que os três campos são **por grupo econômico**, não por unidade (CV-7, item 6 do "O que fazer") | — | SEM CORRELAÇÃO | — | o card pede o registro, não a correção; conferência documental, não teste de produto. **Sem comentário do dev no card, este critério está descoberto** | aqui (conferência documental) | — |

## Conclusão

**NOVA** — nenhuma parte é troca de tela da legado. A tela de Etapa **já é a versão nova** (o card 3041 r1 a abriu
na homolog) e este card só lhe acrescenta a aba *Esquadrias*, reorganizando em abas o que já estava lá. Nada aqui
volta para a `qa-paridade-legado`.

Nenhuma parte ficou **A CONFIRMAR** ao fim da triagem. As partes 11 e 12 (não regressão e travas de exclusão)
nasceram `A CONFIRMAR` porque **não existe catálogo da tela Etapa** na legado, e fecharam como `SEM CORRELAÇÃO`
**para efeito de oráculo**: o card diz "as mesmas mensagens de antes", o que remete ao estado de hoje da homolog, não
à legado — os cenários medem não regressão, não paridade. As três partes `COM CORRELAÇÃO` (2, 3 e 9) ficam
registradas como contexto e o esperado delas nunca é "igual à legado".

O que esta triagem conferiu e o que não:

- **Conferido:** o catálogo do qa-gcpro (`padroes-legado/`, 67 arquivos) pelos termos "etapa, posto, produção,
  acompanhamento, peso, ordem, ficha de produção", mais a varredura direta por "Etapa" em todos os arquivos; o
  catálogo local (`conhecimento/funcionalidades/`, cinco funcionalidades, três delas desta mesma User Story); o card
  inteiro e a ausência de comentários; as validações 3041 r1, 3042 r1 e 3043 r1.
- **Não conferido:** a legado no navegador — não foi aberta. Decisão: o catálogo respondeu o que importa para a
  correlação (nenhum campo de esquadria em nenhuma das telas de etapa catalogadas) e o card declara os três campos
  como nascidos do módulo de esquadrias. Abrir a legado só diria onde fica o cadastro de Etapa dela, o que não muda a
  rota nem o oráculo de nenhuma parte.
- **Lacuna do catálogo:** o qa-gcpro **não tem** `padroes-legado/etapa.md` nem validação de paridade da tela Etapa —
  mesma situação da Task 2 (Matéria-Prima, 3042 r1). Por isso as partes 11 e 12 se apoiam no card e no estado de hoje
  da homolog. Para o oráculo desta validação isso não pesa (aqui não se compara com a legado), mas registra por que
  elas não têm evidência de catálogo — e deixa à vista que a paridade da tela Etapa é um débito sem card.
- **qa-gcpro em dia** com o remoto no momento da triagem (HEAD `b2dd0e0c`, 2026-12-23); `main` daqui também.

### Ambiente: o que as rodadas anteriores já descobriram

- Unidade de teste: **REPUBLICA INDUSTRIA DE ESQUADRIAS** (id 149), segmento ESQUADRIAS, login `admin44` — é por ali
  que esta rodada começa (3042 r1 e 3043 r1).
- A unidade **ALUMINIO TESTE**, que o dev usou nas Tasks 2 e 3, é do grupo "GCPro Demonstração" e **não é alcançável**
  pelo login do QA.
- A **MN VARIEDADES** (`admin1`, grupo MetalVale) tem o menu lateral vazio ("Nenhum item encontrado") — a tela só se
  alcança por URL direta. Serve de unidade fora do segmento para o CT-24.
- A troca de segmento vale **sem relogar**: mudar o segmento da unidade e reabrir a tela já muda a janela (3043 r1).
- Massa já pronta na REPUBLICA, das rodadas anteriores: tipo de matéria-prima "QA ESQUADRIAS 3042", matéria-prima
  "QA PERFIL CONTRAMARCO 3043", banho "QA BANHO 3043", linha "QA LINHA 3043". Para esta task faltam **etapas** e um
  **posto** no grupo da REPUBLICA — a conferir no ambiente.

## Histórico

- 2026-12-24 — triagem aberta por Matheus Nascimento. `git fetch` nos dois repositórios: `main` daqui em dia com o
  remoto (0 commits atrás), qa-gcpro em dia (HEAD `b2dd0e0c`).
- 2026-12-24 — classificada **NOVA** (15 partes, nenhuma A CONFIRMAR ao fim), rota `qa-funcionalidade-nova`.
  Confirmação não contestada, pela exceção da skill para NOVA sem parte A CONFIRMAR.
- 2026-12-24 — as partes 11 e 12 nasceram `A CONFIRMAR` e fecharam como `SEM CORRELAÇÃO`: não existe
  `padroes-legado/etapa.md` no qa-gcpro, e o oráculo do card é o estado de hoje da homolog.
- 2026-12-24 — correlação achada no catálogo para a parte 2: a legado **ordena etapas** no bloco "ORDENAÇÃO DAS
  ETAPAS" da ficha técnica da Referência (`referencia.md:79-81`), mas por produto e para o roteiro de fabricação, não
  no cadastro da etapa e não para percentual de painel. Registrada como contexto, não como troca de tela — é o caso
  da armadilha "nome parecido não é correlação", resolvido pelo objetivo do usuário.
- 2026-12-24 — atrito: **o card não tem comentário de entrega do dev e está em State `Active`**, diferente das Tasks
  2 e 3. A triagem seguiu só com o card, e três itens ficam sem fonte declarada: onde o script de banco foi aplicado,
  qual unidade o dev usou e o registro do CV-7 (granularidade por grupo econômico), que o próprio dev deveria ter
  escrito no card.
- 2026-12-27 — copiada da r1-2026-12-24-matheus-nascimento para a r2: rever só se o card mudou (critério novo, escopo do dev).
- 2026-12-28 — copiada da r2-2026-12-27-matheus-nascimento para a r3: rever só se o card mudou (critério novo, escopo do dev).
