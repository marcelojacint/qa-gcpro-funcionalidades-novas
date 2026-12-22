# Triagem de correlação com a legado — card 2955 · campos fiscais 00 na Configuração de Impostos

| Campo | Valor |
|---|---|
| Card | 2955 |
| Funcionalidade | Gravar os campos fiscais com valor 00 na Configuração de Impostos |
| Tela | "Faturamento > Parâmetros > Configurações de Impostos" — **tela do legado** |
| Tipo do card | Task (filha da User Story 2954, tags "Bug; Legado"); estado "Active", coluna do pai "New" |
| Responsável (dev) | Jose Gabriel (jose.gabriel@smn.com.br) |
| Testador | Matheus Nascimento |
| Data | 2026-12-22 |
| Rodada | r1 |
| Status | CONFIRMADA |
| Classificação | NOVA — por decisão do testador (exceção: o card não cabia nas três; ver Conclusão) |
| Rota | qa-funcionalidade-nova (sem padrões de tela nova e sem qa-responsividade — a tela é legada) |
| Confirmada por | Matheus Nascimento, 2026-12-22 |

## O card

- **Título:** "[Task 1] [Back-end legado] Gravar os campos fiscais com valor 00 na Configuração de Impostos"
- **Pai:** User Story 2954 — "[Faturamento] Configuração de Impostos não grava o CST ICMS 00" (tags "Bug; Legado").
  Irmã: Task 2956 (correção do dado já gravado — "é a Task 2", fora desta task).
- **Coluna no board:** a task está em "Active" (`System.State`), sem `System.BoardColumn` próprio; o pai 2954 está na
  coluna "New". **Nenhum dos dois está em coluna de teste.**
- **Natureza:** correção de regressão **na própria tela legada**. O card afirma, no pai: "**Correto:** a tela do
  sistema novo (.NET Core), que grava o valor 00 normalmente — verificado ponta a ponta, do formulário até a
  gravação" e "**Correto:** o front da tela legada, que envia o valor digitado sem alterá-lo. A perda acontece só na
  gravação". O alvo da correção é "o salvamento da tela legada, no cadastro e na edição".
- **Discriminante:** cadastrar uma configuração com CST ICMS `0` na **tela legada** e reabrir em Visualizar — o campo
  CST exibindo `00` só acontece depois da entrega. Antes dela, o campo volta em branco (é o defeito do card).
  A entrega **está publicada na homolog** *(relato do testador, 2026-12-22)*.

### Critérios de aceite

O card 2955 não tem o campo "Critérios de Aceite" preenchido; traz **Critérios de verificação** (checkbox) e
**Cenários de teste**. Colados na íntegra:

**Critérios de verificação**

1. [ ] Cadastro com CST ICMS 00 grava 00
2. [ ] Edição trocando o CST ICMS para 00 grava 00
3. [ ] Cadastro com CST IPI 00 grava 00
4. [ ] Cadastro com Modalidade ICMS "Margem Valor Agregado" grava 0
5. [ ] Cadastro com Modalidade ICMS-ST "Preço tabelado ou máximo sugerido" grava 0
6. [ ] Campo deixado em branco continua gravando vazio, nos quatro campos
7. [ ] Configuração da Reforma Tributária continua salvando sem os impostos antigos
8. [ ] CSOSN, Enquadramento, CST PIS e CST COFINS não foram alterados

**Cenários de teste** (do card, na íntegra)

- **CT-01 — Cadastro com CST ICMS 00.** 1) Abrir Configurações de Impostos. 2) Clicar em Novo. 3) Informar CFOP,
  natureza de operação, CST ICMS `0`, modalidade, base de cálculo e alíquota. 4) Salvar. 5) Reabrir em Visualizar.
  **Esperado:** o campo CST exibe 00. (RF-01, RN-01)
- **CT-02 — Edição trocando para CST ICMS 00.** 1) Abrir uma configuração existente com CST 10 em Editar. 2) Trocar
  o CST para `0`. 3) Salvar. 4) Reabrir. **Esperado:** o campo CST exibe 00. (RF-01, RF-05, RN-01)
- **CT-03 — Cadastro com CST IPI 00.** 1) Criar uma configuração informando CST IPI `0` e enquadramento válido.
  2) Salvar. 3) Reabrir. **Esperado:** o campo CST do IPI exibe 00. (RF-02, RN-02)
- **CT-04 — Cadastro com as modalidades de código 0.** 1) Criar uma configuração com CST ICMS 10, escolhendo
  Modalidade ICMS "Margem Valor Agregado" e Modalidade ICMS-ST "Preço tabelado ou máximo sugerido". 2) Salvar.
  3) Reabrir. **Esperado:** as duas opções aparecem selecionadas. (RF-03, RF-04, RN-03)
