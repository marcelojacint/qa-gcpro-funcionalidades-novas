# Triagem de correlação com a legado — card 3044 · aba Esquadrias nos Parâmetros da Unidade de Negócio

| Campo | Valor |
|---|---|
| Card | 3044 |
| Funcionalidade | aba Esquadrias nos Parâmetros da Unidade de Negócio |
| Tela | Administração > Parâmetros > Parâmetros - Unidade de Negócio |
| Tipo do card | Task (filha da User Story #3040) |
| Responsável (dev) | Rodrigo Diniz |
| Testador | Matheus Nascimento |
| Data | 2026-12-27 |
| Rodada | r1 |
| Status | CONFIRMADA |
| Classificação | NOVA |
| Rota | qa-funcionalidade-nova |
| Confirmada por | Matheus Nascimento, 2026-12-27 (não contestada — NOVA sem parte A CONFIRMAR) |

## O card

- **Título:** "[Task 4] [Administração] Aba Esquadrias nos Parâmetros da Unidade de Negócio"
- **Coluna no board:** State `Resolved` (Sprint 2); o board deste projeto não usa `System.BoardColumn`
- **Discriminante:** a **nona aba, "ESQUADRIAS"**, na barra de abas de Parâmetros - Unidade de Negócio, com a
  unidade do segmento ESQUADRIAS escolhida no combo do topo. O card 3041 r1 registrou, com print
  (`P07-homolog-parametros-unidade-sem-aba-esquadrias.png`), que a tela tinha então **8 abas e nenhuma
  "Esquadrias"**. Sem a nona aba na homolog, a entrega não chegou ao ambiente, e o que falhar é ambiente, não
  produto.
- **É a task declarada como a mais arriscada das cinco**, por dois motivos escritos no próprio card: a tela é a
  única do escopo que já tem abas — e o UIkit as casa **por posição** — e o Salvar dela **manda o payload inteiro e
  regrava**, o que já apagou dado em produção (incidente de 2026: e-mails de NF-e, pessoas autorizadas e séries de
  XML).

### Critérios de aceite

O card não tem campo de critérios de aceite preenchido: traz **"Critérios de verificação"** (10 itens),
**"Cenários de teste"** (CT-16 a CT-22), as **Regras aplicáveis** e o **Definition of Done técnico**, colados na
íntegra e numerados abaixo.

**Critérios de verificação (CV), verbatim:**

1. [ ] "Colunas criadas, todas anuláveis, com script idempotente em `scripts/Modelagem/`"
2. [ ] "A aba *Esquadrias* é a nona nas duas listas, e nenhuma das oito abas anteriores mudou de posição ou de conteúdo"
3. [ ] "A condição usa a unidade **editada**"
4. [ ] "Salvar com unidade fora do segmento não altera os campos de esquadria no banco"
5. [ ] "Nenhum campo trafega escondido no HTML para ser devolvido no Salvar"
6. [ ] "Ids dos campos novos prefixados por `esq-`"
7. [ ] "Teste-guarda de payload revisado e continuando verde"
8. [ ] "Salvar sem preencher nada na aba continua válido"
9. [ ] "Os nove ícones de ajuda, com o texto verbatim, incluindo um em cada uma das três margens"
10. [ ] "Nenhum ícone no bloco Proposta, e as frases cinza dos blocos preservadas"

**Regras aplicáveis (RF/RN), verbatim:**

- **RF-04** — "A tela de Parâmetros - Unidade de Negócio deve ter uma aba *Esquadrias* com: margem de lucro de
  alumínio, de acessórios e de vidros, reserva técnica, espessura da serra, medida mínima de sobra, perda do perfil
  por barra, folga padrão, arredondamento de quantidade e a medida de referência do orçamento."
- **RN-01** — "A aba *Esquadrias* só aparece quando a unidade de negócio pertence ao segmento *Esquadrias*."
- **RN-02** — "Para unidade de qualquer outro segmento, e para unidade sem segmento, as quatro telas devem ficar
  **idênticas** às de hoje: nenhuma aba, nenhum campo, nenhuma coluna de grid, nenhum filtro e nenhuma mensagem
  nova."
- **RN-03** — "Dado já gravado nos campos de esquadria **permanece gravado** quando a unidade sai do segmento. Ele
  some da tela, não do banco, e volta a aparecer se a unidade for marcada de novo."
- **RN-04** — "Na tela de Parâmetros - Unidade de Negócio, quem decide se a aba aparece é a **unidade que está
  sendo editada**, não a unidade da sessão do usuário."
- **RN-05** — "Todos os campos novos são **opcionais**. Salvar qualquer um dos quatro cadastros sem preencher
  nenhum campo de esquadria continua válido, inclusive para unidade do segmento Esquadrias."
- **RN-06** — "Nenhuma regra de negócio existente nas quatro telas muda: as validações, as travas de exclusão e as
  mensagens atuais continuam as mesmas."
- **RN-09** — "Na tela de Parâmetros - Unidade de Negócio, quando a unidade editada não é do segmento Esquadrias, o
  Salvar **não grava e não apaga** os campos de esquadria: o que estiver no banco permanece."

**Cenários de teste do card (CT), verbatim no essencial:**

- **CT-16 — A aba aparece e grava.** Escolher a unidade de esquadrias no combo do topo; abrir a aba *Esquadrias*,
  preencher os campos, salvar, recarregar a tela e reabrir a unidade. Esperado: "aba presente em nona posição,
  valores gravados e relidos iguais."
- **CT-17 — As oito abas continuam alinhadas.** Clicar uma a uma nas nove abas. Esperado: "cada aba abre o seu
  próprio conteúdo. Nenhuma abre o painel da vizinha."
- **CT-18 — A tela de quem não é de esquadrias está intacta.** Escolher a unidade de outro cliente. Esperado: "oito
  abas, exatamente como antes da entrega. Conferir no inspetor que a nona não é renderizada."
- **CT-19 — O Salvar de fora do segmento não apaga nada** *(o cenário mais importante desta task)*. Preencher e
  salvar a aba; tirar o segmento da unidade; abrir os parâmetros dela, mexer num campo de outra aba e salvar;
  conferir no banco. Esperado: "os valores do passo 1 continuam lá, intactos."
- **CT-20 — Nada mais foi apagado.** No mesmo passo 3, conferir e-mails de NF-e, pessoas autorizadas e séries.
  Esperado: "todos intactos. É a não regressão do incidente de setembro de 2026."
- **CT-21 — Vale a unidade editada, não a da sessão.** Logado numa unidade que **não** é de esquadrias, escolher no
  combo uma que **é** → a aba aparece. O inverso → a aba não aparece.
- **CT-22 — Salvar vazio.** Salvar sem preencher nada na aba. Esperado: "grava normalmente, sem mensagem de
  obrigatório."

**Definition of Done técnico (DoD), verbatim:**

1. [ ] "Code review aprovado"
2. [ ] "Testes de service cobrindo gravar, reler, salvar vazio e, obrigatoriamente, a RN-09"
3. [ ] "Testes de controller cobrindo a aba pela unidade editada, nos dois sentidos do CT-21"
4. [ ] "Teste-guarda de payload verde"
5. [ ] "Sem regressão nas oito abas existentes nem nas telas que leem os mesmos parâmetros"
6. [ ] "Campos novos nascem nos padrões de formato de campo vigentes, com percentual no padrão da casa"

**Ícones de ajuda — o card pede nove e lista o texto de cada um, verbatim:**

- **Margem de lucro** — "um ícone em cada um dos três" (Alumínio, Acessórios e Vidros), com o mesmo texto:
  "Percentual somado ao custo de cada grupo. A margem usada fica gravada no item: reabrir o orçamento não muda o
  valor combinado com o cliente."
- **Reserva técnica (%):** "Percentual a mais no total da proposta, para cobrir imprevisto da obra."
- **Espessura da serra (mm):** "Cada corte come este tanto de barra. Entra na conta do plano de corte e do
  aproveitamento."
- **Medida mínima de sobra (mm):** "Sobra menor que isso é sucata: não volta para o estoque de sobras."
- **Perda do perfil por barra (mm):** "Desconto fixo por barra, para o perfil que chega com uma ponta
  inutilizável."
- **Folga padrão (mm):** "Com a folga aplicada, a largura e a altura usadas em todo o cálculo são a medida digitada
  menos a folga, uma vez em cada dimensão."
- **Arredondamento de quantidade:** "'Como o AlumiCalc' arredonda para o inteiro mais próximo. 'Sempre para cima'
  nunca deixa faltar material — é o que a República usa."
- **A medida digitada no orçamento é do:** "Com 'Contramarco', a esquadria é a medida menos o desconto da
  tipologia. Com 'Esquadria', é o contramarco que recebe o acréscimo. Muda toda a conta."

O padrão é "`<i class="fas fa-circle-info"></i>` com `uk-tooltip`, **à direita do rótulo**, nunca dentro nem depois
do campo, com o texto no próprio `title`, em português e sem HTML", e "não pode mudar a altura do campo nem
desalinhar o rótulo, inclusive em 768 px e 360 px". **Nenhum campo do bloco Proposta recebe ícone**, e as frases
cinza dos blocos continuam onde estão.

### Relato do dev e comentários

Comentário de entrega de **Rodrigo Diniz** (id 3415877, 2026-12-24 13:29), na íntegra:

> "**Aba Esquadrias nos Parâmetros da Unidade de Negócio: pronto para validar em homologação**
>
> **Onde testar:** Administração > Parâmetros > Parâmetros - Unidade de Negócio, escolhendo uma unidade do segmento
> ESQUADRIAS. Testei na REPUBLICA INDUSTRIA DE ESQUADRIAS.
>
> **O que mudou:** nova aba ESQUADRIAS, a última, com três blocos: Margens padrão (margem de alumínio, acessórios e
> vidros, mais a reserva técnica), Plano de corte (espessura da serra, medida mínima de sobra, perda do perfil por
> barra e tamanho padrão da barra) e Cálculo (folga padrão, arredondamento de quantidade e medida digitada no
> orçamento). Fora do segmento a tela continua com as 8 abas de antes.
>
> Os dados ficam numa tabela própria, `Administracao_ParametrosUnidadeNegocioEsquadrias`, ligada 1 para 1 à
> unidade. Foi pedido do Diogo no PR: dado de um cliente só vai em tabela própria.
>
> **Banco:** script `20261222_ParametrosUnidadeNegocioEsquadrias.sql` aplicado em homologação. **Falta em
> produção**, antes de o código subir.
>
> **Ajustes feitos depois dos meus testes:**
> - O card trazia "Como o AlumiCalc" no rótulo e "é o que a República usa" na dica do arredondamento. Troquei por
>   "Inteiro mais próximo" e tirei o nome do cliente, porque o sistema não deve citar outro sistema nem cliente na
>   tela. Dica nova: "'Inteiro mais próximo' arredonda a quantidade para o inteiro mais próximo. 'Sempre para cima'
>   nunca deixa faltar material."
> - No bloco Cálculo, as opções "Sempre para cima" e "Contramarco" estavam coladas e o título da medida saía do
>   bloco. Agora cada campo tem a sua coluna.
> - O SALVAR não grava duas vezes com clique duplo.
>
> **Cenários testados em homologação:**
> - CT-16, preencher, salvar e reabrir: ok
> - CT-17, as 9 abas abrem o próprio conteúdo: ok
> - CT-18, unidade de outro segmento sem a aba: ok
> - CT-19, tirar o segmento e conferir no banco: **não verificado**, porque exige mudar o cadastro da unidade. Está
>   coberto pelos testes automáticos.
> - CT-20, salvar a aba não apaga e-mails de NF-e nem autorizados: ok. As séries não foram verificadas, porque a
>   República não tem nenhuma.
> - CT-21, vale a unidade escolhida na tela e não a do login: ok
> - CT-22, salvar a aba vazia: ok
> - Tela em 360, 768, 1024 e 1366: ok
>
> **Diferença para o card:** o card fala em nove ícones de ajuda, mas a lista dele dá dez (uma margem em cada um dos
> três grupos). Coloquei os dez."

**Três desvios declarados do card, que entram como cenários próprios** (o relato do dev entra inteiro ao lado dos
critérios — decisão de 2026-12-10):

1. **Tabela própria em vez de colunas na tabela existente.** O card manda, no item 1 do "O que fazer", pôr os
   campos "como colunas em `Administracao_ParametrosUnidadeNegocio`", com argumento explícito ("a tabela já tem 111
   colunas, é por natureza a tabela larga de parâmetros da casa, e existe precedente recente e completo"). O dev
   criou `Administracao_ParametrosUnidadeNegocioEsquadrias`, 1 para 1, por **pedido do Diogo no PR**. Muda o CV-1 e
   o arquivo do script. É decisão de arquitetura tomada fora do card, com dono citado: vira **CONF**, não falha.
2. **Campo a mais: "tamanho padrão da barra"**, no bloco Plano de corte. Não está na RF-04 nem na lista de ícones.
3. **Texto do arredondamento trocado:** rótulo "Inteiro mais próximo" no lugar de "Como o AlumiCalc" e dica sem o
   nome do cliente. O card pede o texto **verbatim** (CV-9); o dev mudou por decisão própria, com justificativa. É
   a diferença entre CV-9 ("texto verbatim") e o que está na tela: vira **CONF**, com a justificativa do dev
   anexada.
4. **Dez ícones em vez de nove.** O próprio dev apontou: o card diz "nove" no título da seção, mas a lista dá dez
   (três margens + sete). O CV-9 pede "um em cada uma das três margens", o que confirma a leitura do dev. Não é
   divergência; registra-se a contagem.

### O que o card exclui

- **A legado está fora do escopo**, por decisão da User Story #3040 — o card a cita duas vezes ("aqui, por decisão
  da User Story, o legado está fora do escopo"). Não se compara nem se confere nada na legado.
- **Produção**: o dev declarou que o script "falta em produção, antes de o código subir". É alerta de implantação,
  não cenário desta rodada (mesmo padrão do FAL-01 do card 3041).
- **CT-19 não foi verificado pelo dev** — ele o declarou coberto por teste automático. Não é exclusão do card: é o
  cenário que o card chama de "o mais importante desta task" e que chega **descoberto** na validação.
- **As séries de XML do CT-20** não foram conferidas pelo dev porque a REPUBLICA não tem nenhuma. Fica como limite
  de massa a resolver na validação, não como exclusão.

## Partes da funcionalidade

| # | Parte | Tipo | Correlação | Onde na legado | Evidência | Destino | Modelos |
|---|---|---|---|---|---|---|---|
| 1 | Aba *Esquadrias* como **nona** aba de Parâmetros - Unidade de Negócio, com os três blocos declarados (Margens padrão, Plano de corte, Cálculo); preencher, salvar, recarregar e reabrir (RF-04, CV-2, CT-16) | parâmetro | SEM CORRELAÇÃO | — | `padroes-legado/parametros-unidade-negocio.md` (qa-gcpro, 128 linhas) inventaria as **8 abas** da legado — Pedido, Compras, Faturamento, Financeiro, E-mail, PCP, MarketPlace e Aplicativo (linhas 15-88) — e **nenhum campo de esquadria** em nenhuma delas; a busca por "margem de lucro, reserva técnica, espessura da serra, sobra, perfil, folga, arredondamento, contramarco, esquadria, alumínio, vidro, acessório" não traz um só campo desses no catálogo inteiro | aqui | `parametro-e-configuracao.md`, `cadastro.md`, `transversal-telas-novas.md` |
| 2 | **"Tipo Margem de Lucro"** como conceito de margem já presente na tela | parâmetro | COM CORRELAÇÃO | Administração > Parâmetros > Parâmetros - Unidade Negócio, aba **Compras** | `padroes-legado/parametros-unidade-negocio.md:30` (qa-gcpro): a aba Compras da legado tem "Tipo Margem de Lucro" e "Tipo Custo Produtos". É o **modo de cálculo** da margem, não um percentual por grupo de material — o próprio card separa os dois ao proibir reaproveitar `IdCalculoMargemLucro` ("é a FK do modo de cálculo, não um percentual"). Objetivo diferente para o usuário | aqui (contexto, sem comparar) | `parametro-e-configuracao.md` |
| 3 | A tela **já é a versão nova**, com paridade encerrada: a nona aba se acrescenta a ela, sem refazê-la | parâmetro | COM CORRELAÇÃO | Administração > Parâmetros > Parâmetros - Unidade Negócio | a paridade desta tela foi validada no **card 201**, em seis rodadas (r1 2026-11-27 a r6 2026-12-16, VictorMsL), com o catálogo da legado completo (`parametros-unidade-negocio.md`, campos, filtros, botões, mensagens). Este card só **acrescenta** uma aba ao que já foi comparado — **não é troca de tela** | aqui (contexto, sem comparar) | `transversal-telas-novas.md` |
| 4 | Regra de exibição pela **unidade editada**, não pela unidade da sessão (RN-01, RN-04, CV-3, CT-18, CT-21), inclusive a nona aba **não renderizada** fora do segmento | parâmetro | SEM CORRELAÇÃO | — | o segmento ESQUADRIAS nasceu no card 3041 (triagem SEM CORRELAÇÃO, catálogo e testador): nenhuma ocorrência de "segmento" em `padroes-legado/`; `conhecimento/funcionalidades/segmento-esquadrias-e-regra-de-exibicao-da-aba.md` registra `SegmentoUnidadeNegocioService.EhEsquadriasAsync(int idUnidadeNegocio)`, que **recebe a unidade por parâmetro** | aqui | `parametro-e-configuracao.md`, `permissoes-e-acesso.md`, `transversal-telas-novas.md` |
| 5 | **As oito abas antigas continuam casadas com os seus painéis** — o UIkit as liga por posição e a nova entra em nono (CV-2, CT-17) | parâmetro | COM CORRELAÇÃO | Administração > Parâmetros > Parâmetros - Unidade Negócio (as 8 abas) | `padroes-legado/parametros-unidade-negocio.md:15-88` lista o conteúdo das 8 abas e `:103` registra que "'Buscar' abre as 8 abas da unidade". O catálogo serve de **inventário do que não pode ter mudado de lugar**, mas o esperado aqui é "o mesmo de antes da entrega" na homolog, não "igual à legado" | aqui (contexto, sem comparar) | `transversal-telas-novas.md`, `parametro-e-configuracao.md` |
| 6 | **O Salvar fora do segmento não grava nem apaga os campos de esquadria** (RN-09, CV-4, CT-19) — *o cenário que o card chama de o mais importante da task*, e que o dev declarou **não verificado** | parâmetro | SEM CORRELAÇÃO | — | regra criada por este card, sobre campos que a legado não tem. O risco, porém, é herdado: `padroes-legado/parametros-unidade-negocio.md:105` e `:110` registram que o Salvar "manda tudo o que está nas 8 abas (POST /ParametrosUnidadeNegocio/Post)" — é o mecanismo que o card descreve como tendo apagado dado em produção | aqui (o passo de banco vira passo a passo para o testador) | `parametro-e-configuracao.md`, `cadastro.md` |
| 7 | **Não regressão do incidente de 2026**: e-mails de NF-e, pessoas autorizadas de XML e séries da unidade continuam intactos depois de um Salvar (CT-20, DoD-5) | parâmetro | COM CORRELAÇÃO | aba **Faturamento** (grades "E-mail para envio NF-e" e "Pessoas autorizadas XML", "Configuração Série / Local Estoque / CFOP") e aba **E-mail** | `padroes-legado/parametros-unidade-negocio.md:36-38` e `:44-48` e `:66-71` catalogam essas grades. Mas o esperado **aqui** é "o mesmo registro, antes e depois do Salvar, na homolog" — é não regressão, não paridade | aqui (contexto, sem comparar) | `parametro-e-configuracao.md`, `cadastro.md` |
| 8 | **Nenhum campo trafega escondido no HTML** para ser devolvido no Salvar (CV-5) — a contenção de 2026 que o card proíbe repetir | parâmetro | SEM CORRELAÇÃO | — | proibição criada por este card, com histórico próprio (`Documentacao/specs/2026-05-08-parametros-unidade-negocio-migracao-design.md`, seções 9 a 15, citadas no card). Defesa da tela nova, inexistente na legado | aqui (leitura do HTML e do payload no navegador) | `transversal-telas-novas.md`, `parametro-e-configuracao.md` |
| 9 | **Campos novos opcionais:** salvar a aba vazia continua válido, sem mensagem de obrigatório (RN-05, CV-8, CT-22) | parâmetro | SEM CORRELAÇÃO | — | regra criada por este card; já confirmada nas Tasks 2, 3 e 5 (3042 r1, 3043 r1/r2, 3045 r1/r2) | aqui | `parametro-e-configuracao.md`, `cadastro.md` |
| 10 | **Dado gravado sobrevive à saída do segmento** e volta a aparecer quando a unidade é remarcada (RN-03) | parâmetro | SEM CORRELAÇÃO | — | regra criada por este card; confirmada nas três tasks irmãs | aqui (o ciclo tirar/devolver o segmento grava: pede OK) | `parametro-e-configuracao.md`, `cadastro.md` |
| 11 | **Os dez ícones de ajuda** (o card diz nove; a lista dá dez, com um em cada uma das três margens), texto verbatim, à direita do rótulo, sem mudar a altura do campo nem desalinhar o rótulo — inclusive em 768 px e 360 px (CV-9) | parâmetro | SEM CORRELAÇÃO | — | padrão das telas novas (ajuste de homologação #295, os "i" de NCM e Origem do Produto de Consumo), citado pelo próprio card; a legado não tem tooltip de ajuda. Nas tasks irmãs os ícones já foram medidos assim (3043 r2, 3045 r2) | aqui | `transversal-telas-novas.md` |
| 12 | **Nenhum ícone no bloco Proposta** e as **frases cinza** que explicam os blocos preservadas onde estão (CV-10) | parâmetro | SEM CORRELAÇÃO | — | exigência deste card, sobre blocos que ele mesmo cria | aqui | `transversal-telas-novas.md` |
| 13 | **Ids dos campos novos prefixados por `esq-`** (CV-6), na convenção por aba da tela (`fat-`, `pedido-`, `app-`…) | parâmetro | SEM CORRELAÇÃO | — | convenção interna da tela nova; a legado não tem convenção de id catalogada | aqui (leitura do HTML) | `transversal-telas-novas.md` |
| 14 | **Banco:** a estrutura dos campos novos, toda anulável, com script idempotente em `scripts/Modelagem/` (CV-1) — **com o desvio declarado**: o dev criou a tabela `Administracao_ParametrosUnidadeNegocioEsquadrias` 1 para 1, em vez das colunas em `Administracao_ParametrosUnidadeNegocio` que o card manda | parâmetro | SEM CORRELAÇÃO | — | estrutura criada por este card. O desvio tem dono citado (pedido do Diogo no PR) e vira **CONF**, não falha | aqui (depende de acesso ao banco — passo a passo para o testador) | `parametro-e-configuracao.md` |
| 15 | **Campo a mais entregue:** "tamanho padrão da barra", no bloco Plano de corte, que a RF-04 não pede e a lista de ícones não cobre | parâmetro | SEM CORRELAÇÃO | — | declarado pelo dev no comentário de entrega; não está na RF-04. Avaliar pelo critério de melhoria das "Decisões do time" (qa-gcpro `_geral.md`) | aqui | `parametro-e-configuracao.md`, `transversal-telas-novas.md` |
| 16 | **Nenhuma regra de negócio existente da tela muda** — validações e mensagens das oito abas continuam as mesmas (RN-06, DoD-5), inclusive as telas que leem os mesmos parâmetros | parâmetro | COM CORRELAÇÃO | Administração > Parâmetros > Parâmetros - Unidade Negócio (mensagens e validações das 8 abas) | `padroes-legado/parametros-unidade-negocio.md:112-114` tem as validações catalogadas ("Informe o número da série.", "Informe a série.") e o `:60-65` as regras de Financeiro. Oráculo **aqui**: o estado de hoje da homolog, não a legado | aqui (contexto, sem comparar) | `parametro-e-configuracao.md`, `transversal-telas-novas.md` |
| 17 | **O SALVAR não grava duas vezes com clique duplo** (ajuste declarado pelo dev, fora dos critérios do card) | parâmetro | SEM CORRELAÇÃO | — | ajuste próprio do dev, posterior aos testes dele; não consta do card | aqui | `parametro-e-configuracao.md` |

## Conclusão

**NOVA** — nenhuma parte é troca de tela da legado. A tela de Parâmetros - Unidade de Negócio **já é a versão
nova** e já teve a paridade encerrada no card 201 (seis rodadas, até 2026-12-16, VictorMsL), com o catálogo da
legado completo em `padroes-legado/parametros-unidade-negocio.md`. Este card **acrescenta uma nona aba** a essa
tela: funcionalidade nova. Nada aqui volta para a `qa-paridade-legado`.

Nenhuma parte ficou **A CONFIRMAR**. As cinco partes `COM CORRELAÇÃO` (2, 3, 5, 7 e 16) ficam registradas como
contexto e o esperado delas nunca é "igual à legado":

- a **parte 2** ("Tipo Margem de Lucro", aba Compras) é o caso-escola de **nome parecido que não é correlação de
  objetivo**: é o modo de cálculo da margem, e o próprio card separa os dois ao proibir reaproveitar
  `IdCalculoMargemLucro`;
- as **partes 5, 7 e 16** usam o catálogo da legado só como **inventário do que não pode ter mudado**; o oráculo é o
  estado de hoje da homolog, porque o card pede "exatamente como antes da entrega".

O que esta triagem conferiu e o que não:

- **Conferido:** o catálogo do qa-gcpro (`padroes-legado/`, 67 arquivos) pelos termos "parâmetros unidade de
  negócio, margem de lucro, reserva técnica, espessura da serra, sobra, perfil, folga, arredondamento, contramarco,
  esquadria, alumínio, vidro, acessório"; o `padroes-legado/parametros-unidade-negocio.md` inteiro (128 linhas), que
  é o catálogo completo desta tela na legado; o catálogo local (`conhecimento/funcionalidades/`, seis
  funcionalidades, quatro delas desta mesma User Story); o card inteiro e o comentário único de entrega; as
  validações 3041 r1, 3042 r1, 3043 r1/r2 e 3045 r1/r2.
- **Não conferido:** a legado no navegador — não foi aberta. Decisão: esta é a **única tela do escopo com catálogo
  da legado completo e paridade encerrada** (card 201, 6 rodadas); ele responde a correlação com evidência de linha,
  e a User Story põe a legado fora do escopo. Abrir a legado não mudaria a rota nem o oráculo de nenhuma parte.
- **Vantagem desta task sobre as irmãs:** diferente da Matéria-Prima (3042) e da Etapa (3045), que **não têm**
  arquivo em `padroes-legado/`, aqui o catálogo existe e é detalhado. Por isso as partes de não regressão (5, 7 e 16)
  têm inventário escrito do que a tela tinha, o que torna o CT-17 e o CT-20 verificáveis item a item.
- **qa-gcpro em dia** com o remoto no momento da triagem (HEAD `b2dd0e0c`, 2026-12-23); `main` daqui também.

### Ambiente: o que as rodadas anteriores já descobriram

- Unidade de teste: **REPUBLICA INDUSTRIA DE ESQUADRIAS** (id 149), segmento ESQUADRIAS, login **`admin44`** — é a
  mesma que o dev usou, e é por ali que esta rodada começa (3042 r1, 3043 r1, 3045 r1/r2).
- A unidade **ALUMINIO TESTE**, usada pelo dev nas Tasks 2 e 3, é do grupo "GCPro Demonstração" e **não é
  alcançável** pelo login do QA.
- A **MN VARIEDADES** (`admin1`, grupo MetalVale) tem o menu lateral vazio ("Nenhum item encontrado") — anterior a
  estes cards (3041 r1). Para o **CT-21** ("logado numa unidade que não é de esquadrias, escolher no combo uma que
  é"), o par de unidades precisa estar no **mesmo grupo econômico** do `admin44`: é a primeira coisa a levantar na
  montagem dos cenários, e se não houver, o CT-21 fica meio coberto, com o motivo.
- O **ciclo tirar/devolver o segmento** da unidade (CT-19, RN-03) já foi feito com segurança nas tasks irmãs
  (3045 r2, CEN-29) — grava, então pede OK.

## Histórico

- 2026-12-27 — triagem aberta por Matheus Nascimento.
- 2026-12-27 — card 3044 lido no Azure (rev 12, State `Resolved`, Sprint 2, pai #3040); um comentário de entrega
  (id 3415877, Rodrigo Diniz, 2026-12-24), colado na íntegra. Seis vínculos de código: PR **755** e commits
  `e49f3d38` (12-22), `315d0c4b`, `3951f6c0`, `d504ce4d` (12-23) e `9e9d3d54` (**2026-12-24 13:07**, o mais
  recente, imediatamente antes do comentário de entrega).
- 2026-12-27 — catálogo do qa-gcpro consultado (`buscar_par_legado.py`, 13 termos) e
  `padroes-legado/parametros-unidade-negocio.md` lido inteiro: 8 abas inventariadas, nenhum campo de esquadria.
- 2026-12-27 — classificação **NOVA** proposta e seguida sem espera (NOVA sem parte A CONFIRMAR, exceção do passo 6
  da skill); Status `CONFIRMADA`, rota `qa-funcionalidade-nova`.
