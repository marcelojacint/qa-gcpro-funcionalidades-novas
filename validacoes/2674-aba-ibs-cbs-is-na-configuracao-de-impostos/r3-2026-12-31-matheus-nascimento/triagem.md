# Triagem de correlação com a legado — card 2674 · aba IBS / CBS / IS na Configuração de Impostos

| Campo | Valor |
|---|---|
| Card | 2674 |
| Funcionalidade | aba IBS / CBS / IS na Configuração de Impostos (Reforma Tributária) |
| Tela | Faturamento > Parâmetros > "Configurações de Impostos" |
| Tipo do card | User Story, estado "Active", coluna "Active", Sprint 2, tags "Feat; PRIORIDADE" |
| Filhas | 6 Tasks, todas "Resolved": 2675, 2676, 2677, 2678, 2679, 2680 |
| Responsável (dev) | Leonardo Donato (leonardo.donato@smn.com.br) |
| Testador | matheus-nascimento |
| Data | 2026-12-31 |
| Rodada | r3 |
| Status | CONFIRMADA |
| Classificação | NOVA |
| Rota | qa-funcionalidade-nova |
| Confirmada por | Matheus Nascimento, 2026-12-23 (não contestada — NOVA sem parte A CONFIRMAR); **reconfirmada em 2026-12-27** com duas partes novas (21 e 22), vindas da entrega de 24/12 |

## O card

- **Título:** "[Faturamento] Configurações de Impostos — aba IBS / CBS / IS (Reforma Tributária)"
- **Pedido desta rodada:** "teste a user story e todas as tasks, os cenários do card 2674" — a rodada cobre a
  **User Story inteira e as seis tasks**, não uma task isolada.
- **Discriminante:** o bloco **"Imposto Seletivo"**, aberto pelo checkbox **"Tributa Imposto Seletivo (IS)"**, com o
  aviso de 2027. Na legado o painel de IS era **só um rótulo** — "IS (Em Desenvolvimento (sefaz) / Não utilizado
  ainda)", "**sem campo nenhum atrás**" (comentário de impacto técnico do card, referência da tela legada). Sem esse
  bloco na homolog, a entrega não chegou ao ambiente, e o que falhar é ambiente, não produto.

### Critérios de aceitação (campo "Critérios de Aceitação", na íntegra e numerados)

| # | Critério | Validação (do card) |
|---|---|---|
| CA-01 | "O checkbox *Nova Reforma Tributária* aparece na aba Informações Gerais e alterna a aba IBS/CBS" | "Abrir uma configuração e marcar/desmarcar" |
| CA-02 | "As abas ICMS e IPI/PIS/COFINS continuam acessíveis com a reforma marcada" | "Marcar o checkbox e navegar pelas abas" |
| CA-03 | "O `cClassTrib` só lista códigos do CST escolhido, e trocar o CST limpa a escolha anterior" | "Escolher o CST 000, conferir a lista; trocar para 200 e conferir que o campo zerou" |
| CA-04 | "A alíquota efetiva e a carga total recalculam ao digitar redução ou diferimento" | "Informar 50% de redução sobre 0,10% e conferir 0,05%" |
| CA-05 | "CST de desoneração zera e desabilita os percentuais" | "Escolher o CST 400 e conferir os campos" |
| CA-06 | "Monofasia só habilita no CST 620" | "Alternar entre 000 e 620" |
| CA-07 | "Salvar com reforma marcada grava o registro e a flag" | "Salvar e rodar o SELECT nº 4 — deve voltar vazio" |
| CA-08 | "Desmarcar a reforma e salvar apaga o registro e zera a flag" | "Salvar e rodar o SELECT nº 4 — deve voltar vazio" |
| CA-09 | "O grid mostra CST e Classificação Tributária na linha expandida das configurações de reforma" | "Expandir uma linha de cada tipo" |
| CA-10 | "O modo Visualizar abre a aba com os campos bloqueados" | "Abrir pelo botão de visualizar" |
| CA-11 | "As tabelas oficiais estão carregadas e consistentes" | "Rodar os SELECTs nº 1 e nº 2" |
| CA-12 | "Configuração sem reforma continua salvando como antes" | "Salvar uma configuração comum e conferir que nada mudou" |
| CA-13 | "As alíquotas de IBS Estadual, IBS Municipal e CBS são **digitáveis**, persistem e voltam preenchidas na edição" | "Informar 0,10 / 0,00 / 0,90, salvar, reabrir e conferir" |
| CA-14 | "O checkbox *Tributa IS* exibe e oculta o bloco de Imposto Seletivo" | "Marcar e desmarcar" |
| CA-15 | "O `cClassTribIS` só lista códigos do CST de IS escolhido, e trocar o CST limpa a escolha" | "Mesmo roteiro do CA-03, no bloco de IS" |
| CA-16 | "A alíquota **ad rem** aceita valor acima de R$ 100,00, com 4 casas decimais, em IBS, CBS e IS" | "Informar 1.234,5678, salvar, reabrir e conferir que não truncou (RN-11)" |
| CA-17 | "O aviso de que o IS só vigora em 2027 aparece no bloco" | "Abrir o bloco de IS" |

### Cenários de teste do card (CT-01 a CT-13, na íntegra)

- **CT-01 — Cadastrar uma operação com tributação integral (caminho feliz).** Pré: "Tabelas oficiais carregadas; uma
  configuração de imposto existente para o CFOP 5102." Ação: "Editar a configuração, marcar *Nova Reforma
  Tributária*, escolher o CST **000**, o `cClassTrib` correspondente, deixar redução e diferimento vazios e salvar."
  Esperado: "Registro gravado com CST `000`; alíquota efetiva igual à alíquota informada; `ReformaTributaria = 1` na
  configuração; toast de sucesso."
- **CT-02 — Operação com redução de alíquota.** Ação: "Escolher um CST que admita redução (200), informar 50% de
  redução sobre o IBS Estadual e salvar." Esperado: "Campo de redução habilitado; alíquota efetiva exibida pela
  metade; percentual gravado na coluna `AliquotaReducaoIBS`."