- **CT-05 (não regressão) — Configuração do Simples Nacional com CST em branco.** 1) Criar uma configuração
  informando o CSOSN e deixando o CST ICMS em branco. 2) Salvar. 3) Reabrir. **Esperado:** o CSOSN aparece
  preenchido e o CST ICMS continua em branco — não gravado como 0. (RF-06, RN-04)
- **CT-06 (não regressão) — Configuração da Reforma Tributária.** 1) Criar uma configuração de IBS/CBS sem informar
  CST ICMS, CST IPI nem as modalidades. 2) Salvar. **Esperado:** grava sem erro, com os campos vazios. (RN-06)
- **CT-07 (não regressão) — Campos de domínio sem o código 0.** 1) Criar uma configuração informando CSOSN,
  Enquadramento, CST PIS e CST COFINS. 2) Salvar. 3) Reabrir. **Esperado:** os quatro valores aparecem como
  informados. (RN-05)
- **CT-08 — Emissão da nota com a configuração corrigida.** 1) Usar a configuração criada no CT-01 em um item.
  2) Emitir a nota fiscal. 3) Conferir o item gravado e o XML transmitido. **Esperado:** o item tem base de cálculo,
  alíquota e valor de ICMS calculados, e o XML traz o grupo de ICMS do item. (RF-01, RN-01)

**Massa de teste declarada no card:** "homologação, unidade de negócio em Regime Normal (CRT 3) e unidade em Simples
Nacional, mais uma configuração de imposto existente com CST ICMS 10 para o teste de edição. **[A confirmar com o
responsável pela implantação e o ambiente.]**" — o próprio card deixa a massa em aberto.

**Regras que valem na task:** RN-01 (00 válido no CST ICMS = "Tributada integralmente", CRT 3), RN-02 (00 válido no
CST IPI), RN-03 (0 é o primeiro código das duas tabelas de modalidade), RN-04 (vazio ≠ 0, precisam continuar
distinguíveis), RN-05 (CSOSN, Enquadramento, CST PIS e CST COFINS não mudam), RN-06 (a correção não pode reabrir o
caso da Reforma Tributária). O critério de aceite em Gherkin está na User Story 2954 e cobre os mesmos sete casos.

### Relato do dev e comentários

- **A task 2955 não tem nenhum comentário** (`System.CommentCount: 0`). **Não há comentário de entrega do dev.**
- Há um vínculo **"Fixed in Commit"** na task, commit `791126ac07a35426368211634640a4eb379470d3` no repositório
  GCPro, de **09/12/2026 13:08** — mesma data em que Jose Gabriel moveu a task para "Active". O commit não foi
  encontrado pela busca do MCP (`repo_search_commits` por "2955" e por "impostos" desde 01/12/2026: 0 resultados),
  então **não foi possível ler o que ele mudou nem em que branch está**.
- Os dois comentários do pai 2954 são do próprio solicitante (Matheus Nascimento, 08/12/2026), não do dev: um
  registra que os quatro prints de evidência **ainda não estão anexados** ao card (estão em
  `docs/cst-icms-zero-configuracao-imposto/evidencias/` no repositório); o outro traz os precedentes (`7d2b680b64`
  introduziu a conversão em 29/10/2025, `580daf1991` a replicou na rotina de alteração em 03/11/2025, `b39b6beed2`
  é o modelo de correção mínima) e a armadilha de a tela já ter acumulado três consertos pós-feature.
- **Não há comentário de QA anterior** em nenhum dos dois.

### O que o card exclui

- Os outros quatro campos que recebem a mesma conversão — CSOSN, Enquadramento Legal do IPI, CST PIS e CST COFINS
  (RN-05). Só entram como **não regressão** (CT-07).
- A correção das configurações já gravadas — "é a Task 2" (card 2956).
- Qualquer alteração no formulário da tela ou na estrutura do banco.
- Do pai, e portanto também daqui: endurecer a trava de transmissão da NF-e (risco R-06), reemitir notas já
  autorizadas (DV-04), corrigir o arquivo-fonte do fechamento fiscal (DV-05), chavear a tela para o sistema novo
  (DV-02) e o bug adjacente do CST do COFINS montado com o valor do CST do PIS.

## Partes da funcionalidade

Todas as partes acontecem na **tela do legado**. Nenhuma é tela nova do GCPro, e nenhuma é uma tela nova que
substitui uma tela da legado — por isso a coluna Correlação não usa o vocabulário da skill (ver Conclusão).

