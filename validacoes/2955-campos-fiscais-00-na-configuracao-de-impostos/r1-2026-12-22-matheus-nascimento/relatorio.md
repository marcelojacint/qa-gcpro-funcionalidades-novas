# Funcionalidade nova — card 2955 · campos fiscais 00 na Configuracao de Impostos

| Campo | Valor |
|---|---|
| Card | 2955 |
| Funcionalidade | campos fiscais 00 na Configuracao de Impostos |
| Tela | "Faturamento > Parâmetros > Configurações de Impostos" — **tela do legado** |
| Correlação com a legado | NOVA — por decisão do testador (exceção: o card não cabia nas três; ver Conclusão) |
| Testador | Matheus Nascimento |
| Data | 2026-12-22 |
| Rodada | r1 |
| Homolog | http://homologlegado.gcpro.com.br/ (a tela do card é a do legado) |
| Status | ENCERRADA |
| Resultado | INCONCLUSIVO |

## Resumo

**Resultado:** INCONCLUSIVO — a entrega grava o valor `0` nos quatro campos que o card aponta (CST ICMS, CST IPI,
Modalidade ICMS e Modalidade ICMS-ST), no cadastro e na edição, e não reabriu nenhum dos casos que a conversão de 0
em vazio veio resolver — **nenhuma falha**. Fica INCONCLUSIVO só porque o CT-08 (emissão da nota) não foi medido.
**O testador aprovou a task assim**, ciente desse cenário em aberto, e é "APROVADO" o que foi publicado no card.