- **CT-03 — CST de desoneração.** Ação: "Escolher o CST **400** (Isenção)." Esperado: "Percentuais de redução e
  diferimento zerados e desabilitados; carga efetiva total exibida como 0,00%."
- **CT-04 — Monofasia.** Ação: "Escolher o CST **620**, informar o tipo de operação monofásica e a alíquota ad rem,
  salvar e reabrir." Esperado: "Bloco habilitado só no 620; valores gravados em `TipoMonofasicoIBS` e `AdRemIBS` e
  recarregados na edição."
- **CT-05 — Desligar a reforma de uma configuração que já a tinha.** Ação: "Desmarcar *Nova Reforma Tributária* e
  salvar." Esperado: "Registro removido da tabela de reforma, `ReformaTributaria = 0`, e o SELECT nº 4 volta vazio."
- **CT-06 — Campos obrigatórios.** Ação: "Tentar salvar sem informar CST, e depois sem informar `cClassTrib`."
  Esperado: "Bloqueio com aviso de campo obrigatório, no padrão de mensagem da tela; nada gravado."
- **CT-07 — Excluir a configuração inteira.** Pré: "Configuração de reforma salva e **sem vínculo** com Definição de
  CFOP." Ação: "Excluir a configuração pelo grid." Esperado: "Configuração e registro de reforma apagados pelo
  cascade (RN-07), sem erro de FK."
- **CT-08 — Regressão: configuração sem reforma.** Ação: "Editar algo fora da aba nova e salvar." Esperado:
  "Comportamento idêntico ao de hoje; nenhum registro criado na tabela de reforma."
- **CT-09 — Regressão: a nota continua sendo emitida igual.** Ação: "Emitir e transmitir uma NF-e que use esse
  CFOP." Esperado: "Nota transmitida normalmente, **com os mesmos valores de antes** — o motor fiscal ignora o
  cadastro (RN-08). Qualquer mudança no XML é defeito."
- **CT-10 — Anti-IDOR.** Pré: "Duas unidades de negócio com configurações próprias." Ação: "Tentar abrir ou salvar,
  pela URL, uma configuração de outra unidade." Esperado: "Recusa, como a tela já faz hoje nas demais abas."
- **CT-11 — Cadastrar Imposto Seletivo.** Pré: "Tabelas oficiais de IS carregadas; aba IBS/CBS/IS aberta." Ação:
  "Marcar *Tributa IS*, escolher o CST do IS e o `cClassTribIS`, informar alíquota ad valorem, ad rem e unidade
  tributável, salvar e reabrir." Esperado: "Bloco exibido com o aviso de 2027; valores gravados nas colunas novas e
  recarregados na edição."
- **CT-12 — Ad rem acima de R$ 100,00 (RN-11).** Ação: "Informar **1.234,5678** como alíquota ad rem de IBS, de CBS e
  de IS, salvar e reabrir." Esperado: "Valor gravado e devolvido **íntegro**, sem truncar em 100 nem perder casas
  decimais."
- **CT-13 — Regressão: a nota continua igual com IS cadastrado.** Esperado: "XML **sem** o grupo de IS e com os
  mesmos valores de antes — o cadastro não chega à nota (RN-10). Qualquer grupo de IS no XML é defeito."

### Requisitos e regras que são fonte de esperado

**RF-01 a RF-25** e **RN-01 a RN-11**, colados na íntegra na descrição do card. Os que pesam nos cenários desta
rodada, literais:

- **RF-02** — "Marcar **Nova Reforma Tributária** deve exibir a aba **IBS / CBS / IS**; desmarcar deve ocultá-la. As
  abas *ICMS* e *IPI / PIS / COFINS* **permanecem visíveis** nos dois estados."
- **RF-03** — "O topo da aba deve exibir, somente leitura, o CFOP, a natureza da operação e a unidade de negócio."
- **RF-04** — "O campo **CST IBS/CBS** é obrigatório e deve ter botão de lupa que abre modal de pesquisa com Código,
  Descrição e filtro de texto."
- **RF-05** — "O campo **Classificação Tributária (`cClassTrib`)** é obrigatório, apresentado como select, e nasce
  desabilitado com o texto *"Selecione o CST antes"*. Escolhido o CST, deve listar **apenas** os `cClassTrib`
  daquele CST."
- **RF-06** — "Trocar o CST deve limpar o `cClassTrib` escolhido e reavaliar quais campos ficam habilitados."
- **RF-07** — "três linhas — *IBS Estadual*, *IBS Municipal* e *CBS* — com as colunas **Alíquota**, **% Redução**,
  **% Diferimento** e **Alíquota efetiva**. A **Alíquota é um campo digitável**."
- **RF-08** — "A **Alíquota efetiva** deve ser calculada e exibida em tempo real pela fórmula
  `alíquota × (1 − %redução) − %diferimento`, sem ser gravada."
- **RF-09** — "exibir, abaixo da tabela, a **carga efetiva total da operação** (soma das três alíquotas efetivas)."
- **RF-10** — "**% Redução** e **% Diferimento** devem ficar habilitados apenas quando o CST escolhido admitir
  redução ou diferimento (200, 222, 510, 515 e afins)."
- **RF-11** — "Para os CSTs de desoneração (400, 410, 550, 830) o sistema deve zerar e desabilitar todos os
  percentuais de IBS e CBS."
- **RF-12** — bloco Crédito Presumido: "**código do crédito presumido** (campo com lupa) e o **% do crédito**".
- **RF-13** — "O bloco **Monofasia** deve ficar habilitado **somente** quando o CST for **620**, com o campo *Tipo de
  operação monofásica* (Padrão, Retenção, Restituição, Diferimento)".
- **RF-14 / RF-15** — gravar o registro e `ReformaTributaria = 1`; desmarcado, "**excluir o registro** da tabela de
  reforma e gravar `ReformaTributaria = 0`".
- **RF-16** — grid: "exibir **Código Situação Tributária** e **Classificação Tributária** quando a configuração for
  de reforma".