| # | Parte | Tipo | Correlação | Onde na legado | Evidência | Destino | Modelos |
|---|---|---|---|---|---|---|---|
| 1 | Cadastro gravando CST ICMS `00` (CT-01) | cadastro / fiscal | É A PRÓPRIA LEGADO — não é troca de tela nem parte nova | "Faturamento > Parâmetros > Configurações de Impostos" (legado) | card: "o salvamento da tela legada, no cadastro e na edição"; "o front da tela legada… envia o valor digitado sem alterá-lo" | aqui | cadastro.md + fiscal-e-integracao.md (se ficar aqui) |
| 2 | Edição trocando o CST ICMS para `00` (CT-02) | cadastro / fiscal | É A PRÓPRIA LEGADO | idem | card: "A conversão está nas duas rotinas de gravação — cadastro e edição" | aqui | cadastro.md + fiscal-e-integracao.md |
| 3 | Cadastro gravando CST IPI `00` (CT-03) | cadastro / fiscal | É A PRÓPRIA LEGADO | idem | card RN-02 | aqui | cadastro.md + fiscal-e-integracao.md |
| 4 | Cadastro gravando Modalidade ICMS `0` e Modalidade ICMS-ST `0` (CT-04) | cadastro / fiscal | É A PRÓPRIA LEGADO | idem | card RN-03 | aqui | cadastro.md + fiscal-e-integracao.md |
| 5 | Não regressão: campo em branco continua gravando vazio (CT-05) | cadastro | É A PRÓPRIA LEGADO | idem | card RN-04 / RF-06 | aqui | cadastro.md |
| 6 | Não regressão: configuração da Reforma Tributária salva sem os impostos antigos (CT-06) | cadastro / fiscal | É A PRÓPRIA LEGADO | idem | card RN-06 | aqui | cadastro.md + fiscal-e-integracao.md |
| 7 | Não regressão: CSOSN, Enquadramento, CST PIS e CST COFINS inalterados (CT-07) | cadastro / fiscal | É A PRÓPRIA LEGADO | idem | card RN-05 | aqui | cadastro.md |
| 8 | Emissão da NF-e com a configuração corrigida — item calculado e grupo de ICMS no XML (CT-08) | fiscal / integração | É A PRÓPRIA LEGADO (efeito a jusante, na emissão) | emissão de nota | card: "o XML transmitido contém o grupo de ICMS do item" | aqui | fiscal-e-integracao.md + calculo-e-totalizacao.md |

**Busca no catálogo da legado** (`buscar_par_legado.py --termos "configuração de impostos,CST ICMS,imposto,fiscal,faturamento"`):
a tela **"Configurações de Impostos" não existe no `padroes-legado/` do qa-gcpro** nem entre as validações de lá
(só `cupom-fiscal-pedido.md` e o card 253 aparecem como fiscal). Ou seja, **a tela nunca passou por paridade** — o
que é coerente com o card: a tela nova já existe e já grava certo, mas não foi validada pelo time.

**A legado não foi aberta no navegador** nesta triagem: não era preciso para dizer se há correlação (a parte é a
própria legado, dito pelo card), e abrir depende de OK do testador e da rede do trabalho/VM.

## Conclusão

**Este card não cabe em PARIDADE, MISTA nem NOVA, e por isso a triagem para aqui.**

A triagem existe para separar *troca de tela da legado* (comparação de tela → `qa-paridade-legado`, no qa-gcpro) de
*funcionalidade nova* (oráculo é o card → `qa-funcionalidade-nova`, aqui). O card 2955 é uma terceira coisa:
**correção de uma regressão no back-end da própria tela legada**, de 29/10/2025. Nas oito partes:

- não é `TROCA DE TELA` — nada é refeito numa tela nova; conserta-se a tela antiga. A armadilha registrada na skill
  ("card de correção de defeito numa tela que veio da legado") fala de **bug numa tela de paridade já entregue**, em
  que o comportamento certo é o da legado; aqui é o inverso — o bug **está na legado** e o comportamento certo é o
  da tela nova, que o card declara correta;
- não é `COM CORRELAÇÃO` nem `SEM CORRELAÇÃO` — essas categorias descrevem uma parte **nova** com ou sem algo
  relacionado na legado, e nenhuma parte deste card é nova;
- e este repositório é, por definição, o das funcionalidades que "não existiam na legado, ou só existiam em parte".
  Aqui existe na legado, existe há anos, e é ela mesma que está sendo corrigida.

As oito partes são testáveis e o oráculo é o card (critérios 1 a 8 e CT-01 a CT-08) — nisso o método da
`qa-funcionalidade-nova` serve. O que não serve é o resto do pacote: não há "padrão das telas novas" para comparar
(a tela é legada, com layout da legado) e a `qa-responsividade`, que a skill chama no encerramento, não se aplica a
tela legada.

### Decisões do testador (2026-12-22)

