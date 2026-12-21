# Triagem de correlação com a legado — card 3042 · aba Esquadrias na Matéria-Prima

| Campo | Valor |
|---|---|
| Card | 3042 |
| Funcionalidade | aba Esquadrias na Matéria-Prima |
| Tela | Estoque > Cadastros > Matéria-Prima |
| Tipo do card | Task (filha da User Story #3040) |
| Responsável (dev) | Rodrigo Diniz |
| Testador | Matheus Nascimento |
| Data | 2026-12-21 |
| Rodada | r1 |
| Status | CONFIRMADA |
| Classificação | NOVA |
| Rota | qa-funcionalidade-nova |
| Confirmada por | Matheus Nascimento, 2026-12-21 (não contestada — NOVA sem parte A CONFIRMAR) |

## O card

- **Título:** "[Task 2] [Estoque] Aba Esquadrias no cadastro de Matéria-Prima"
- **Coluna no board:** State `Resolved` (Sprint 2); o board deste projeto não usa `System.BoardColumn`
- **Discriminante:** a barra de abas na janela da Matéria-Prima, com a aba **"Esquadrias"** em último lugar, numa
  unidade do segmento ESQUADRIAS. Hoje, antes da entrega, a janela é "um corpo linear de pares rótulo/campo" (card)
  e o card 3041 r1 confirmou que "nenhuma aba 'Esquadrias' aparece em Matéria-Prima, Linha, Etapa ou Parâmetros".

### Critérios de aceite

O card não tem campo de critérios de aceite preenchido: traz **"Critérios de verificação"** (11 itens) e
**"Cenários de teste"** (CT-05 a CT-10), colados na íntegra e numerados abaixo, mais as **Regras aplicáveis**.

**Critérios de verificação (CV):**

1. [ ] Tabela complementar criada, com FKs e script idempotente em `scripts/Modelagem/`
2. [ ] `Almoxarifado_MateriaPrima` e as três procedures dela **não** foram alteradas
3. [ ] Formulário com abas, a aba *Esquadrias* em último lugar nas duas listas, sob o mesmo `@if`
4. [ ] Os oito campos respeitam o modo somente leitura do Visualizar
5. [ ] Combos de linha e de cor carregados só quando a aba aparece
6. [ ] DTO limpo no servidor quando a unidade não é do segmento
7. [ ] Salvar sem preencher nada na aba continua válido
8. [ ] Nenhuma mudança no grid, nos filtros e nas validações que já existiam
9. [ ] Teste de controller criado para a tela
10. [ ] Os nove ícones de ajuda, com o texto verbatim, à direita do rótulo, e o texto cinza removido de Código,
    Linha, Cor e Espessura
11. [ ] Nenhum ícone de ajuda na aba Dados, e nenhum rótulo desalinhado em 768 px e 360 px

**Regras aplicáveis (RF/RN), verbatim:**

- **RF-02** — "A tela de Matéria-Prima deve ter uma aba *Esquadrias* com: código do fabricante, linha, peso em
  kg/m, método de preço (Kilo ou Barra), tamanho da barra, preço da barra, cor e espessura."
- **RN-01** — "A aba *Esquadrias* só aparece quando a unidade de negócio pertence ao segmento *Esquadrias*."
- **RN-02** — "Para unidade de qualquer outro segmento, e para unidade sem segmento, as quatro telas devem ficar
  **idênticas** às de hoje: nenhuma aba, nenhum campo, nenhuma coluna de grid, nenhum filtro e nenhuma mensagem nova."
- **RN-03** — "Dado já gravado nos campos de esquadria **permanece gravado** quando a unidade sai do segmento. Ele
  some da tela, não do banco, e volta a aparecer se a unidade for marcada de novo."
- **RN-05** — "Todos os campos novos são **opcionais**. Salvar qualquer um dos quatro cadastros sem preencher nenhum
  campo de esquadria continua válido, inclusive para unidade do segmento Esquadrias."
- **RN-06** — "Nenhuma regra de negócio existente nas quatro telas muda: as validações, as travas de exclusão e as
  mensagens atuais continuam as mesmas."

**Cenários de teste do card (CT):**

- **CT-05 — A aba aparece e grava.** "1. Na unidade de esquadrias, abrir Estoque > Cadastro > Matéria-Prima e editar
  um registro. 2. Abrir a aba *Esquadrias*, preencher os oito campos, salvar. 3. Reabrir o registro." —
  **Esperado:** "aba presente, valores gravados e relidos iguais."
- **CT-06 — A tela de quem não é de esquadrias está intacta.** "1. Trocar para a unidade de outro cliente e abrir a
  mesma tela. 2. Abrir cadastro, edição e visualização." — **Esperado:** "nenhuma aba, nenhum campo novo, nenhuma
  coluna nova no grid. A tela se comporta como antes da entrega. Conferir no inspetor que a aba não está apenas
  escondida: ela não é renderizada."
- **CT-07 — O dado sobrevive à saída do segmento.** "1. Com os campos de CT-05 gravados, tirar o segmento da unidade.
  2. Abrir a matéria-prima, salvar sem mexer em nada. 3. Marcar a unidade de novo com o segmento e reabrir o
  registro." — **Esperado:** "no passo 2 a aba não aparece; no passo 3 os mesmos valores estão lá."
- **CT-08 — Salvar vazio.** "1. Na unidade de esquadrias, cadastrar uma matéria-prima nova sem tocar na aba
  *Esquadrias*." — **Esperado:** "grava normalmente, sem mensagem de obrigatório."
- **CT-09 — Visualizar é somente leitura.** "1. Na unidade de esquadrias, abrir a matéria-prima pelo botão de
  visualizar." — **Esperado:** "os oito campos aparecem preenchidos e nenhum deles aceita edição."
- **CT-10 — Não regressão do cadastro atual.** "1. Na unidade de esquadrias, repetir o que a tela já fazia: cadastrar
  com nome duplicado, excluir matéria-prima com movimentação, cadastrar nova e conferir a criação dos estoques por
  unidade." — **Esperado:** "as mesmas mensagens e o mesmo comportamento de antes."

**Texto verbatim dos nove ícones de ajuda** (o card manda conferir palavra por palavra; padrão
`<i class="fas fa-circle-info"></i>` com `uk-tooltip`, **à direita do rótulo**, texto no próprio `title`, em
português e sem HTML):

1. **Usa no módulo de esquadrias:** "Define se o item entra no cálculo de esquadrias e quais campos aparecem aqui.
   Item marcado como 'Não usa' continua normal no estoque."
2. **Código:** "Código do fabricante, como vem no catálogo da linha (ex.: SU-001). É diferente do código interno da
   matéria-prima, que o sistema gera sozinho."
3. **Linha:** "O mesmo código existe em linhas diferentes, com peso e preço próprios. Por isso o cálculo procura o
   perfil por código + linha."
4. **Peso (kg/m):** "Quanto pesa um metro deste perfil. É ele que transforma a medida da peça em quilos — o alumínio
   é vendido por peso."
5. **Método de preço:** "Kilo: o valor sai do peso da peça × preço do kg da cor. Barra: o valor sai da barra fechada,
   mesmo que a peça use só um pedaço."
6. **Tamanho da barra (m):** "Comprimento da barra que o fornecedor entrega. É a base do plano de corte e da lista de
   material para compra."
7. **Preço da barra (R$):** "O fornecedor costuma cotar por barra. O sistema converte para R$/kg, que é o que o
   cálculo usa."
8. **Cor:** "Preencha quando o estoque do perfil é controlado separado por cor. O mesmo código e linha pode ter um
   item por cor."
9. **Espessura (mm):** "É o valor que as condições das tipologias leem na variável V — por exemplo, trocar a
   guarnição quando V >= 5mm."

### Relato do dev e comentários

Comentário de entrega de **Rodrigo Diniz, 2026-12-21 17:28** (id 3409727), na íntegra:

> **Aba Esquadrias na Matéria-Prima: pronto para validar em homologação**
>
> **Onde testar:** Estoque > Cadastros > Matéria-Prima, aba Esquadrias, em uma unidade do segmento ESQUADRIAS.
> Testei na ALUMINIO TESTE. Como o seu login não alcança essa unidade, pode usar a MN VARIEDADES com o segmento
> ESQUADRIAS.
>
> **O que mudou:** a janela ganhou as abas Dados e Esquadrias. O campo "Usa no módulo de esquadrias" define o que
> aparece: Perfil, Acessório ou Vidro. Fora do segmento, a tela continua igual.
>
> **Banco:** script `20261221_MateriaPrimaEsquadrias.sql` aplicado em homologação. Falta em produção, antes de o
> código subir.
>
> **Cenários testados em homologação:**
> - CT-05, preencher, salvar e reabrir: ok
> - CT-06, unidade de outro segmento sem a aba: ok
> - CT-07, sair do segmento, salvar e voltar, com os dados mantidos: ok
> - CT-08, salvar sem preencher a aba: ok
> - CT-09, Visualizar sem edição: ok
> - CT-10: nome duplicado recusado, ok. Exclusão com movimentação e criação dos estoques por unidade: só por teste
>   automático
> - Exclusão de matéria-prima com dados na aba: ok
>
> **Diferenças para o protótipo e o card:**
> - Incluí "Usa no módulo", preço unitário do acessório e preço por m² do vidro, que estão no protótipo e o cálculo
>   vai usar
> - Código, linha e peso são opcionais, como o card pede
> - Código + linha repetidos são aceitos por enquanto: a planilha do AlumiCalc tem 71 casos
> - O código aceita 50 caracteres, porque a planilha tem códigos de até 34
>
> **Pendente:** excluir uma Linha ou um Banho em uso na aba é barrado, mas com erro genérico. A mensagem será feita
> na 3043.

Não há comentário de QA anterior no card. Rodada anterior deste repositório na mesma User Story: card **3041 r1**
(Task 1, segmento e regra de exibição), encerrada APROVADO em 2026-12-21 — o catálogo
`conhecimento/funcionalidades/segmento-esquadrias-e-regra-de-exibicao-da-aba.md` é o ponto de partida daqui.

### O que o card exclui

- **Grid e filtros da Matéria-Prima** — "não alterar" (`_Grid.cshtml`, `Index.cshtml`). Mudança ali é falha, não
  escopo a testar.
- **`Almoxarifado_MateriaPrima` e as procedures `SP_AtualizarMateriaPrima`, `SP_BuscarMateriaPrima`,
  `SP_SelecionarMateriaPrima`** — "não alterar".
- **Mensagem específica ao excluir uma Linha ou um Banho em uso na aba** — o dev declarou pendente e remeteu à Task
  3 (#3043). Não reprova aqui; fica como observação.
- **Tasks 3, 4 e 5** (Linha, Parâmetros, Etapa) — o card diz "Sem dependência das Tasks 3, 4 e 5". A aba das outras
  três telas não é desta rodada.
- **Produção** — o script de banco ainda não foi aplicado lá, por declaração do dev; produção é só leitura para o QA.

## Partes da funcionalidade

| # | Parte | Tipo | Correlação | Onde na legado | Evidência | Destino | Modelos |
|---|---|---|---|---|---|---|---|
| 1 | Aba *Esquadrias* na Matéria-Prima: os oito campos de RF-02, gravar, reler (CT-05) | cadastro | SEM CORRELAÇÃO | — | catálogo do qa-gcpro sem resultado para "esquadrias, perfil, alumínio, banho" fora dos arquivos de outras telas; a legado não guarda peso/kg, método de preço nem barra na matéria-prima (card 3041 r1: segmento é conceito novo) | aqui | `cadastro.md`, `transversal-telas-novas.md` |
| 2 | Regra de exibição da aba pelo segmento da unidade (RN-01, RN-02) | parâmetro | SEM CORRELAÇÃO | — | o segmento ESQUADRIAS nasceu no card 3041, que a triagem dele classificou SEM CORRELAÇÃO com o catálogo e o relato do testador | aqui | `parametro-e-configuracao.md`, `transversal-telas-novas.md` |
| 3 | Reestruturação da janela em abas: aba "Dados" com os campos de hoje, "Esquadrias" em último (CV-3) | cadastro | COM CORRELAÇÃO | Estoque > Cadastros > Matéria-Prima | o card: `Almoxarifado_MateriaPrima` é "compartilhada com todos os clientes" e as três procedures já existem; a tela nova já está no ar em homologação (PV-04, card 3041 r1) — **não é troca de tela deste card**, que só reorganiza a janela que já é a nova | aqui (contexto, sem comparar) | `transversal-telas-novas.md`, `cadastro.md` |
| 4 | Dado de esquadria sobrevive à saída do segmento (RN-03, CT-07) | cadastro | SEM CORRELAÇÃO | — | regra criada por este card; nada equivalente na legado, que não tem o dado | aqui | `cadastro.md` |
| 5 | Os oito campos novos em somente leitura no "Visualizar" (CV-4, CT-09) | cadastro | COM CORRELAÇÃO | Estoque > Cadastros > Matéria-Prima | o "Visualizar" da tela já existe (o card cita o hotfix #297 na própria tela, por campo novo sem `readonly`) — o modo é antigo, os campos é que são novos | aqui (contexto) | `transversal-telas-novas.md`, `cadastro.md` |
| 6 | Os nove ícones de ajuda, texto verbatim, à direita do rótulo, e a remoção do texto cinza (CV-10, CV-11) | cadastro | SEM CORRELAÇÃO | — | padrão das telas novas (ajuste de homologação #295, "i" de NCM e Origem do Produto de Consumo), citado pelo próprio card; a legado não tem tooltip de ajuda | aqui | `transversal-telas-novas.md` |
| 7 | Não regressão do cadastro de Matéria-Prima: nome duplicado, exclusão com movimentação, criação dos estoques por unidade (RN-06, CT-10, CV-8) | cadastro | COM CORRELAÇÃO | Estoque > Cadastros > Matéria-Prima | o cadastro e suas travas existem na legado e na tela nova de hoje; aqui o esperado é "o mesmo de antes da entrega", não "o mesmo da legado" | aqui (contexto) | `cadastro.md`, `consulta-e-grid.md` |
| 8 | Combos de linha e de cor carregados só quando a aba aparece (CV-5) | cadastro | SEM CORRELAÇÃO | — | exigência de implementação criada por este card | aqui | `transversal-telas-novas.md` |
| 9 | Limpeza dos campos de esquadria no servidor quando a unidade não é do segmento (CV-6, item 6 do "O que fazer") | permissão | SEM CORRELAÇÃO | — | defesa contra POST forjado, criada por este card | aqui (fora do olhar do usuário — ver Conclusão) | `permissoes-e-acesso.md` |
| 10 | Tabela complementar 1:1, FKs, script idempotente, procedures intactas (CV-1, CV-2) | cadastro | SEM CORRELAÇÃO | — | estrutura de banco criada por este card | aqui (depende de acesso ao banco — passo a passo para o testador) | `cadastro.md` |
| 11 | Campos entregues além do card: "Usa no módulo de esquadrias", preço unitário do acessório, preço por m² do vidro | cadastro | SEM CORRELAÇÃO | — | declarados pelo dev no comentário de entrega como vindos do protótipo; o card só os cita no ícone 1 ("Usa no módulo") | aqui (CONF) | `cadastro.md`, `transversal-telas-novas.md` |

## Conclusão

**NOVA** — nenhuma parte é troca de tela da legado: a janela de Matéria-Prima **já é a versão nova** em homologação
(PV-04, confirmado no card 3041 r1), e este card só acrescenta a aba *Esquadrias* e reorganiza o que já existe em
abas. A comparação com a legado, se couber à tela de Matéria-Prima, é de outro card, na `qa-paridade-legado`.

Nenhuma parte ficou **A CONFIRMAR**: as quatro partes `COM CORRELAÇÃO` (3, 5, 7 — cadastro e "Visualizar" que já
existem) ficam só como contexto, e o esperado delas é "igual a antes da entrega", nunca "igual à legado".

O que esta triagem conferiu e o que não:

- **Conferido:** catálogo do qa-gcpro (`padroes-legado/`, 67 arquivos) pelos termos "matéria-prima, esquadrias,
  segmento, aba, perfil, alumínio, linha, banho"; catálogo local (`conhecimento/funcionalidades/`); o card e o
  comentário de entrega do dev.
- **Não conferido:** a legado no navegador — não foi aberta, por não haver indício de correlação (o segmento e os
  dados de esquadria são conceitos novos, e o card não cita nenhuma tela da legado).
- **Lacuna do catálogo:** não existe `padroes-legado/materia-prima.md` no qa-gcpro — a tela de Matéria-Prima ainda
  não foi catalogada pela paridade. O que existe é `tipo-de-materia-prima.md`, **outra tela** (card 296). Por isso a
  correlação das partes 3, 5 e 7 se apoia no texto do card, não no catálogo.
- **qa-gcpro 10 commits atrás do remoto** no momento da triagem (7 de VictorMsL, 3 de marcelojacint) — nenhum deles
  cria `materia-prima.md`, então a lacuna acima vale igual; sincronizar antes de usar o catálogo de novo.

### Bloqueio de ambiente herdado do card 3041 r1

A unidade que o dev indica — **MN VARIEDADES** — é a única marcável pelo `admin1`, e o card 3041 r1 registrou que,
**com a sessão nela, o menu lateral fica vazio ("Nenhum item encontrado")**, por configuração da unidade anterior ao
card. A "ALUMINIO TESTE", onde o dev testou, é do grupo "GCPro Demonstração" e **não é alcançável** pelo `admin1`. O
3041 r1 já deixou isso em "Ainda não visto": "o comportamento de uma unidade dentro do segmento Esquadrias nas telas
de Matéria-Prima… a única unidade marcável não tem menu liberado". É o primeiro obstáculo da validação, não um
defeito do card.

## Histórico

- 2026-12-21 — triagem aberta por Matheus Nascimento.
- 2026-12-21 — classificada **NOVA** (11 partes, nenhuma A CONFIRMAR), rota `qa-funcionalidade-nova`. Confirmação
  não contestada, pela exceção da skill para NOVA sem parte A CONFIRMAR.
- 2026-12-21 — atrito: o catálogo da legado não tem a tela de Matéria-Prima (`padroes-legado/materia-prima.md`
  inexistente), só `tipo-de-materia-prima.md`, de nome parecido e tela diferente — a busca por termos devolve a
  segunda e convida ao engano. A correlação das partes 3, 5 e 7 teve de se apoiar no texto do card.
