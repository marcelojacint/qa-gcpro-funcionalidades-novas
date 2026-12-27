# Triagem de correlação com a legado — card 3043 · aba Esquadrias na Linha

| Campo | Valor |
|---|---|
| Card | 3043 |
| Funcionalidade | aba Esquadrias na Linha |
| Tela | Comercial > Desenvolvimento de Produtos > Linha |
| Tipo do card | Task (filha da User Story #3040) |
| Responsável (dev) | Rodrigo Diniz |
| Testador | Matheus Nascimento |
| Data | 2026-12-27 |
| Rodada | r2 |
| Status | CONFIRMADA |
| Classificação | NOVA |
| Rota | qa-funcionalidade-nova |
| Confirmada por | Matheus Nascimento, 2026-12-23 (não contestada — NOVA sem parte A CONFIRMAR) |

## O card

- **Título:** "[Task 3] [Comercial] Aba Esquadrias no cadastro de Linha"
- **Coluna no board:** State `Resolved` (Sprint 2); o board deste projeto não usa `System.BoardColumn`
- **Discriminante:** a barra de abas na janela de Linha, com a aba **"Esquadrias"** em último lugar, numa unidade do
  segmento ESQUADRIAS. O próprio card diz que "o `_Form.cshtml` desta tela **não tem abas hoje**", e o card 3041 r1
  confirmou que "nenhuma aba 'Esquadrias' aparece em Matéria-Prima, Linha, Etapa ou Parâmetros". O card 3042 r1 já
  viu na homolog os campos `esq-perfil-contramarco`, `esq-desconto-largura`, `esq-desconto-altura`,
  `esq-acrescimo-arremate` e `esq-margem-lucro` — a entrega já está no ambiente.

### Critérios de aceite

O card não tem campo de critérios de aceite preenchido: traz **"Critérios de verificação"** (10 itens),
**"Cenários de teste"** (CT-11 a CT-15) e as **Regras aplicáveis**, colados na íntegra e numerados abaixo.

**Critérios de verificação (CV), verbatim:**

1. [ ] "Tabela complementar criada, com FK e script idempotente"
2. [ ] "`Comercial_Linha` **não** foi alterada"
3. [ ] "Formulário com abas, a aba *Esquadrias* em último lugar nas duas listas, sob o mesmo `@if`"
4. [ ] "Combo de perfil de contramarco carregado só quando a aba aparece"
5. [ ] "DTO limpo no servidor quando a unidade não é do segmento"
6. [ ] "Salvar sem preencher nada na aba continua válido"
7. [ ] "As três travas de exclusão de Linha (grupo, catálogo e cliente) continuam valendo com as mesmas mensagens"
8. [ ] "Registrado no card, para virar item próprio, que a tela resolve a Linha sem filtrar o grupo econômico"
9. [ ] "Os quatro ícones de ajuda, com o texto verbatim, e um só ícone no par largura/altura do desconto do
   contramarco"
10. [ ] "Nenhum ícone nos campos de cima do modal, e a frase cinza do fim do bloco preservada"

**Regras aplicáveis (RF/RN), verbatim:**

- **RF-03** — "A tela de Linha deve ter uma aba *Esquadrias* com: perfil de contramarco padrão, desconto do
  contramarco em largura e em altura, acréscimo do arremate e margem de lucro."
- **RN-01** — "A aba *Esquadrias* só aparece quando a unidade de negócio pertence ao segmento *Esquadrias*."
- **RN-02** — "Para unidade de qualquer outro segmento, e para unidade sem segmento, as quatro telas devem ficar
  **idênticas** às de hoje: nenhuma aba, nenhum campo, nenhuma coluna de grid, nenhum filtro e nenhuma mensagem nova."
- **RN-03** — "Dado já gravado nos campos de esquadria **permanece gravado** quando a unidade sai do segmento. Ele
  some da tela, não do banco, e volta a aparecer se a unidade for marcada de novo."
- **RN-05** — "Todos os campos novos são **opcionais**. Salvar qualquer um dos quatro cadastros sem preencher nenhum
  campo de esquadria continua válido, inclusive para unidade do segmento Esquadrias."
- **RN-06** — "Nenhuma regra de negócio existente nas quatro telas muda: as validações, as travas de exclusão e as
  mensagens atuais continuam as mesmas."

**Cenários de teste do card (CT), verbatim:**

- **CT-11 — A aba aparece e grava.** "1. Na unidade de esquadrias, abrir Comercial > Desenvolvimento de Produtos >
  Linha e editar uma linha. 2. Preencher os cinco campos da aba *Esquadrias* e salvar; reabrir." — **Esperado:**
  "aba presente, valores gravados e relidos iguais."
- **CT-12 — A tela de quem não é de esquadrias está intacta.** "1. Na unidade de outro cliente, abrir cadastro e
  edição de linha." — **Esperado:** "nenhuma aba e nenhum campo novo; a tela se comporta como antes. Conferir no
  inspetor que a aba não é renderizada."
- **CT-13 — O dado sobrevive à saída do segmento.** "1. Tirar o segmento da unidade, abrir a linha e salvar sem
  mexer em nada. 2. Marcar a unidade de novo e reabrir." — **Esperado:** "os cinco valores permanecem."
- **CT-14 — Salvar vazio.** "1. Cadastrar uma linha nova sem tocar na aba *Esquadrias*." — **Esperado:** "grava
  normalmente, sem mensagem de obrigatório."
- **CT-15 — Não regressão do cadastro atual.** "1. Repetir o que a tela já fazia: nome vazio, nome com mais de 50
  caracteres, nome duplicado, e exclusão de linha vinculada a grupo, a catálogo e a cliente." — **Esperado:** "as
  mesmas mensagens de antes."

**Texto verbatim dos quatro ícones de ajuda** (padrão `<i class="fas fa-circle-info"></i>` com `uk-tooltip`, **à
direita do rótulo**, texto no próprio `title`, em português e sem HTML; o card manda conferir palavra por palavra):

1. **Perfil de contramarco padrão:** "Perfil usado no contramarco desta linha. Entra no item só quando o orçamento é
   'Com Contramarco', e sempre na cor natural."
2. **Desconto do contramarco** — **um ícone só**, no rótulo do par largura/altura: "Quanto a esquadria fica menor que
   o vão. Com contramarco, a esquadria é a medida digitada menos este desconto. Em porta, a altura costuma descontar
   menos que a largura."
3. **Acréscimo do arremate (mm):** "O arremate é maior que a esquadria: a medida digitada mais este valor, cortado a
   45°."
4. **Margem de lucro:** "A linha pode ter margem própria. Em 'Usa a margem geral', vale a margem dos Parâmetros da
   Unidade de Negócio."

Mais, verbatim: "**Nenhum campo de cima do modal recebe ícone** — Linha, Unidade de Negócio, Forma de Pagamento,
Classificação e Prazo ficam como estão"; e a frase cinza do fim do bloco ("Estes são os valores padrão da linha. Cada
tipologia pode sobrescrevê-los na aba Opções.") "**continua onde está** — só a Matéria-Prima perde texto cinza".

### Relato do dev e comentários

Comentário de entrega de **Rodrigo Diniz, 2026-12-22 15:31** (id 3411896), na íntegra:

> **Aba Esquadrias na Linha: pronto para validar em homologação**
>
> **Onde testar:** Comercial > Desenvolvimento de Produtos > Linha, aba Esquadrias, em uma unidade do segmento
> ESQUADRIAS. Testei na ALUMINIO TESTE.
>
> **O que mudou:** a janela ganhou as abas Dados e Esquadrias, com perfil de contramarco padrão, desconto do
> contramarco (largura e altura), acréscimo do arremate e margem de lucro ("Usa a margem geral" ou margem própria).
> Fora do segmento, a tela continua igual, e salvar por lá não apaga os dados de Esquadrias.
>
> **Exclusões com mensagem própria:**
> - Linha com matéria-prima vinculada: "Existe uma matéria-prima vinculada a esta linha, verifique." (já sem a crase
>   que você apontou na 3042)
> - Banho com matéria-prima vinculada: "Existe uma matéria-prima vinculada a este banho, verifique."
> - Matéria-prima usada como contramarco: "Existe uma linha vinculada a esta matéria-prima, verifique."
>
> **Banco:** script `20261221_LinhaEsquadrias.sql` aplicado em homologação. Falta em produção, antes de o código subir.
>
> **Cenários testados em homologação:**
> - CT-11, preencher, salvar e reabrir: ok
> - CT-12, unidade de outro segmento sem a aba: ok
> - CT-13, salvar a linha numa unidade fora do segmento, com os dados mantidos: ok
> - CT-14, salvar sem preencher a aba: ok
> - CT-15, nome vazio e nome repetido: ok; tela em 360px: ok
> - As 3 exclusões acima: ok, e a matéria-prima volta a ser excluída depois de tirada da linha
>
> **Diferenças para o protótipo e o card:**
> - "Perfil de arremate padrão" está no protótipo, mas não no card. Segui o card e ficou fora.
> - Item 6 do card, para virar card próprio: a tela Linha carrega, atualiza e exclui a linha só pelo id, sem conferir
>   o grupo econômico. É falha anterior a esta entrega e não foi corrigida aqui.

Não há comentário de QA anterior no card. Rodadas anteriores deste repositório na mesma User Story #3040: **3041 r1**
(Task 1, segmento e regra de exibição, APROVADO em 2026-12-21) e **3042 r1** (Task 2, aba na Matéria-Prima, CONFORME
em 2026-12-21). Os catálogos `conhecimento/funcionalidades/segmento-esquadrias-e-regra-de-exibicao-da-aba.md` e
`aba-esquadrias-na-materia-prima.md` são o ponto de partida daqui.

**Herança da 3042:** o dev declarou lá como **pendente** — "excluir uma Linha ou um Banho em uso na aba é barrado,
mas com erro genérico. A mensagem será feita na 3043" — e o card 3042 r1 registrou **OBS-01**, a crase indevida em
"Existe uma Matéria-Prima vinculada à esta linha, verifique.". As três mensagens do comentário de entrega acima são a
resposta a esses dois itens: entram como escopo desta rodada, por declaração do dev.

### O que o card exclui

- **`Comercial_Linha`** — "não alterar". Mudança de coluna ali é falha, não escopo.
- **`_Grid.cshtml` e `Index.cshtml` da Linha** — "não alterar": grid, filtros e paginação não são escopo; mudança
  ali é falha.
- **O escopo de grupo econômico da tela** (item 6 do "O que fazer") — "Não corrigir, nesta task". A tela resolve a
  Linha pela chave primária sem filtrar o grupo econômico; é falha anterior à entrega e **não reprova aqui**. O card
  pede só que fique registrado, e o CV-8 cobra esse registro.
- **"Perfil de arremate padrão"** — está no protótipo, não no card; o dev o deixou fora, seguindo o card. Não é
  ausência a reprovar.
- **Produção** — o script `20261221_LinhaEsquadrias.sql` ainda não foi aplicado lá, por declaração do dev; produção
  é só leitura para o QA.
- **Tasks 2, 4 e 5** (Matéria-Prima, Parâmetros, Etapa) — "Sem dependência das Tasks 2, 4 e 5". A aba das outras
  telas não é desta rodada; a Task 2 já foi validada em 3042 r1.

## Partes da funcionalidade

| # | Parte | Tipo | Correlação | Onde na legado | Evidência | Destino | Modelos |
|---|---|---|---|---|---|---|---|
| 1 | Aba *Esquadrias* na Linha: os cinco campos de RF-03 (perfil de contramarco padrão, desconto em largura e em altura, acréscimo do arremate, margem de lucro), gravar e reler (CT-11) | cadastro | SEM CORRELAÇÃO | — | `padroes-legado/linha.md` (qa-gcpro) lista **todos** os campos da legado — "Linha", "Ativo", "Unidade de Negócio", "Forma Pagamento", "Classificação", "Prazo" — e nenhum é de esquadria; os conceitos (contramarco, arremate, perfil) nasceram no módulo de esquadrias (card 3041 r1) | aqui | `cadastro.md`, `transversal-telas-novas.md` |
| 2 | Regra de exibição da aba pelo segmento da unidade (RN-01, RN-02, CT-12), inclusive a aba **não renderizada** fora do segmento | parâmetro | SEM CORRELAÇÃO | — | o segmento ESQUADRIAS nasceu no card 3041 (triagem SEM CORRELAÇÃO, confirmada pelo catálogo e pelo testador); `conhecimento/funcionalidades/segmento-esquadrias-e-regra-de-exibicao-da-aba.md` | aqui | `parametro-e-configuracao.md`, `transversal-telas-novas.md` |
| 3 | Reestruturação da janela em abas: barra `uk-tab` nova, aba dos dados de hoje e *Esquadrias* em último lugar nas duas listas (CV-3) | cadastro | COM CORRELAÇÃO | Comercial > Desenv. de Produtos > Linha | a janela de Linha **já é a tela nova** e sua paridade com a legado já foi encerrada **CONFORME** no card 238 r2 (`qa-gcpro/validacoes/238-linha/r2-2026-12-16-victormsl/relatorio.md`) — este card só reorganiza em abas o que já existe; **não é troca de tela** | aqui (contexto, sem comparar) | `transversal-telas-novas.md`, `cadastro.md` |
| 4 | Dado de esquadria sobrevive à saída do segmento (RN-03, CT-13) | cadastro | SEM CORRELAÇÃO | — | regra criada por este card; a legado não tem o dado (`padroes-legado/linha.md`) | aqui | `cadastro.md` |
| 5 | Campos novos opcionais: salvar a aba vazia, no cadastro e na edição (RN-05, CT-14, CV-6) | cadastro | SEM CORRELAÇÃO | — | regra criada por este card, sobre campos que a legado não tem | aqui | `cadastro.md` |
| 6 | Margem de lucro da linha: rádios "Usa a margem geral" / margem própria e o campo `esq-margem-lucro` | cálculo | COM CORRELAÇÃO | Administração > Parâmetros - Unidade de Negócio (aba "Compras", "Tipo Margem de Lucro") | `padroes-legado/parametros-unidade-negocio.md:30` (qa-gcpro) e o próprio texto do ícone 4 do card ("vale a margem dos Parâmetros da Unidade de Negócio") — a margem **por linha** é nova; o fallback aponta para um parâmetro que já existe | aqui (contexto, sem comparar) | `cadastro.md`, `parametro-e-configuracao.md` |
| 7 | Os quatro ícones de ajuda, texto verbatim, à direita do rótulo, **um só** no par largura/altura; nenhum ícone nos cinco campos de cima do modal; frase cinza do fim do bloco preservada (CV-9, CV-10) | cadastro | SEM CORRELAÇÃO | — | padrão das telas novas (ajuste de homologação #295, os "i" de NCM e Origem do Produto de Consumo), citado pelo próprio card; a legado não tem tooltip de ajuda (`padroes-legado/linha.md` não cita nenhum) | aqui | `transversal-telas-novas.md` |
| 8 | Não regressão do cadastro de Linha: nome vazio, nome com mais de 50 caracteres, nome duplicado (RN-06, CT-15) | cadastro | COM CORRELAÇÃO | Comercial > Desenv. de Produtos > Linha | `padroes-legado/linha.md` tem os limites e as mensagens da legado ("O preenchimento do campo “Linha” é obrigatório.", 50 caracteres), e a paridade foi CONFORME no card 238 r2 — mas aqui o esperado é "o mesmo de **antes da entrega**", não "o mesmo da legado" | aqui (contexto, sem comparar) | `cadastro.md`, `transversal-telas-novas.md` |
| 9 | As três travas de exclusão de Linha (grupo, catálogo e cliente) com as mesmas mensagens (CV-7, CT-15) | cadastro | A CONFIRMAR → SEM CORRELAÇÃO | — | `padroes-legado/linha.md` deixa em "Ainda não visto" justamente "o que a legado faz com um nome repetido e com a exclusão de uma linha em uso" — o catálogo **não** tem as mensagens; o esperado vem do card ("as mesmas mensagens de antes") e do estado de hoje da homolog, não da legado | aqui (contexto, sem comparar) | `cadastro.md` |
| 10 | Mensagens próprias de exclusão herdadas da 3042: linha com matéria-prima vinculada, banho com matéria-prima vinculada e matéria-prima usada como contramarco — inclusive a correção da crase (OBS-01 do 3042 r1) | cadastro | SEM CORRELAÇÃO | — | declaradas pelo dev no comentário de entrega como a resposta à pendência que ele deixou na 3042; mensagens de telas novas, sem equivalente na legado | aqui | `cadastro.md`, `transversal-telas-novas.md` |
| 11 | Combo de perfil de contramarco (referência a matéria-prima) carregado só quando a aba aparece (CV-4) | cadastro | SEM CORRELAÇÃO | — | exigência de implementação criada por este card (dependência nova Comercial → Almoxarifado) | aqui | `transversal-telas-novas.md`, `cadastro.md` |
| 12 | Limpeza dos campos de esquadria no DTO, no servidor, quando a unidade não é do segmento (CV-5) | permissão | SEM CORRELAÇÃO | — | defesa contra POST forjado, criada por este card | aqui (fora do olhar do usuário — ver Conclusão) | `permissoes-e-acesso.md` |
| 13 | Banco: tabela complementar 1:1 com FK para `Almoxarifado_MateriaPrima`, script idempotente, `Comercial_Linha` intacta (CV-1, CV-2) | cadastro | SEM CORRELAÇÃO | — | estrutura de banco criada por este card | aqui (depende de acesso ao banco — passo a passo para o testador) | `cadastro.md` |
| 14 | Registro no card de que a tela resolve a Linha sem filtrar o grupo econômico, para virar item próprio (CV-8) | cadastro | SEM CORRELAÇÃO | — | o card pede o registro, não a correção; o dev o fez no comentário de entrega (conferência documental, não teste de produto) | aqui (conferência documental) | — |

## Conclusão

**NOVA** — nenhuma parte é troca de tela da legado. A janela de Linha **já é a versão nova** e a comparação dela com
a legado já foi feita e encerrada **CONFORME** no card 238 r2 do qa-gcpro (2026-12-16): este card só acrescenta a aba
*Esquadrias* e reorganiza em abas o que já estava lá. Nada aqui volta para a `qa-paridade-legado`.

Nenhuma parte ficou **A CONFIRMAR** ao fim da triagem. A parte 9 (travas de exclusão) nasceu `A CONFIRMAR` por o
catálogo não ter as mensagens da legado, e resolveu-se como `SEM CORRELAÇÃO` **para efeito de oráculo**: o card diz
"as mesmas mensagens de antes", o que remete ao estado de hoje da homolog, não à legado — o cenário mede a não
regressão, não a paridade. As quatro partes `COM CORRELAÇÃO` (3, 6, 8 e, por contexto, 9) ficam registradas e o
esperado delas nunca é "igual à legado".

O que esta triagem conferiu e o que não:

- **Conferido:** o catálogo do qa-gcpro (`padroes-legado/`, 67 arquivos) pelos termos "linha, contramarco, arremate,
  margem de lucro, esquadrias, prazo de pagamento, classificação" e, direto, `padroes-legado/linha.md` (tela
  catalogada, cards 238 r1 e r2) e `parametros-unidade-negocio.md`; o catálogo local
  (`conhecimento/funcionalidades/`, três funcionalidades); o card e o comentário de entrega do dev; a validação de
  paridade `238-linha` (r2 CONFORME).
- **Não conferido:** a legado no navegador — não foi aberta. Não fez falta: diferente da Task 2, **esta tela tem
  catálogo** (`padroes-legado/linha.md`), com os campos, filtros, grid, botões e mensagens da legado confirmados em
  duas rodadas, e nenhum deles é de esquadria.
- **Lacuna do catálogo:** `padroes-legado/linha.md` deixa em "Ainda não visto" o nome repetido e a exclusão de linha
  em uso na legado — por isso a parte 9 se apoia no card e no estado de hoje da homolog. Para o oráculo desta
  validação isso não pesa (não se compara com a legado aqui), mas registra por que a parte 9 não tem evidência de
  catálogo.
- **qa-gcpro em dia** com o remoto no momento da triagem (HEAD `0b37edff`, 2026-12-22).

### Ambiente: o que a 3042 r1 já descobriu

A unidade onde o dev testou, **ALUMINIO TESTE**, é do grupo "GCPro Demonstração" e **não é alcançável** pelo login do
QA. A 3042 r1 resolveu o impasse com a unidade **REPUBLICA INDUSTRIA DE ESQUADRIAS** (id 149, login `admin44`,
segmento ESQUADRIAS, menu completo) — é por ali que esta rodada começa. A **MN VARIEDADES** (`admin1`) continua com o
menu lateral vazio ("Nenhum item encontrado"), e a tela só se alcança por URL direta. Massa já pronta na REPUBLICA,
do 3042 r1: a matéria-prima "QA MP DUPLO MINÚSCULO" (inativa, presa por movimentação) e o tipo "QA ESQUADRIAS 3042" —
a matéria-prima serve de candidata a perfil de contramarco.

## Histórico

- 2026-12-23 — triagem aberta por Matheus Nascimento.
- 2026-12-23 — classificada **NOVA** (14 partes, nenhuma A CONFIRMAR ao fim), rota `qa-funcionalidade-nova`.
  Confirmação não contestada, pela exceção da skill para NOVA sem parte A CONFIRMAR.
- 2026-12-23 — a parte 9 nasceu `A CONFIRMAR` e fechou como `SEM CORRELAÇÃO`: o catálogo da legado não tem as
  mensagens de exclusão de linha em uso, e o oráculo do card é o estado de hoje da homolog.
- 2026-12-23 — proveito do catálogo: diferente da Task 2 (3042 r1, sem `materia-prima.md`), a tela de Linha **tem**
  `padroes-legado/linha.md`, o que dispensou abrir a legado e deu evidência direta de que nenhum campo da legado é de
  esquadria.
- 2026-12-27 — copiada da r1-2026-12-23-matheus-nascimento para a r2: rever só se o card mudou (critério novo, escopo do dev).