- **RF-17** — "O modo **Visualizar** deve exibir a aba IBS/CBS com todos os campos bloqueados".
- **RF-18** — "**18 CSTs** em `Administracao_CST_IBSCBS` e os **`cClassTrib` vigentes**".
- **RF-19** — "editar, visualizar, salvar e excluir devem continuar validando que a configuração pertence à
  **unidade de negócio da sessão**".
- **RF-20 a RF-24** — bloco de IS: checkbox "Tributa Imposto Seletivo (IS)" desmarcado por padrão; CST do IS com lupa
  e `cClassTribIS` dependente; "**alíquota ad valorem (%)**, a **alíquota ad rem (R$ por unidade tributável)** e a
  **unidade tributável** (`uTrib`, select: UN, KG, L, M³, MWh)"; aviso "*O Imposto Seletivo entra em vigor em 2027.
  Os campos são cadastrados agora e ainda não são enviados na nota.*"; "Desmarcar **Tributa IS** e salvar deve
  **limpar os campos de IS** do registro gravado".
- **RF-25** — carga das tabelas oficiais de IS.
- **RN-05** — "A alíquota efetiva é derivada, não armazenada."
- **RN-06** — "Monofasia só existe no CST 620."
- **RN-08** — "O cadastro sozinho não muda nota nenhuma."
- **RN-09** — "**A tela roda no .NET Core.** … A aba oculta do legado é referência de campos, não base de código."
- **RN-11** — ad rem é valor em reais: `DECIMAL(15,4)`, sem teto de 100.

### Relato do dev — comentários de entrega, por task

**Task 1 (2675)**, Leonardo Donato, 24/11/2026 (id 3369765): script
`scripts/Modelagem/20261124_ReformaTributariaImpostoSeletivoAdRem.sql`, commit `6fafa8c6cd` (`feat/nf-ibscbs`).
"Ad rem: AdRemIBS e AdRemCBS passaram para DECIMAL(15,4), sem o CHECK <= 100"; colunas `CSTIS`,
`ClassificacaoTributariaIS`, `AliquotaIS`, `AdRemIS`, `UnidadeTributavelIS`, `UnidadeTributavelIBS` e
`UnidadeTributavelCBS`; tabelas `Administracao_CST_IS` e `Administracao_ClassTrib_IS` "com FK entre elas e **vazias
até a SEFAZ publicar as tabelas oficiais**". Diferenças: `@AdRemIBS`/`@AdRemCBS` da SP também para `DECIMAL(15,4)`;
tabelas de IS "criadas **sem FundamentoLegal, vigência e Ativo**". Pendências: tasks 2677 e 2679.

**Task 2 (2676)**, 24/11/2026 (id 3369904): script `20261123_CargaTabelasOficiaisIbsCbs.sql`, commit `aa55271692`.
Fonte "IT 2025.002 v1.71 (Portal da NF-e, 30/10/2026)". "Antes: homologação tinha uma carga manual antiga, que não
estava no repositório, com 19 CSTs e 142 cClassTrib. Agora: ficaram os **18 CSTs e os 170 cClassTrib** vigentes.
Saiu o CST 210 com seus códigos, os 220001–220003 (sem vigência) e o 5100002, que tinha sido digitado errado.
Entraram 35 códigos novos e 18 nomes foram atualizados." Índice único em `CodigoClassTrib`. Verificado: roda duas
vezes sem duplicar, SELECT nº 2 vazio. Pendência: "**IS (RF-25): a SEFAZ ainda não publicou** as tabelas de CST-IS e
cClassTribIS."

**Task 3 (2677)**, 26/11/2026 (id 3373947): script `20261124_ReformaTributariaMarcarSemApagar.sql`, commits
`8c2b4edd2d`, `79318846ec`, `594e539d0f`, `f191d8c8c7`. "`SP_SalvarConfiguracaoImposto_ReformaTributaria` é a única
gravação"; coluna nova **`TributaIS`** (BIT, padrão 0) e índice único `UQ_FCIRT_IdConfiguracaoImposto`; validação no
servidor (`ReformaTributariaValidador`), "com todas as mensagens de uma vez". **Diferenças:** "RF-15 e RF-24:
desmarcar 'Nova Reforma Tributária' **só grava ReformaTributaria = 0 e mantém o registro**, e desmarcar 'Tributa IS'
**mantém os campos de IS**. … Por isso o **SELECT nº 4 do card (flag x tabela) não volta vazio**: em homologação já
existe 1 registro de reforma com a flag desligada."; "A gravação é feita **no legado, por SP**, e não por EF Core no
.NET Core (ver a US)." **Pendência:** "RF-19: no legado, a edição e a visualização carregam a configuração pelo Id,
**sem conferir a unidade da sessão**. Isso já era assim antes desta demanda e não foi alterado." A conferir pelo dev:
"Gravar, editar e desmarcar pela tela: a conferir na homologação."

**Task 4 (2678)**, 26/11/2026 (id 3373948): script `20261125_ReformaTributariaLookupsImpostoSeletivo.sql`, commits
`f50a769101` e `c6a12b7e7c`. Lookups de CST, cascata `BuscaClassTribIBSByCST`, crédito presumido (IBS e CBS);
`SP_Selecionar_CST_IS` e `SP_Selecionar_ClassTrib_IS` com `ListarCstIS`, `BuscaCstIS`, `BuscaClassTribISByCST`.
"Tabelas de apoio com **18 CSTs, 170 cClassTrib e 13 créditos presumidos**." **Diferença:** "Os lookups ficaram nas
SPs e **no controller do legado**, e não em EF Core no .NET Core (ver a US)." A conferir: "com as tabelas de IS
vazias, o CST do IS abre sem opção e a cascata mostra '**Nenhuma classificação cadastrada**'."