1. **Rota: validar aqui, como NOVA.** O card de correção na própria legado segue na `qa-funcionalidade-nova`, com o
   **card como único oráculo** (critérios 1 a 8 e CT-01 a CT-08). Não se comparam padrões das telas novas (a tela é
   legada) e **não se chama a `qa-responsividade`** no encerramento. Fica registrado como exceção, sem precedente
   nos dois repositórios. *(Matheus Nascimento, 2026-12-22.)*
2. **A correção está publicada na homolog.** *(Matheus Nascimento, 2026-12-22.)* O discriminante continua sendo o
   primeiro cenário; falhando ele, o resto não se testa.
3. **Acesso:** o agente tenta `homologlegado.gcpro.com.br`; não respondendo da máquina dele, os oito cenários viram
   passo a passo para o testador. *(Matheus Nascimento, 2026-12-22.)*

### Dúvidas ainda abertas (viram CONF na validação)

3. **Acesso à tela legada.** A tela só abre em `homologlegado.gcpro.com.br`, na rede do trabalho ou na VM
   (`depende-de: legado-rede`), ou servida no iframe do sistema novo em ambiente chaveado para a legada (DV-02 do
   pai: na República Esquadrias é a tela legada que está sendo servida). O agente consegue chegar nela a partir de
   `homolog.gcpro.com.br`, ou os oito cenários viram passo a passo para o testador?
4. **Massa de teste.** O próprio card deixa "[A confirmar com o responsável pela implantação e o ambiente]": é
   preciso uma unidade de negócio em **Regime Normal (CRT 3)** e uma em **Simples Nacional** na homolog, mais uma
   configuração existente com **CST ICMS 10** para o CT-02. Existem? Quais?
5. **CT-08 e a SEFAZ.** O cenário pede emitir a nota e conferir o **XML transmitido** — integração externa real
   (SEFAZ de homologação). Entra na rodada ou fica como débito declarado?
6. **DV-01 (premissa do card).** "Confirmar no banco que existe a linha de código 0 nas quatro tabelas de domínio"
   — com as chaves estrangeiras desabilitadas, o banco aceitaria valor órfão. Isso foi respondido pelo dev/DBA? Sem
   essa resposta, um `00` que aparece na tela depois de reabrir ainda pode ser um valor órfão.

### O que a triagem conferiu

- Card 2955 e pai 2954 lidos no Azure (descrição, critérios, regras, escopo, relações e comentários) — só leitura.
- Busca no catálogo da legado do qa-gcpro (clonado, `main` em dia com o remoto, HEAD `78f7e0a8`): a tela não está lá.
- `conhecimento/_geral.md` (sem avisos para o testador) e `evolucao/aprendizados.md` (sem regras promovidas; terreno
  `legado-rede` e `mesmo-banco` relevantes aqui).

### O que a triagem não conferiu

- O commit vinculado (não encontrado pela busca do MCP) — não se sabe o que mudou nem se está publicado.
- A legado no navegador (não era necessário e depende de OK do testador).
- Se a homolog tem a massa dos cenários (dúvida 4).

## Histórico

- 2026-12-22 — triagem aberta por Matheus Nascimento. `git fetch` feito: `main` local 4 commits **à frente** do
  remoto, nada atrás — não havia o que sincronizar. qa-gcpro em dia (`78f7e0a8`), lido só para consulta.
- 2026-12-22 — card 2955 e pai 2954 lidos; oito partes levantadas; catálogo da legado sem a tela
  "Configurações de Impostos".
- 2026-12-22 — triagem **parada** para decisão do testador: o card é correção na própria legado e não cabia em
  PARIDADE / MISTA / NOVA, e não havia confirmação de entrega em homologação.
- 2026-12-22 — **decidido pelo testador:** classificação **NOVA**, rota `qa-funcionalidade-nova`, com o card como
  único oráculo, sem padrões de tela nova e sem `qa-responsividade`; entrega **confirmada na homolog**; acesso pela
  `homologlegado.gcpro.com.br`, com passo a passo ao testador se ela não responder. Triagem CONFIRMADA.
- 2026-12-22 — `atrito:` o vocabulário de correlação da skill (TROCA DE TELA / COM CORRELAÇÃO / SEM CORRELAÇÃO /
  A CONFIRMAR) não tem categoria para "a parte **é** a própria tela legada, que está sendo corrigida". A skill
  prevê a armadilha do bug em tela de paridade já entregue, mas não a do bug na legado com tela nova já correta.
  Candidato para a `qa-manutencao`.
- 2026-12-22 — `atrito:` o card tem "Critérios de verificação" e "Cenários de teste" em vez do campo "Critérios de
  Aceite" (que está só no pai, em Gherkin). A triagem numerou os critérios de verificação como critérios.