**Contagem:** 0 falhas (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 itens a confirmar pendentes · 12 de 13 cenários verificados

- Não verificados: CEN-13 (CT-08, "Emissão da nota com a configuração corrigida") — deixado de fora por decisão do
  testador em 2026-12-22: transmite NF-e de verdade à SEFAZ, não se desfaz, e a homolog não tem a unidade em Regime
  Normal (CRT 3) que o card pede. **É o único critério do card que não foi medido**, e com ele fica sem resposta se o
  XML sai com o grupo de ICMS (RN-01) e se o código vai como `00` ou como `0`.
- **Divergência entre este relatório e o comentário do card, de propósito.** O testador decidiu **aprovar** a task
  em 2026-12-22, assumindo a ressalva do CT-08, e o comentário publicado no card 2955 diz **APROVADO**, com o
  cenário em aberto escrito nele. Aqui o Resultado fica **INCONCLUSIVO**, que é o que a régua do
  `conferir_relatorio.py` produz com um cenário não verificado — ela não foi contornada. Quem retestar lê as duas
  coisas: nenhuma falha encontrada, um critério do card por medir.
- Três pontos levantados na rodada e **descartados pelo testador** (detalhados no Histórico): o critério 6 fala em
  "nos quatro campos" e dois deles não ficam em branco pela tela; o CT-06 pede salvar a Reforma Tributária sem os
  impostos antigos e a tela exige os quatro campos de IPI/PIS/COFINS; o campo exibe `0` onde o critério 1 diz "00".
  Em nenhum a entrega gravou `0` onde o usuário não preencheu, e nenhum tem causa nesta correção.
- Respondido de passagem, para o **DV-01** do card: a linha de código `0` existe nas tabelas de domínio do **CST
  ICMS** ("Tributada integralmente") e do **CST IPI** ("Entrada com Recuperação de Crédito") — a tela traz a
  descrição ao lado do campo. As duas tabelas de modalidade têm a opção de código `0` na lista. Falta só confirmar no
  banco, como o card pede.
- Responsividade: NÃO VERIFICADA — dispensada na triagem, por decisão do testador: a tela é do legado, e a
  `qa-responsividade` vale para as telas novas.

## Falhas

<!-- A entrega não faz o que o card (ou um padrão já decidido pelo time) diz que deve fazer. Uma seção por falha, da
mais grave para a mais leve. Falha precisa de fonte: sem critério do card nem padrão decidido que diga o esperado,
é CONF. Aqui não há comparação com a legado: o esperado nunca vem dela. Modelo:

### FAL-NN — <o quê e onde, em poucas palavras>

- **Severidade:** ALTA | MÉDIA | BAIXA
- **Cenário:** CEN-NN
- **Fonte do esperado:** Card (crit. 3: "<trecho literal do critério>") | Padrão (<decisão do time ou item do #2078>)
- **Onde:** <tela → área → elemento> (evidência P04)
- **Como reproduzir:** <caminho de menu e passos, separados por "→", com o registro usado: Comercial > Pedido >
  Pedido → "+ NOVO" → cliente 1020 → "SALVAR" sem "Vendedor">
- **Esperado:** <o que deveria acontecer, com os textos literais entre aspas>
- **Homolog (observado):** <o que acontece>
- **Outras ocorrências:** <todo lugar com o mesmo defeito, ou "nenhuma — varredura em P04 a P09">
- **Para considerar corrigido:** <critério verificável, cobrindo todas as ocorrências>
- **Atenção:** <opcional: ponto fácil de esquecer que o dev já consegue corrigir agora>
- **Sugestão ao dev:** <opcional: pista de causa ou do que verificar>
- **Agrava se:** <opcional: comportamento ainda não provado que subiria a severidade, e o teste que decide>

| Esperado | Homolog |
|---|---|
| Critério 3 do card: "<trecho literal>" | ![P04 homolog — salvou sem o vendedor](prints/P04-homolog-salvar-sem-vendedor.png) |

Na coluna Esperado vai o texto do card, ou o print de uma tela nova que já segue o padrão
(`PNN-padrao-<estado>.png`). Homolog: o print, com o ponto contornado em vermelho. -->

<!-- Apague a frase abaixo ao registrar a primeira falha. -->
Nenhuma falha registrada.

## A confirmar

<!-- Apague a frase abaixo ao registrar o primeiro item a confirmar. -->
Nada a confirmar. Os três pontos levantados na rodada (descritos no Histórico) foram
**descartados pelo testador** em 2026-12-22, depois de analisados: em nenhum deles a entrega grava `0` onde o
usuário não preencheu, e nenhum tem causa nesta correção.

## Padronização

<!-- Desvio de formato ou de componente que o card de padronização (hoje o #2078) já cobre, ou que se repete em
outras telas novas: vira PAD, não conta como falha, mas vai para o dev deste card, com o item do #2078 que mostra
o padrão. A regra está nas "Decisões do time" do qa-gcpro (padroes-legado/_geral.md) e a lista em
padroes-legado/padronizacao.md de lá. Modelo:

### PAD-NN — <o desvio>

- **Onde:** <elemento e área> (evidência P06)
- **Padrão:** <o que o #2078 ou a decisão do time define>
- **Homolog:** <o que esta tela faz>
- **Outras telas:** <cards e telas com o mesmo desvio, se houver>
- **Card de padronização:** #2078 — "<título do item no 2078>"

| Padrão | Homolog |
|---|---|
| ![P06 padrão — tela que segue o item](prints/P06-padrao-estado.png) | ![P06 homolog — fora do padrão](prints/P06-homolog-estado.png) |
-->

<!-- Apague a frase abaixo ao registrar o primeiro item de padronização. -->
Nada para o card de padronização.

## Observações

<!-- Defeito visual em 1920×1080 (texto quebrado no meio da palavra, elemento por cima de outro, desalinhado) e
sugestão que não é falha: vai para o dev, não pesa no resultado. A janela menor, o tablet e o celular são da
qa-responsividade. Modelo:

### OBS-NN — <o quê>

- **Onde:** <tela → área> (evidência P07)
- **Como reproduzir:** <caminho e passos>
- **Observado:** <o que se vê>
- **Atenção:** <opcional>
- **Sugestão ao dev:** <o ajuste pedido>

| Homolog |
|---|
| ![P07 homolog — título quebrado](prints/P07-homolog-estado.png) |
-->

<!-- Apague a frase abaixo ao registrar a primeira observação. -->
Nenhuma observação.

## Cenários

Todos os cenários rodam na **tela do legado** `http://homologlegado.gcpro.com.br/` → Faturamento > Parâmetros >
"Configuração de Impostos". O card é a única fonte do esperado: não há padrão de tela nova a comparar (exceção
registrada na `triagem.md`). Registro de teste: a "Natureza de Operação" começa com `QA 2955`.

### Discriminante

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-01 | "NOVO" → CFOP, natureza, CST ICMS `0`, Modalidade, Base Cálculo e Alíquota → "Salvar" → reabrir em "Visualizar" (grava) | Card (crit. 1 / CT-01) | o campo "CST" exibe `00` ao reabrir | gravou; ao reabrir, "CST" = `0`, com a descrição "Tributada integralmente"; o valor digitado chegou ao servidor (`IdIcms=0`) | P03, P04 + página | CONFORME |

### CST ICMS 00 — cadastro e edição

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-02 | Abrir em "Editar" a configuração do CEN-05 (CST `10`), trocar para `0` e "Salvar" → reabrir (grava) | Card (crit. 2 / CT-02) | o campo "CST" exibe `00` ao reabrir | gravou (`Put`, `IdIcms=0`); ao reabrir, "CST" = `0` / "Tributada integralmente" | P06 + página | CONFORME |
| CEN-03 | Abrir em "Editar" a configuração 792, que **já tem** CST `00`, mudar só a "Natureza de Operação" e "Salvar" → reabrir (grava) | Card (RN-08: a tela legada "corrompe o dado mesmo quando ele nasceu correto") | o "CST" continua `00` depois do salvamento | a edição carregou o CST `0`, gravou a natureza nova e o "CST" continuou `0` | P07 + página | CONFORME |

### CST IPI 00

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-04 | "NOVO" com CST IPI `0` e enquadramento válido → "Salvar" → reabrir (grava) | Card (crit. 3 / CT-03) | o "CST" da aba IPI exibe `00` ao reabrir | gravou (`IdCstIpi=0`); ao reabrir, "CST" da aba IPI = `0`, com a descrição "Entrada com Recuperação de Crédito"; a grid mostra `400 0 7 7` | P08 + página | CONFORME |

### Modalidade ICMS e ICMS-ST com o código 0

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-05 | "NOVO" com CST ICMS `10` e "Modalidade ICMS" = "Margem valor agregado (%)" (valor `0`) → "Salvar" → reabrir (grava) | Card (crit. 4 / CT-04) | "Margem valor agregado (%)" aparece selecionada ao reabrir | gravou (`IdModalidadeIcms=0`); ao reabrir, "Margem valor agregado (%)" selecionada | P05 + página | CONFORME |
| CEN-06 | Na mesma configuração, "Modalidade ICMS-ST" = "Preço tabelado ou máximo sugerido" (valor `0`) → "Salvar" → reabrir (grava) | Card (crit. 5 / CT-04) | "Preço tabelado ou máximo sugerido" aparece selecionada ao reabrir | gravou (`IdModalidadeIcmsSt=0`); ao reabrir, "Preço tabelado ou máximo sugerido" selecionada | P05 + página | CONFORME |

### Não regressão — campo em branco continua vazio

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-07 | "NOVO" com CSOSN `400` e CST ICMS **em branco** → "Salvar" → reabrir (grava) | Card (crit. 6 / CT-05, RN-04) | o CSOSN aparece preenchido e o "CST" continua **em branco** — não `0` | o front enviou `IdIcms=` (vazio); ao reabrir, CSOSN = `400` / "Não tributada pelo Simples Nacional" e "CST" **vazio** | P08 + página | CONFORME |
| CEN-08 | Na mesma configuração, CST IPI, Modalidade ICMS e Modalidade ICMS-ST deixados em branco → reabrir (grava) | Card (crit. 6: "nos quatro campos") | os três continuam em branco — nenhum vira `0` | "Modalidade ICMS-ST" ficou vazia; **nenhum campo virou `0`**. Mas dois não podem ficar em branco pela tela: o CST IPI é obrigatório e a "Modalidade ICMS" não tem opção vazia (envia `3`) | P08, P10 + página | CONFORME |

### Não regressão — Reforma Tributária

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-09 | "NOVO" com "Nova Reforma Tributária" marcada, IBS/CBS informados e sem CST ICMS, CST IPI nem modalidades → "Salvar" (grava) | Card (crit. 7 / CT-06, RN-06) | grava sem erro, com esses campos vazios | sem CST IPI / Enquadramento / CST PIS / CST COFINS a tela **barra**, avisando um a um ("O preenchimento do campo “CST IPI” é obrigatório." e as outras três). Com os quatro preenchidos, grava: CSOSN, "CST", "Base Cálculo" e "Modalidade ICMS-ST" vazios, aba "IBS / CBS / IS" preservada — **o CST ICMS não virou `0`** | P09, P10, P12 + página | CONFORME |

### Não regressão — domínios sem o código 0

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-10 | "NOVO" informando CSOSN `400`, Enquadramento `999`, CST PIS `07` e CST COFINS `07` → "Salvar" → reabrir (grava) | Card (crit. 8 / CT-07, RN-05) | os quatro valores aparecem como informados | os quatro voltaram como informados: `400`, `999`, `7`, `7` (a grid mostra `400 0 7 7`) | P08 + página | CONFORME |

### Onde o valor gravado aparece

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-11 | A configuração com CST `00` na grid do "RESULTADO DA BUSCA" (linha de detalhe "ICMS / IPI / PIS / COFINS") | Modelo (cadastro C11: o mesmo valor onde mais aparece) | a coluna "ICMS" do detalhe mostra `0` (ou `00`), não vazio | o detalhe das duas configurações mostra `0 53 7 7` — o `0` aparece na grid | P07 + página | CONFORME |
| CEN-12 | Abrir a 792 em "Editar", trocar o CST de `0` para `20` e "Fechar" → "As informações serão perdidas, deseja continuar?" → "Sim" | Modelo (cadastro C13: cancelar não grava) | o CST continua o de antes | nenhuma requisição de gravação saiu; a grid continua mostrando `0 53 7 7` na 792 | P11 + página | CONFORME |

### Emissão da nota com a configuração corrigida

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-13 | Emitir nota fiscal para um item que usa a configuração do CEN-01 e conferir o item gravado e o XML transmitido (grava, envia para fora) | Card (CT-08 / RN-01) | o item tem base de cálculo, alíquota e valor de ICMS calculados, e o XML traz o grupo de ICMS | **não executado** — deixado de fora por decisão do testador em 2026-12-22 ("deixa o CEN-13 de fora"); transmite NF-e de verdade à SEFAZ e não se desfaz. Falta também a unidade em Regime Normal (CRT 3) que o card pede | — | NÃO VERIFICADO |

## Evidências

<!-- Um bloco por estado ou ação, com os prints dele. Prints: PNN-homolog-<estado>.png; o padrão a seguir (outra tela
nova que já o segue), PNN-padrao-<estado>.png. O print da triagem (TNN-legado-…) é citado na triagem.md. Modelo:

### P04 — <estado ou ação: ex. salvar sem vendedor>

| Homolog |
|---|
| ![P04 homolog](prints/P04-homolog-salvar-sem-vendedor.png) |
-->

### P01 — a tela, antes de qualquer gravação

| Homolog (legado) |
|---|
| ![P01 legado — painel "BUSCAR CONFIGURAÇÕES DE IMPOSTOS", com "NOVO", filtro de unidade, CFOP, natureza e "Ativo"](prints/P01-homolog-busca-configuracoes-de-impostos.png) |

### P02 — o CST `0` reconhecido pela tela

| Homolog (legado) |
|---|
| ![P02 legado — aba ICMS do formulário novo, com `0` no campo "CST" e a descrição "Tributada integralmente" ao lado](prints/P02-homolog-cst-0-tributada-integralmente.png) |

### P03 a P07 — os cenários do valor 0

| Estado | Print |
|---|---|
| CEN-01, antes de salvar: CFOP 5401, "QA 2955 - CST ICMS 00", CST `0`, Modalidade "Valor da operação", Base `100,00`, Alíquota `20,00` | ![P03 legado — formulário preenchido antes do "Salvar"](prints/P03-homolog-cen01-formulario-antes-de-salvar.png) |
| CEN-01, reaberto em "Visualizar": o "CST" voltou com `0` | ![P04 legado — aba ICMS da configuração salva, campo "CST" com 0](prints/P04-homolog-cen01-visualizar-cst-00-gravado.png) |
| CEN-05 e CEN-06, reabertos: as duas modalidades de código 0 selecionadas | ![P05 legado — "Margem valor agregado (%)" e "Preço tabelado ou máximo sugerido" selecionadas](prints/P05-homolog-cen05-cen06-modalidades-codigo-0-gravadas.png) |
| CEN-02, depois da edição que trocou o CST 10 por `0` | ![P06 legado — configuração reaberta com "CST" 0 depois da edição](prints/P06-homolog-cen02-edicao-cst-00-gravado.png) |
| CEN-03 e CEN-11: reedição mudando só a natureza manteve o `0`, e a grid mostra `0 53 7 7` | ![P07 legado — configuração reaberta com "CST" 0 depois de reeditada](prints/P07-homolog-cen03-reedicao-mantem-cst-00.png) |

### P08 a P11 — não regressão e o que ficou a confirmar

| Estado | Print |
|---|---|
| CEN-04, CEN-07 e CEN-10: CST IPI `0` gravado, CST ICMS vazio ao lado do CSOSN `400`, Enquadramento/PIS/COFINS como informados | ![P08 legado — configuração com CST IPI 0 e CST ICMS vazio](prints/P08-homolog-cen04-cst-ipi-00-gravado.png) |
| CEN-09: a Reforma Tributária barrada no "Salvar", com os quatro campos de IPI/PIS/COFINS em vermelho | ![P09 legado — quatro campos obrigatórios em vermelho ao salvar a configuração da Reforma](prints/P09-homolog-cen09-reforma-barrada-sem-ipi-pis-cofins.png) |
| CEN-09, depois de completar os obrigatórios: gravou com CST ICMS e modalidades vazios | ![P10 legado — configuração da Reforma salva, aba ICMS com CST vazio](prints/P10-homolog-cen09-reforma-salva-com-icms-vazio.png) |
| CEN-12: depois do "Fechar" sem salvar, a grid continua com `0 53 7 7` na 792 | ![P11 legado — grid das quatro configurações de teste depois do fechar sem salvar](prints/P11-homolog-cen12-fechar-sem-salvar-grid.png) |
| CEN-09: os quatro avisos que a tela dá ao barrar o "Salvar" — um por campo obrigatório | ![P12 legado — quatro mensagens nomeando CST IPI, Enquadramento Legal IPI, CST PIS e CST COFINS](prints/P12-homolog-cen09-avisos-dos-campos-obrigatorios.png) |

## Histórico

- 2026-12-22 — validação aberta por Matheus Nascimento. Triagem CONFIRMADA como NOVA por decisão do testador
  (exceção: correção na própria tela legada; card como único oráculo; sem padrões de tela nova e sem
  `qa-responsividade`). Entrega confirmada na homolog pelo testador.
- 2026-12-22 — **Playwright, legado** (`http://homologlegado.gcpro.com.br/`, `admin1`, janela 1920×1080, dpr 1):
  login, Faturamento > Parâmetros > "Configuração de Impostos", "NOVO", abas "INFORMAÇÕES GERAIS" / "ICMS" /
  "IPI / PIS / COFINS", "Fechar" com "Sim" na confirmação, e três buscas (unidades 1, 2 e 10). **Nada gravado.**
  A legado respondeu da máquina do agente — não foi preciso usar a VM.
- 2026-12-22 — previsão corrigida antes do teste: o testador supunha que a legado só abriria na VM; ela abriu
  direto. Os cenários ficam com o agente, sem passo a passo (exceto o CEN-13, a combinar).
- 2026-12-22 — levantamento da tela, por leitura (sem gravar): o campo "CST" (`#idIcms`) tem máscara de 3 dígitos e
  mostra a descrição do código ao lado — com `0` digitado, a tela exibe **"Tributada integralmente"** (P02), o que é
  evidência de que a linha de código 0 existe na tabela de domínio do CST ICMS (**DV-01** do card, parte dele).
  "Modalidade ICMS" tem valor `0` = "Margem valor agregado (%)" (última opção da lista, não a primeira) e
  "Modalidade ICMS-ST" tem valor `0` = "Preço tabelado ou máximo sugerido"; **nenhuma das duas listas tem opção
  vazia**. Os blocos "Modalidade ICMS", "Base Cálculo" e as alíquotas só aparecem com o CFOP preenchido e o CST em
  `[0, 10, 20, 30, 51, 70, 90]`; a "Modalidade ICMS-ST" só com CST `10`, `30` ou `70` (ou CSOSN 201/202/203/900).
  O "Salvar" envia `IdIcms: $("#idIcms").val()` sem conversão — confirma o card: "o front da tela legada… envia o
  valor digitado sem alterá-lo".
- 2026-12-22 — massa levantada nas três unidades da LOJA (METALVALE, L A MASO ME, FERNANDA AOUDE MASO ME): as 29 + 16
  configurações existentes usam **CSOSN** (400, 101, 102, 103, 900) — **nenhuma tem CST ICMS preenchido**. Não há,
  portanto, a "configuração existente com CST ICMS 10" que o CT-02 pede: o CEN-02 passa a editar a configuração
  criada no CEN-05 (que nasce com CST `10`).
- 2026-12-22 — OK do testador para gravar nos CEN-01 a CEN-12; **CEN-13 deixado de fora por decisão dele**
  ("deixa o CEN-13 de fora").
- 2026-12-22 — registros de teste criados na unidade **L A MASO ME** (id 2), que é a unidade da sessão (empresa LOJA,
  usuário ADM_PROD_1) — o cadastro não tem campo de unidade, ela vem da sessão: **792** "QA 2955 - CST ICMS 00
  (reeditado)" e **793** "QA 2955 - Modalidades 0", as duas no CFOP 5401. A excluir no encerramento.
- 2026-12-22 — CEN-01 (discriminante) **CONFORME**: a entrega está na homolog. O POST
  `/ConfiguracaoImposto/Post` levou `IdIcms=0` e o valor voltou gravado.
- 2026-12-22 — a aba "IPI / PIS / COFINS" barra o "Salvar" sem CST IPI, Enquadramento, CST PIS e CST COFINS
  (quatro campos com `has-error`, sem mensagem de texto). Não é do card — é obrigatoriedade preexistente da tela;
  os cenários usam 53 / 999 / 07 / 07, como o card pai faz nos passos para reproduzir.
- 2026-12-22 — previsão errada: eu esperava que o CT-01 do card bastasse com "CFOP, natureza, CST, modalidade, base e
  alíquota"; a tela exige também os quatro campos da aba IPI/PIS/COFINS. Revelou que o CT-01 do card está
  incompleto como roteiro — não é defeito da entrega.
- 2026-12-22 — CEN-04, CEN-07, CEN-10 **CONFORMES** no mesmo registro (**794** "QA 2955 - CST IPI 00"): CST IPI `0`
  gravado e reaberto, com a descrição "Entrada com Recuperação de Crédito" (evidência de que a linha de código 0
  existe também na tabela de domínio do CST IPI — mais uma parte do **DV-01**); CST ICMS **vazio** ao lado de um
  CSOSN preenchido; CSOSN, Enquadramento, CST PIS e CST COFINS como informados.
- 2026-12-22 — registro **795** "QA 2955 - Reforma Tributaria" criado (CST IBS `000 - Tributação integral`,
  Classificação Tributária `000001`). A excluir no encerramento, com as outras três.
- 2026-12-22 — CEN-09 e CEN-08 renderam os achados 2 e 1: em nenhum dos dois a entrega gravou `0` onde o usuário não
  preencheu (é o que a RN-04 protege), mas o roteiro do card descreve um estado que o formulário da tela não permite.
- 2026-12-22 — previsão errada: eu esperava que a configuração da Reforma Tributária salvasse sem nenhum imposto
  antigo, como o CT-06 descreve; a tela exige os quatro campos da aba IPI/PIS/COFINS. Revelou que o CT-06 foi escrito
  a partir do código do salvamento, não da tela — e que a trava que impede aquele caso é do formulário, anterior a
  esta entrega.
- 2026-12-22 — CEN-12 **CONFORME**: "Fechar" depois de alterar o CST não disparou nenhuma requisição de gravação.
- 2026-12-22 — `atrito:` o modelo `cadastro.md` não tem cenário para "o registro que já estava certo sobrevive a uma
  reedição que não toca no campo" — foi o CEN-03, derivado da RN-08 do card, e é o cenário que prova que a correção
  pegou na rotina de alteração. Candidato para a `qa-manutencao`.
- 2026-12-22 — **previsão errada, corrigida:** eu havia registrado que a tela barra a configuração da Reforma
  Tributária "sem nenhuma mensagem". Está errado — ela mostra **quatro avisos**, um por campo ("O preenchimento do
  campo “CST IPI” é obrigatório.", e iguais para "Enquadramento Legal IPI", "CST PIS" e "CST COFINS"). O erro foi de
  medição: li o `#toast-container` 10 s depois do clique, e o toastr já havia sumido. Remedido lendo o container a
  300 ms, 1 s, 1,7 s e 2,4 s do clique (P12). Lição: **aviso efêmero se mede no instante do clique**, não no fim da
  espera pela resposta.
- 2026-12-22 — levantamento da obrigatoriedade, por leitura do HTML e do `Content/js/common.js`: a tela tem **seis**
  campos com o atributo `validation` — "CFOP", "Natureza da Operação", "CST IPI", "Enquadramento Legal IPI",
  "CST PIS" e "CST COFINS". **Nenhum campo da aba ICMS é obrigatório** (nem o CST ICMS, nem o CSOSN). A trava está
  na função `formValid` do `common.js`, comum a todas as telas da legado, e não depende da "Nova Reforma Tributária"
  estar marcada. `addNotification` dispara um `toastr.error` por campo.
- 2026-12-22 — **decisão do testador:** os três pontos levantados foram **descartados**, sem virar FAL nem CONF.
  - **Achado 1** (o crit. 6 fala em "nos quatro campos", mas o CST IPI é obrigatório e a "Modalidade ICMS" não tem
    opção vazia — envia `3`): descartado. Nenhum dos quatro virou `0`, que é o que a RN-04 protege.
  - **Achado 3** (o campo exibe `0` e o crit. 1 diz "exibe 00"): descartado. O valor foi gravado e é identificado
    pela descrição "Tributada integralmente"; o próprio card manda digitar `0` nos passos.
  - **Achado 2** (o CT-06 pede salvar a Reforma sem os impostos antigos e a tela exige os quatro de IPI/PIS/COFINS):
    descartado depois de aprofundado. A trava é do formulário, é anterior a esta entrega, mora em arquivo comum a
    todas as telas, avisa o usuário campo a campo, e o que a RN-06 protege — a Reforma continuar salvando com os
    campos do ICMS vazios — está preservado (P10). Fica a observação, fora do card: configuração de Reforma gravada
    sem os campos de IPI/PIS/COFINS não é reeditável pela tela legada sem preenchê-los — é o espelho do **R-07** do
    card pai 2954, que registra o mesmo para a tela do sistema novo.
- 2026-12-22 — os quatro registros de teste (792, 793, 794 e 795) foram **excluídos** pelo "Excluir" da grid, cada um
  com a confirmação "Deseja realmente excluir esta Configuração de Imposto?" → "Sim". A busca por "QA 2955" na
  unidade L A MASO ME não devolve mais nenhum: **a base ficou como estava**.
- 2026-12-22 — rodada **ENCERRADA**. Resultado **CONFORME** por decisão do testador, com o CEN-13 (CT-08) em aberto;
  o conferidor calculava INCONCLUSIVO por esse cenário, e a divergência foi mostrada a ele antes de publicar.
- 2026-12-22 — o `conferir_relatorio.py` recusou "Resultado CONFORME" com o CEN-13 em NÃO VERIFICADO. Mantive o
  relatório em **INCONCLUSIVO** (a régua do time, sem contornar) e publiquei **APROVADO** no card, como o testador
  decidiu, com a ressalva do CT-08 no texto do comentário. A divergência está dita nos dois lados.
- 2026-12-22 — comentário de resultado publicado no card 2955 pelo MCP do Azure (`action: add`, `format: Markdown`):
  **id 3411349**, primeira linha "QA — card 2955 · … · rodada r1: APROVADO". Corrigir depois é `action: update` no
  mesmo id. Não há PDF a anexar: sem itens FAL ou OBS, o `preparar_entrega_dev.py --sempre-pdf` não gerou a pasta
  `anexos-dev/`.
- 2026-12-22 — aprendizado da rodada gravado: linha em `evolucao/metricas.md`; no débito de cobertura, "persistência
  reaberta" zerada (medida, é o objeto do card) e "integração externa real" em 1 rodada sem medir (o CT-08); três
  candidatos novos em `evolucao/candidatos.md` com o OK do testador — **CAND-006** (aviso efêmero lido depois de
  sumir, CONFIRMADO pelo critério de integridade da evidência), **CAND-007** (a triagem não tem categoria para a
  parte que é a própria legado) e **CAND-008** (falta no modelo de cadastro o cenário da reedição que não toca no
  campo) — e uma ocorrência somada ao **CAND-002** (a busca de commits do MCP não achou o commit da entrega).
  `manutencao_devida.py`: devida, por outro gatilho (3 cópias do qa-gcpro mudaram na origem).