**Task 5 (2679)**, 26/11/2026 (id 3373949): checkbox e aba; cabeçalho só leitura; cascata; três linhas com alíquota
digitável; "Regras por CST: **redução em 200, 222 e 515; diferimento em 510 e 515**; desoneração (400, 410, 550, 830)
zera e trava todos os percentuais; monofasia só no 620"; bloco de IS com aviso de 2027; "Ad rem com máscara de 4
casas". **Diferenças:** "RF-08: alíquota efetiva = alíquota × (1 − % redução) **× (1 − % diferimento)**, a mesma
fórmula do cálculo da nota (CalculoIbsCbs). O card pede '− % diferimento'."; "RF-10: o card fala em '200, 222, 510,
515 e afins'. Ficou redução em 200, 222 e 515 e diferimento em 510 e 515"; "**A aba está no legado**, e não no .NET
Core (ver a US)." Verificação: "- [ ] Cenários CT-01 a CT-06, CT-11 e CT-12: **a conferir na homologação** (não há
configuração com reforma para testar; é preciso criar pela tela)."

**Task 6 (2680)**: **sem comentário de entrega** (0 comentários). Só a descrição.

### Comentários da própria User Story (Matheus Nascimento, 17/11/2026)

Dois comentários de documentação, não de entrega: "Tabelas Afetadas" + DDL da migração + **SELECTs nº 1 a nº 5** de
validação + ordem das tasks ("1 → 2 → (3 e 4 em paralelo) → 5 → 6"); e "Dúvidas e Pontos para Validação", com os
pontos 1, 2 e 3 **decididos** (alíquota digitada por CFOP; a reforma **não** esconde ICMS/IPI; ad rem corrigido nesta
issue) e os pontos **4 a 10 em aberto** — entre eles o **4** (crédito presumido: "duas aplicações no banco e três no
protótipo"), o **8** (carga de `Administracao_CreditoPresumido_IBSCBS`, "bloqueante do RF-12") e o **10** (tabelas
oficiais de IS, "bloqueante do RF-25").

### O que o card exclui (seção "Fora")

Transmissão do grupo IS no XML; sair do modo simbólico; cadastro de alíquotas por vigência ("**não será
construído**"); seletor de "Vigência" na aba; "**Indicador de operação**"; enquadramento automático por NCM/NBS;
tela de consulta do `cClassTrib`; e — literalmente — "**Tela legada (`frontend/GPI.Web`)** — A tela roda no .NET
Core. A aba oculta do legado serve de **referência de campos**, não de base de código."

## Partes da funcionalidade

Onde a entrega está: o dev declara, em **três** tasks (2677, 2678 e 2679), que a aba, os lookups e a gravação
ficaram **na tela legada**, "e não no .NET Core (ver a US)". O catálogo deste repositório confirma que a aba
"IBS / CBS / IS" abre e funciona na **legado** da homolog com "Nova Reforma Tributária" marcada
(`conhecimento/funcionalidades/campos-fiscais-00-na-configuracao-de-impostos.md`, card 2955 r1, 2026-12-22). O card
diz o contrário (RN-09 e a seção "Fora"). **Isso não muda a correlação** — não há tela nova substituindo tela
legada nesta entrega —, mas é divergência entre o card e o entregue: vira **CONF** no relatório, e os testes de tela
correm onde a entrega está.

| # | Parte | Tipo | Correlação | Onde na legado | Evidência | Destino | Modelos |
|---|---|---|---|---|---|---|---|
| 1 | Migração de banco: cinco colunas de IS, ad rem de IBS/CBS em `DECIMAL(15,4)` sem *check* de teto, `UnidadeTributavel*`, e as tabelas `Administracao_CST_IS` / `Administracao_ClassTrib_IS` com a FK (Task 1) | banco | SEM CORRELAÇÃO | — | card, RN-10: o único artefato de IS era o VO `IS.cs` "**sem nenhum consumidor**"; triagem do card 2675 r1 (2026-12-22) chegou ao mesmo resultado | aqui | calculo-e-totalizacao (precisão) |
| 2 | Carga das tabelas oficiais de IBS/CBS: 18 CSTs, os `cClassTrib` vigentes com `IdCST`, e `LEFT(CodigoClassTrib,3) = CST` (RN-02, RF-18, Task 2) | parâmetro | SEM CORRELAÇÃO | — | card, RN-03: "Hoje o repositório carrega **apenas 2 dos 18 CSTs**… e **nenhum** `cClassTrib`"; catálogo do qa-gcpro sem resultado para "CST, classificação tributária, reforma tributária" nesta tela | aqui | parametro-e-configuracao.md |
| 3 | Carga das tabelas oficiais de **IS** (RF-25) | parâmetro | SEM CORRELAÇÃO | — | card, ponto 10 das dúvidas: "**não está confirmado** se a SEFAZ já divulgou essas tabelas"; dev (2676): "a SEFAZ ainda não publicou" | aqui | parametro-e-configuracao.md |
| 4 | Checkbox "Nova Reforma Tributária" em "INFORMAÇÕES GERAIS" e a aba "IBS / CBS / IS" que ele mostra e esconde, com ICMS e IPI/PIS/COFINS sempre visíveis (RF-01, RF-02, Task 5) | cadastro (tela) | COM CORRELAÇÃO (contexto) | a **própria tela legada**: a aba existia **oculta** — `<li id="li-ibscbs" style="display:none">` | card, quadro "Camada"; catálogo local: "só com 'Nova Reforma Tributária' marcada, 'IBS / CBS / IS'" (card 2955 r1, 2026-12-22, medido na homolog) | aqui (contexto, sem comparar) | cadastro.md |
| 5 | Enquadramento: CST IBS/CBS obrigatório com lupa e modal de pesquisa, `cClassTrib` select dependente com "Selecione o CST antes", cascata e reset ao trocar o CST (RF-04, RF-05, RF-06, Task 4 e 5) | cadastro + consulta | COM CORRELAÇÃO (contexto) | a aba oculta da legado e os modais `_ModalCST_IBSCBS.cshtml` | card, "Referência de campos (tela legada, desligada)" | aqui (contexto, sem comparar) | cadastro.md, consulta-e-grid.md |
| 6 | Bloco IBS e CBS: três linhas × quatro colunas, alíquota digitável, alíquota efetiva em tempo real e carga efetiva total (RF-07, RF-08, RF-09, RN-05) | cálculo | COM CORRELAÇÃO (contexto) | `ConfiguracaoImpostoRepository.AddIbsCbsIs` / `GetIbsCbsIs`, "✅ Implementado" no legado | card, quadro "Camada" | aqui (contexto, sem comparar) | calculo-e-totalizacao.md |
| 7 | Habilitação condicional por CST: redução e diferimento (RF-10), desoneração que zera e trava (RF-11), monofasia só no 620 (RF-13, RN-06) | cadastro (regra) | SEM CORRELAÇÃO | — | regra nova, da NT 2025.002; nada equivalente no catálogo | aqui | cadastro.md |
| 8 | Bloco Crédito Presumido: código com lupa sobre `Administracao_CreditoPresumido_IBSCBS` e % do crédito (RF-12) | cadastro | SEM CORRELAÇÃO | — | card, ponto 8: a tabela "existe, mas não há script que a popule"; dev (2678): "13 créditos presumidos" | aqui | cadastro.md |
| 9 | Bloco Imposto Seletivo: checkbox "Tributa IS", CST do IS + `cClassTribIS` em cascata, ad valorem, ad rem, `uTrib` e o aviso de 2027 (RF-20 a RF-23, Task 5) — **o discriminante** | cadastro (tela) | SEM CORRELAÇÃO | — | card: o painel de IS da legado é "só um rótulo — '*IS (Em Desenvolvimento (sefaz) / Não utilizado ainda)*' — **sem campo nenhum atrás**" | aqui | cadastro.md |
| 10 | Gravação: salvar com reforma grava o registro **e** `ReformaTributaria = 1`, na mesma transação (RF-14, Task 3) | processo | COM CORRELAÇÃO (contexto) | `SP_InserirConfiguracaoImposto_ReformaTributaria`, que "já faz o `UPDATE … SET ReformaTributaria = 1`" | card, quadro de SPs | aqui (contexto, sem comparar) | cadastro.md, processo-com-situacao.md |
| 11 | Desligar a reforma (RF-15) e desmarcar "Tributa IS" (RF-24) — **o dev entregou o oposto**: mantém o registro e mantém os campos de IS | processo | SEM CORRELAÇÃO | — | comentário de entrega da 2677, na íntegra acima | aqui | cadastro.md |
| 12 | Persistência e releitura: as três alíquotas, a monofasia e os campos de IS voltam preenchidos na edição (CA-13, CT-04, CT-11) | cadastro | SEM CORRELAÇÃO | — | card (CA-13: "salvar, reabrir e conferir") | aqui | cadastro.md |
| 13 | Ad rem acima de R$ 100,00 com 4 casas, pela tela, em IBS, CBS e IS (CA-16, CT-12, RN-11) | cálculo | SEM CORRELAÇÃO | — | card, RN-11: o `CHECK <= 100` é o defeito corrigido — não há equivalente na legado | aqui | calculo-e-totalizacao.md |
| 14 | Campos obrigatórios da aba e as mensagens do validador do servidor (CT-06, RF-04, RF-05) | cadastro | COM CORRELAÇÃO (contexto) | a trava `formValid` do `Content/js/common.js`, comum a todas as telas da legado, com aviso **toastr** efêmero (~5 s) | catálogo local (card 2955 r1, 2026-12-22, medido) | aqui (contexto, sem comparar) | cadastro.md |
| 15 | Grid: "Código Situação Tributária" e "Classificação Tributária" na linha expandida das configurações de reforma, mantendo ICMS/IPI/PIS/COFINS nas demais (RF-16, Task 6) | consulta | COM CORRELAÇÃO (contexto) | o `_Grid.cshtml` da legado "já faz exatamente essa troca de colunas quando `NovaReformaTributaria` é verdadeiro" | card, Task 6, seção "Referência" | aqui (contexto, sem comparar) | consulta-e-grid.md |
| 16 | Modo "Visualizar" com a aba nova toda bloqueada, inclusive lupas e checkbox de IS (RF-17, Task 6) | cadastro | COM CORRELAÇÃO (contexto) | a tela legada já tem o modo Visualizar nas demais abas | catálogo local (card 2955 r1: "Reabrindo em 'Visualizar' ou em 'Editar'") | aqui (contexto, sem comparar) | cadastro.md |
| 17 | Excluir a configuração inteira: o registro de reforma cai pelo `ON DELETE CASCADE` (CT-07, RN-07) | processo | COM CORRELAÇÃO (contexto) | a exclusão da configuração já existe na legado, com a confirmação "Deseja realmente excluir esta Configuração de Imposto?" | catálogo local (card 2955 r1, 2026-12-22) | aqui (contexto, sem comparar) | cadastro.md |
| 18 | Regressão: configuração **sem** reforma salva exatamente como antes (CA-12, CT-08) | cadastro | COM CORRELAÇÃO (contexto) | a mesma tela, validada ponta a ponta no card 2955 r1 | catálogo local inteiro | aqui (contexto, sem comparar) | cadastro.md |
| 19 | Unidade de negócio da sessão em editar, visualizar, salvar e excluir (RF-19, CT-10 anti-IDOR) — **o dev declarou não implementado** | permissão | COM CORRELAÇÃO (contexto) | a legado carrega a configuração **pelo Id**, sem conferir a unidade — "já era assim antes desta demanda" | comentário de entrega da 2677 | aqui (contexto, sem comparar) | permissoes-e-acesso.md |
| 20 | Regressão fiscal: a NF-e sai igual, sem grupo de IS no XML (CT-09, CT-13, RN-08, RN-10) | fiscal / integração | SEM CORRELAÇÃO | — | card, RN-08: "O motor fiscal ignora esta tabela" | aqui | fiscal-e-integracao.md |

### Partes acrescentadas em 2026-12-27, pela entrega de 24/12

O comentário de entrega de **24/12/2026** (Leonardo Donato, id 3416474) mexeu no escopo em dois pontos. Nenhum deles
muda a **classificação** (segue NOVA), mas os dois acrescentam parte e cenários.

| # | Parte | Tipo | Correlação | Onde na legado | Evidência | Destino | Modelos |
|---|---|---|---|---|---|---|---|
| 21 | **Porte da aba "IBS / CBS / IS" para a tela .NET Core** — o que a r1 registrou como OBS-01 ("combinado para depois") foi entregue: "Vale para a tela legada e para a tela do .NET Core, que agora também tem a aba IBS / CBS / IS" | cadastro (tela) | SEM CORRELAÇÃO | — | a aba da .NET Core **não existia**: medido na r1 (CEN-02, P01 — 3 abas, "Reforma" com 0 ocorrências no HTML). O esqueleto oculto era da legada, não desta tela | aqui | cadastro.md, consulta-e-grid.md, transversal-telas-novas.md |
| 22 | **Cálculo da NF-e a partir de 2027** — alíquotas padrão para item sem reforma cadastrada (IBS 0,05 / 0,05, CBS 10,40), base de cálculo com frete, seguro, outras despesas e desconto e sem ICMS/PIS/COFINS, e o CST 620 fora do grupo comum do IBS/CBS | fiscal / integração | SEM CORRELAÇÃO | — | a legado não calcula IBS/CBS: o card, na RN-08, diz que "o motor fiscal ignora esta tabela", e é exatamente essa premissa que a entrega quebrou | aqui | fiscal-e-integracao.md, calculo-e-totalizacao.md |

### Parte mexida de novo em 2026-12-31, pelo PR 794 (regra corrigida)

O PR **794** ("Hml/danfe simples crystal", Leonardo Donato, merge na `homolog` em 31/12/2026 18:07 UTC, vinculado aos
cards 2072 e 2674) muda `CalculoIbsCbs` no legado e no .NET Core e reescreve a seção 2 do plano
(`Documentacao/plans/2026-12-30-danfe-nt2026010-v110-plan.md`, "Regra definida com o Matheus em 31/12/2026: o
informativo de 0,10%/0,90% deixou de existir, e marcar o CFOP é a escolha do cliente"). O testador: "Houve um ajuste
de regra pq o desenvolvedor tinha feito errado". **Substitui** a regra do comentário de 12:55 no card 2072 no que
diverge (Simples e CFOP não marcado).

| # | Parte | Tipo | Correlação | Onde na legado | Evidência | Destino | Modelos |
|---|---|---|---|---|---|---|---|
| 22 | **Cálculo da NF-e, corrigido em 31/12 (PR 794)** — plano, seção 2: Simples (CRT 1 e 2) e Regime Normal (CRT 3) com CFOP **não marcado**: "Sem IBS/CBS, leiaute atual"; com CFOP **marcado, até 28/02/2027**: "Alíquotas do cadastro no XML, sem somar; leiaute novo com os preços do XML"; **a partir de 01/03/2027**: "Soma ao total (`vNFTot`), à fatura e ao contas a receber". MEI (CRT 4): "Sem IBS/CBS, leiaute atual; a marcação é ignorada". Mais: nota mista (um item marcado basta para o leiaute novo, só os marcados somam); "CFOP marcado com o cadastro inativo ou sem CST bloqueia a transmissão, com a lista dos CFOPs"; NF-e de ajuste (finalidade 3) nunca leva o grupo; `infAdFisco` com o aviso de valores comerciais só na NF-e com imposto cobrado | fiscal / integração | SEM CORRELAÇÃO | — | a legado não calcula IBS/CBS (RN-08). Diferenças para a regra das 12:55: o **Simples marcado passa a levar** o IBS/CBS no XML (sem somar) e o **CFOP não marcado deixa de levar** o informativo de 0,10%/0,90%, também no Regime Normal | aqui | fiscal-e-integracao.md, calculo-e-totalizacao.md |

A parte **21 é tela nova**, e só ela: nela valem os padrões das telas novas e a `qa-responsividade`, que a ressalva
abaixo dispensa para a legada. A parte **22 contraria o card** — a RN-08 ("O cadastro sozinho não muda nota nenhuma")
e a seção "Fora" —, e o próprio dev escreve que a regra da base de cálculo "ainda depende de confirmação do fiscal":
o que divergir ali é **pergunta**, não falha, enquanto o fiscal não responder.

### Partes mexidas em 2026-12-29, pela entrega de 29/12

O comentário de **29/12/2026** (Leonardo Donato, id **3422617**) "substitui a parte de cálculo da NF-e e o passo 6"
do comentário de 24/12, e acrescenta uma regra à tela. Absorvido **na r2**, por decisão do testador (2026-12-29),
porque a rodada ainda não tinha sido publicada. A classificação segue **NOVA**.

| # | Parte | Tipo | Correlação | Onde na legado | Evidência | Destino | Modelos |
|---|---|---|---|---|---|---|---|
| 22 | **Cálculo da NF-e, reescrito em 29/12**: CFOP marcado como "Nova Reforma Tributária" → IBS/CBS pelas alíquotas do cadastro, **somado ao total da nota**; CFOP não marcado → nota **sem** IBS/CBS no XML e no DANFE ("Não existe mais alíquota fixa"); nota com contas a receber e CFOP marcado → transmissão bloqueada com aviso; a base de 2027 (frete, seguro, despesas, menos desconto, ICMS, PIS e COFINS) segue dependendo do fiscal | fiscal / integração | SEM CORRELAÇÃO | — | a legado não calcula IBS/CBS (RN-08). Substitui a descrição de 24/12 desta mesma parte | aqui | fiscal-e-integracao.md, calculo-e-totalizacao.md |
| 23 | **Bloqueio de CSTs na tela**: "CSTs 515, 620, 800, 810 e 811: a tela avisa e não deixa salvar, porque a NF-e ainda não é gerada com eles" — nas duas telas | cadastro (regra) | SEM CORRELAÇÃO | — | regra nova, sem nada na legado. **Contraria o card** no CST 620 (RF-13, CA-06, CT-04: monofasia cadastrável) e no 515 (RF-10: redução e diferimento) | aqui | cadastro.md |

### Parte mexida em 2026-12-31, pela regra nova do cálculo (PR 788, card 2072)

O PR **788** ("Ajuste de layout e novo cálculo de imposto ibscbs", Leonardo Donato, merge na `homolog` em
31/12/2026 02:14, vinculado aos cards 2072 e 2674) **reescreve de novo a parte 22**. A regra vem do comentário do dev
no card **2072** (id **3424963**, 31/12/2026 12:55) — "segue a situação do DANFE da NT 2026.010 (v1.10), que subiu
junto com o cálculo do IBS/CBS do card 2674" — e do plano versionado no PR
(`Documentacao/plans/2026-12-30-danfe-nt2026010-v110-plan.md`, seção 2). O testador confirmou que a regra mudou
("Fizemos alguma atualização na regra"; "ele comentou no card 2072 … que é em conjunto com esse do IBS/CBS/IS").

| # | Parte | Tipo | Correlação | Onde na legado | Evidência | Destino | Modelos |
|---|---|---|---|---|---|---|---|
| 22 | **Cálculo da NF-e, reescrito em 31/12**: "CFOP não marcado como Nova Reforma Tributária: leiaute e total continuam como em produção"; "CFOP marcado (Regime Normal): leiaute novo, com as alíquotas do cadastro nos quadros de IBS/CBS"; "Simples e MEI: a nota sai sem IBS/CBS, mesmo com o CFOP marcado"; "O IBS/CBS só soma ao total a partir de 01/03/2027. Até lá, aparece nos quadros e o total não muda". O plano acrescenta: nota mista (só o item marcado leva as alíquotas do cadastro), nota agrupada sem perder o IBS/CBS, e a data de início em parâmetro do servidor (`IbsCbs:DataInicioCobranca`, padrão 2027-03-01) | fiscal / integração | SEM CORRELAÇÃO | — | a legado não calcula IBS/CBS (RN-08). Substitui a descrição de 29/12 desta mesma parte: **deixa de somar ao total** em 2026 e **deixa de valer para o Simples** | aqui | fiscal-e-integracao.md, calculo-e-totalizacao.md |

O **leiaute do DANFE** (canhoto, fatura, código do produto, rótulos, informações complementares, várias folhas) é do
card **2072**, não deste: aqui só entra o que o DANFE mostra do **IBS/CBS** de uma nota deste card (quadros e total).

Toda parte com tela recebe também `transversal-telas-novas.md` — **com uma ressalva**: a tela é a **legada**, e o
precedente do card 2955 r1 (registrado em `conhecimento/funcionalidades/`) é que, num card cuja entrega está na
própria legado, vale "o card como único oráculo, **sem padrões de tela nova** e sem `qa-responsividade`". A ressalva
vale aqui pelo mesmo motivo; confirmação com o testador no encerramento.

## Conclusão

**NOVA** — nenhuma parte é troca de tela. A User Story não substitui tela nenhuma: ela **liga e amplia uma aba que
já existia oculta** na própria tela de "Configurações de Impostos" (`<li id="li-ibscbs" style="display:none">`),
carrega as tabelas oficiais da SEFAZ e acrescenta um bloco de Imposto Seletivo que **não existia em lugar nenhum** —
na legado o painel de IS era só um rótulo sem campo atrás. As partes **COM CORRELAÇÃO** (4, 5, 6, 10, 14, 15, 16, 17,
18, 19) ficam registradas **como contexto**: a legado tinha o esqueleto escondido e o back-end pronto, o que explica
por que a entrega coube lá — mas o esperado de cada cenário vem do **card**, nunca da legado.

O que foi conferido:

- **Catálogo do qa-gcpro** (`padroes-legado/`) — `buscar_par_legado.py --termos "configuração de impostos,reforma
  tributária,IBS,CBS,imposto seletivo,CST,classificação tributária,crédito presumido,monofasia,ad rem"`: **nenhum
  resultado para esta tela**. O único acerto é `parametros-unidade-negocio.md:36` ("Controla Classificação
  Tributária"), que é **outra** funcionalidade — nome parecido, não correlação. A tela de Configuração de Impostos
  **nunca passou por paridade**.
- **Catálogo local** (`conhecimento/funcionalidades/campos-fiscais-00-na-configuracao-de-impostos.md`) — a mesma
  tela, medida na homolog em 2026-12-22 (card 2955 r1): abas, obrigatórios, máscaras, iCheck, toastr efêmero, massa
  útil e a aba "IBS / CBS / IS" já funcionando. É a base de partida desta rodada.
- **Estado do qa-gcpro:** `C:\Users\Matheus Nascimento\qa-gcpro`, `main`, `68062fde`, **em dia com o remoto**.
- **`evolucao/aprendizados.md`:** nenhuma regra promovida e nenhum fato de terreno próprio até agora. Débito de
  cobertura relevante para este card: **celular físico (2 rodadas)** e **integração externa real (1 rodada)** — esta
  última cai direto no escopo dos CT-09 e CT-13, que transmitem NF-e.

Nenhuma parte ficou **A CONFIRMAR**. Ressalvas que viram cenário ou CONF e não mudam a classificação:

1. **A entrega está na tela legada, não no .NET Core** (RN-09 e a seção "Fora" dizem o contrário; o dev escreve "ver
   a US" em três tasks). Divergência card × entrega: **CONF**, decisão do testador.
2. **RF-15 e RF-24 entregues ao contrário** por decisão do dev (mantém o registro e mantém os campos de IS), o que
   deixa o **SELECT nº 4 do card com 1 linha** em homologação — e o CA-07/CA-08 pedem "deve voltar vazio".
3. **RF-08 com fórmula diferente** (`× (1 − %dif)` em vez de `− %dif`).
4. **RF-10 com lista fechada** (redução em 200, 222 e 515; diferimento em 510 e 515) ante "200, 222, 510, 515 e
   afins".
5. **RF-19 não implementado**, declarado pendência pelo dev — e o **CT-10 (anti-IDOR)** depende dele.
6. **RF-25 não executável**: a SEFAZ não publicou as tabelas de IS, então o CST do IS nasce sem opção e o **CT-11
   fica sem pré-condição** ("Tabelas oficiais de IS carregadas").
7. **170 `cClassTrib`** entregues ante "~164" no card — número aproximado no card, provável não-achado.
8. **Crédito presumido com duas aplicações** (ponto 4 das dúvidas, **em aberto**): sem decisão, o que parecer errado
   é CONF, não falha.
9. **Task 6 (2680) sem comentário de entrega** — não há relato do dev para o grid e o modo Visualizar.

## Histórico

- 2026-12-23 — triagem aberta por Matheus Nascimento, a pedido ("teste a user story e todas as tasks, os cenários do
  card 2674").
- 2026-12-23 — `git fetch`: `main` em dia com o remoto (0 à frente, 0 atrás). `qa-gcpro` em `68062fde`, em dia.
- 2026-12-23 — card 2674 lido no Azure DevOps (só leitura) com `expand=Relations`, os 2 comentários da User Story e
  as 6 tasks filhas (2675 a 2680) com os 6 comentários de entrega delas (a 2680 não tem nenhum).
- 2026-12-23 — busca de correlação: sem resultado para esta tela no `padroes-legado/` do qa-gcpro; um resultado no
  catálogo local (card 2955 r1, a mesma tela).
- 2026-12-23 — classificação **NOVA**, rota `qa-funcionalidade-nova`. Confirmação não contestada (passo 6 da
  `qa-triagem-legado`: NOVA sem parte A CONFIRMAR segue direto).
- 2026-12-23 — a rodada **r1-2026-12-22** do card **2675** (Task 1) ficou com a triagem gravada e os 22 cenários de
  banco montados, **sem nenhum executado**. Como o pedido agora é a User Story inteira, a Task 1 entra **nesta**
  rodada; o `consultas-banco.sql` de lá é reaproveitado no passo a passo de SQL. A pasta do 2675 fica como está, de
  registro.
- 2026-12-23 — `atrito:` a tabela de tipos do passo 4 da triagem não tem a linha **banco** (migração de esquema,
  carga de tabela oficial). Mesmo atrito já anotado no card 2675 r1 — repetição em duas rodadas seguidas, candidato
  a MODELO no encerramento.
- 2026-12-23 — `atrito:` a triagem não tem campo para **onde a entrega foi feita** (legado × .NET Core) quando isso
  contraria o card. Coube em "Partes da funcionalidade" e virou CONF, mas é informação estrutural da rodada: entra
  como candidato no encerramento.
- 2026-12-27 — copiada da r1-2026-12-23-matheus-nascimento para a r2: rever só se o card mudou (critério novo, escopo do dev).
- 2026-12-27 — comentário de entrega novo lido no card (id **3416474**, Leonardo Donato, 24/12/2026, só leitura):
  as três falhas da r1 corrigidas nas **duas** telas, a tabela oficial do IS publicada pela SEFAZ em 18/12/2026
  (Informe Técnico 2026.004) e carregada em homologação, e o **cálculo da NF-e a partir de 2027** incluído na
  entrega.
- 2026-12-27 — `triagem corrigida:` **duas partes novas**, 21 (porte da aba para a tela .NET Core) e 22 (cálculo da
  NF-e a partir de 2027), com os cenários CEN-84 a CEN-103 e CEN-104 a CEN-107. A classificação segue **NOVA**:
  nenhuma das duas é troca de tela — a aba da .NET Core não existia lá (medido na r1), e o cálculo da nota não
  existe na legado.
- 2026-12-27 — escopo da rodada decidido pelo testador: **as duas telas** (a legada, onde as três falhas foram
  registradas, e a .NET Core, que o card manda) e **os CT-09 e CT-13 testados** por passo a passo, com emissão e
  transmissão de NF-e em homologação. Isso reverte, para esta rodada, o "só legado" de 2026-12-23 e torna a
  ressalva da `qa-responsividade` válida **só para a legada**.
- 2026-12-27 — `atrito:` a tabela de tipos do passo 4 da triagem continua sem a linha **banco**; terceira rodada
  seguida (2675 r1, 2674 r1 e 2674 r2) com a parte de migração e carga alojada em "parâmetro".
- 2026-12-29 — comentário de entrega novo lido no card (id **3422617**, Leonardo Donato, 29/12/2026, só leitura,
  pelo Azure CLI da máquina): o cálculo da NF-e foi reescrito e entrou uma regra que bloqueia os CSTs 515, 620,
  800, 810 e 811 na tela. Absorvido na r2, por decisão do testador.
- 2026-12-29 — `triagem corrigida:` parte **22** reescrita (o cálculo vale desde já, pela marcação do CFOP, e a
  nota sem marcação sai sem IBS/CBS) e parte **23** nova (bloqueio de CSTs), as duas SEM CORRELAÇÃO. A
  classificação segue **NOVA**.
- 2026-12-31 — copiada da r2-2026-12-27-matheus-nascimento para a r3: rever só se o card mudou (critério novo, escopo do dev).
- 2026-12-31 — card 2674 relido (só leitura): descrição e critérios **sem mudança** desde a r2; comentário novo do
  dev (id **3424283**, 30/12 18:41) com os ajustes da r2 (PR **783**, merge na `homolog` em 31/12 01:23) e as
  respostas às OBS-02 e OBS-03 da r2. O PR **788** (merge em 31/12 02:14) traz a regra nova do cálculo, descrita no
  comentário do dev no card **2072** (id **3424963**, 31/12 12:55).
- 2026-12-31 — `triagem corrigida:` parte **22** reescrita pela terceira vez (regra por regime do emitente e pela
  data de início da cobrança, 01/03/2027). Segue SEM CORRELAÇÃO; a classificação segue **NOVA**. O leiaute do DANFE
  fica com o card 2072.
- 2026-12-31 — `triagem corrigida:` parte **22** reescrita pela quarta vez, pelo PR **794** (merge 18:07 UTC) e pelo
  testador ("Houve um ajuste de regra pq o desenvolvedor tinha feito errado"): Simples marcado leva o IBS/CBS no XML
  sem somar; CFOP não marcado sai sem IBS/CBS em qualquer regime; MEI ignora a marcação. Segue SEM CORRELAÇÃO; a
  classificação segue **NOVA**.
