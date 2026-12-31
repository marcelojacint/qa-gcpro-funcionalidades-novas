# Funcionalidade — aba IBS / CBS / IS na Configuração de Impostos (Reforma Tributária)

O que a funcionalidade faz na homolog, confirmado em validações. É o ponto de partida do reteste e de todo card
que mexer na mesma área. Cada item traz a fonte: `(card NNNN rN, AAAA-MM-DD, testador)`.

> **Atualizado na r2 (2026-12-27/29).** O que a r1 registrou e a r2 desmentiu está reescrito, com a data nova.
> Quem ler só a r1 vai errar em três pontos: a aba **já existe** na .NET Core, as tabelas oficiais de IS **já
> foram carregadas** e o bloco de IS **já grava**.

## Onde fica

- **Nas duas telas**, desde a entrega de 24/12/2026:
  - legada: `http://homologlegado.gcpro.com.br/` → Faturamento > Parâmetros > Configuração de Impostos;
  - .NET Core: `https://homolog.gcpro.com.br/Faturamento/ConfiguracaoImposto`.
  Na r1 só a legada tinha a aba; o porte para a .NET Core veio depois. *(card 2674 r2, 2026-12-27)*
- A aba **"IBS / CBS / IS"** é a quarta, depois de "INFORMAÇÕES GERAIS", "ICMS" e "IPI / PIS / COFINS". Ela só
  aparece quando o checkbox **"Nova Reforma Tributária"** (na .NET Core, `#ci-reforma-tributaria`), na aba
  "INFORMAÇÕES GERAIS", está marcado — some e volta na hora, sem salvar. *(card 2674 r1, 2026-12-23; confirmado
  na .NET Core em r2)*
- **As duas telas leem o mesmo banco:** o registro criado na legada aparece na listagem da .NET Core e vice-versa.
  Vale para montar massa numa tela e conferir na outra. *(card 2674 r2, 2026-12-27)*

### Como navegar sem quebrar a tela

- **Legada:** navegar direto para `/ConfiguracaoImposto/Index` **quebra o JS da tela**: depois do "Buscar", a
  página vira `/Get` e `abrirVisualizar`/`abrirEditar` param de funcionar. Entrar sempre pelo menu
  (`jQuery('#linkConfiguracaoImpostoIndex').trigger('click')`). *(card 2674 r1, 2026-12-23)*
- **.NET Core:** o filtro **"Unidade de Negócio"** começa na unidade da sessão; buscar um registro de outra
  unidade volta vazio até trocá-lo (a LOJA é `1`, L A MASO ME é `2`, FERNANDA AOUDE MASO ME é `10`). Busca vazia
  quase sempre é esse filtro, não ausência do registro. *(card 2674 r2, 2026-12-27)*
- **.NET Core, pelo Playwright:** as ações da grid são `<button onclick="abrirVisualizar(<id>)">`, não `<a>`; as
  abas dentro do modal se alcançam por `.uk-open .uk-modal-dialog li a`; o "CANCELAR" da confirmação de exclusão
  é `.uk-modal.uk-open .uk-modal-dialog button.uk-modal-close`. *(card 2674 r2, 2026-12-27)*

## Correlação com a legado

Classificada **NOVA**: a Reforma Tributária não existia em lugar nenhum do GCPro antes deste card. A tela que a
recebeu primeiro foi a legada, mas a aba é funcionalidade nova dentro dela — não é troca de tela, e nada foi
comparado com a legado. Segue o precedente do card 2955 r1, da mesma tela. *(card 2674 r1, 2026-12-23,
Matheus Nascimento)*

Na r2 a aba chegou também à **tela .NET Core**. Ali valem os padrões das telas novas e a `qa-responsividade`, que
não se aplicam à legada. A classificação do card não mudou: segue NOVA. *(card 2674 r2, 2026-12-27)*

## Regras confirmadas

### Cascata CST → Classificação Tributária (IBS/CBS)

- São **18 CSTs** de IBS/CBS e **170** `cClassTrib`. Todo `cClassTrib` começa pelos três dígitos do seu CST
  (RN-02), sem exceção na carga inteira — reconferido na r2 por consulta ao banco (bloco M1.5, resultado vazio).
  *(card 2674 r1 e r2, consulta ao banco)*
- Escolher o CST recarrega a lista de classificação e **limpa** a que já estava escolhida. Vale nas duas telas.
- O **CST 220 "Alíquota fixa" não tem nenhuma classificação cadastrada** — é o único dos 18 nessa situação. A
  lista fica vazia, o select desabilitado e aparece o toastr vermelho **"Nenhuma Classificação Tributária
  encontrada para o CST informado (IBS)."**. Como a classificação é obrigatória, **o CST 220 não tem como ser
  salvo**. Aceito pelo testador: os códigos 220001-220003 saíram da carga por estarem sem vigência na
  NT 2025.002 v1.71. *(card 2674 r1, 2026-12-23)*
- Na .NET Core o modal da lupa chama-se **"SELECIONE O CST IBS/CBS"**, tem campo "Filtrar..." e traz os 18 numa
  página só; na legada é o **"Resultado da Pesquisa"**, com filtro e rodapé "Mostrando N a N de 18 linhas".
  *(card 2674 r2, 2026-12-27)*

### Campos que cada CST habilita

Medido CST a CST nas **duas** telas, com o mesmo resultado:

- **Alíquota de redução** habilita em exatamente **três** CSTs: 200, 222 e 515.
- **Diferimento** habilita em exatamente **dois**: 510 e 515.
- 400, 410, 550 e 830 **zeram e travam** os campos de alíquota (a carga efetiva vai a "0,0000%").
- O painel **MONOFÁSICO** só abre no CST **620**.
- O CST **011 "Tributação com alíquotas uniformes reduzidas"** **não** habilita a redução, apesar do nome — ali a
  alíquota reduzida já é a própria alíquota informada. *(card 2674 r1, 2026-12-23, varredura dos 18 CSTs;
  reconferido na .NET Core em r2, 11 CSTs)*

### Cálculo

- A **alíquota efetiva** usa `alíquota × (1 − %redução) × (1 − %diferimento)` — multiplica o diferimento, não
  subtrai. Alíquota 10,00 com diferimento 50 dá **"5,0000%"**. O RF-08 do card descreve a subtração, que daria
  −40,00; o texto do card é que está errado. *(card 2674 r1, 2026-12-23, decisão do testador)*
- A **"Carga efetiva total (IBS + CBS)"** acompanha as três linhas em tempo real, nas duas telas. Com 1,23 / 4,56
  / 7,89 e sem redução, dá **13,6800%**; com 50% de redução no IBS estadual, **13,0650%**.
- A máscara de percentual **impede sair de 0 a 100**: "101" vira "1,01", "1000" vira "10,00", "99999" vira
  "100,00" e "-1" vira "0,01". *(card 2674 r1, 2026-12-23)*

### Crédito presumido

- Cada painel **PRESUMIDO** (IBS e CBS) tem lupa de código e percentual: `idCredPresIBS`/`pCredPres` e
  `idCredPresCBS`/`percentualCreditoPresumidoCBS`.
- A tabela `Administracao_CreditoPresumido_IBSCBS` tem **13** linhas, todas ativas, com as colunas `TributoIBS` e
  `TributoCBS`. **Cada lupa filtra pelo tributo do seu painel**: a do IBS traz **10** (1, 2, 3, 4, 7, 8, 10, 11,
  12, 13 — faltam o 5, o 6 e o 9) e a do CBS traz **11** (1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13 — faltam o 7 e o
  8). Não é falta de carga: é o filtro certo. A mesma separação nas duas telas. *(card 2674 r1, 2026-12-23;
  conferida código a código na .NET Core em r2)*
- **Apagar o código do crédito presumido e salvar grava vazio** (legada, PR 783): reaberto, o campo mostra **"0"**, o
  mesmo que uma configuração que nunca teve crédito. Editar sem mexer no crédito mantém o código. Mas o
  **percentual continua gravado** sem código (10,00 / 20,00 na 804) — OBS-04 da r3, sugestão de zerar junto.
  *(card 2674 r3, 2026-12-31)*

### Ad rem

- Os três ad rem (IBS, CBS, IS) são `decimal(15,4)` e **não têm teto**: a tabela tem **16** *checks* e **nenhum**
  cita `AdRem` — eles cobrem só alíquotas e percentuais (≤ 100) e o tipo monofásico (0 a 4). "1234,5678" é
  aceito, gravado e relido com as quatro casas, nas duas telas. *(card 2674 r1; estrutura confirmada por consulta
  na r2, bloco M2.3)*
- Com o CST 620 e os painéis monofásicos abertos, os **sete** campos de ad rem nascem **"0,0000"**:
  `adRemPadraoIBS`, `adRemIBSReten`, `adRemIBSRest`, `adRemPadraoCBS`, `adRemCBSReten`, `adRemCBSRest` e
  `adRemIS`. Na r1 os três do IBS nasciam "0,00" (OBS-02), corrigido na r2. *(card 2674 r2, 2026-12-27)*
- Os ad rem de IBS e CBS **só aparecem** com o CST 620 e um "Tipo de Operação" monofásica escolhido; o do IS fica
  sempre visível no bloco. *(card 2674 r2, 2026-12-27)*

### Imposto Seletivo (IS)

**As tabelas oficiais foram carregadas em 24/12/2026.** O que a r1 descreveu (tabelas vazias, select sem opção,
salvamento travado) não vale mais.

- `Administracao_CST_IS`: **5** linhas — 000 "Tributação integral", 200 "Alíquota reduzida", 400 "Isenção",
  410 "Imunidade e não incidência" e 550 "Suspensão". Colunas: `Id tinyint`, `CST varchar(5)`,
  `Descricao varchar(200)`.
- `Administracao_ClassTrib_IS`: **39** linhas, distribuídas **000 → 7, 200 → 15, 400 → 2, 410 → 11, 550 → 4**.
  Colunas: `Id smallint`, `IdCST tinyint`, `CodigoClassTrib varchar(10)`, `Nome varchar(200)`. Nenhuma órfã e
  nenhum CST sem classificação. *(card 2674 r2, 2026-12-28, consulta ao banco M1.1, M1.2 e M1.4)*
- **Todo `cClassTribIS` começa pelos três dígitos do seu CST de IS**, como em IBS/CBS — o card só escreve a RN-02
  para IBS/CBS, mas a carga oficial segue o mesmo padrão. *(card 2674 r2, 2026-12-28, M1.3)*
- O checkbox **"Tributa Imposto Seletivo (IS)"** nasce **desmarcado**, inclusive em registro antigo — a coluna
  `TributaIS` é `bit` com padrão `((0))`.
- O bloco traz o aviso literal: **"O Imposto Seletivo entra em vigor em 2027. Os campos são cadastrados agora e
  ainda não são enviados na nota."**
- **"CST do IS" é campo de texto com lupa** (`#btnPesquisarCstIS` → `ReformaTributaria.pesquisarCstIS()`), não
  mais o select da r1; **também aceita o código digitado** ("000" + Tab resolve para "000 - Tributação integral"
  e dispara a cascata). Na legada o modal da lupa do IS **não tem filtro nem rodapé de contagem**, ao contrário
  do modal do CST do IBS/CBS — aceito pelo testador só para este card. *(card 2674 r2, 2026-12-28, CONF-08)*
- **"Unidade tributável IS" é `<select>`** com "Selecione...", **UN, KG, L, M³ e MWh** (as cinco do RF-22,
  inclusive o "L", que o comentário do dev de 24/12 não cita). As unidades de **IBS e CBS continuam
  `<input type="text" maxlength="6">`** com placeholder "Ex.: LT, KG", e aceitam qualquer texto ("XXZZ" foi
  gravado) — o RF-22 só pede o select no bloco de IS, então isto é pergunta, não falha. Aceito pelo testador só
  para este card. *(card 2674 r2, 2026-12-28, CONF-09)*
- **O bloco grava e relê inteiro**, nas duas telas: CST, classificação, alíquota, ad rem e unidade voltam na
  reabertura, e o banco confirma (`TributaIS = 1`, `CSTIS`, `ClassificacaoTributariaIS`, `AliquotaIS`, `AdRemIS`,
  `UnidadeTributavelIS`). O beco sem saída da r1 (FAL-03) acabou. *(card 2674 r2, 2026-12-27)*
- Obrigatórios do bloco, quando "Tributa IS" está marcado: **"O preenchimento do campo "CST do IS" é
  obrigatório."** e **"O preenchimento do campo "Classificação Tributária do IS" é obrigatório."**

### Estrutura da tabela de reforma

`Faturamento_ConfiguracaoImposto_ReformaTributaria`, **34 colunas**. *(card 2674 r2, 2026-12-28, M2.2 a M2.5)*

- `CSTIS` e `ClassificacaoTributariaIS` são `varchar(10)`; `AliquotaIS` é `decimal(5,2)`; `AdRemIS`, `AdRemIBS` e
  `AdRemCBS` são `decimal(15,4)`; `UnidadeTributavelIS/IBS/CBS` são `varchar(6)`; `TributaIS` é `bit` com padrão
  `((0))` e `Ativo` é `bit` com padrão `((1))`.
- Índices: `PK_Faturamento_ConfiguracaoImposto_ReformaTributaria` (CLUSTERED, `Id`) e
  **`UQ_FCIRT_IdConfiguracaoImposto`** (NONCLUSTERED, único) — **uma linha de reforma por configuração**.
- Chaves estrangeiras: `FK_ClassTrib_IS_CST`, `FK_ClassTrib_CST`, `FK_FCIRT_CFOP` e
  `FK_FCIRT_ConfiguracaoImposto` em **CASCADE**; `FK_FCIRT_UnidadeNegocio` em **NO_ACTION**. É o cascade que faz
  a exclusão da configuração levar a linha de reforma junto, sem erro de chave.

### Gravação, grid, visualização e exclusão

- **Legada** — sucesso no cadastro: **"Configuração de Imposto Cadastrado com sucesso!"**; na edição:
  **"Configuração de Imposto editada com sucesso!"**; exclusão: pergunta **"Deseja realmente excluir esta
  Configuração de Imposto?"** e responde **"Configuração de Imposto excluída com sucesso!"**.
- **.NET Core** — **"SUCESSO — Configuração de imposto cadastrada com sucesso."**, **"… atualizada com
  sucesso."**, **"… excluída com sucesso."**; a confirmação pergunta **"Deseja realmente excluir esta
  configuração de imposto?"** com "CANCELAR" e "EXCLUIR".
- **Obrigatórios, um aviso por clique na legada** (o validador do cliente para no primeiro): "Informe o CST do
  IBS/CBS.", depois "Selecione a Classificação Tributária do IBS/CBS.". **Na .NET Core vêm os dois juntos**, numa
  faixa "ATENÇÃO", com a borda de erro (`uk-form-danger`) nos dois campos. Os obrigatórios antigos da tela
  (`idIpi`, `idEnquadramentoLegalIpi`, `idPis`, `idCofins`) continuam exigidos. *(card 2674 r1 e r2)*
- **No grid, a linha de uma configuração com reforma expande com as duas tabelas**: "ICMS | IPI | PIS | COFINS" e,
  abaixo, "Código Situação Tributária | Classificação Tributária", nas duas telas; a linha sem reforma segue só com
  a primeira. Na r2 a reforma **trocava** uma pela outra (FAL-05), corrigido pelo PR 783. *(card 2674 r2 e r3)*
- O modo **"Visualizar"** de um registro com reforma abre com as **4 abas** e tudo bloqueado. Na .NET Core o
  bloqueio é um `<fieldset disabled>` que trava os **34** campos da aba, some com as lupas e deixa só o "FECHAR".
- **Apagar o "CST" do IBS/CBS limpa também a Classificação e o "Salvar" barra com "Informe o CST do IBS/CBS."**, no
  "+ NOVO" e no "Editar", nas duas telas. Na r2 a legada gravava o CST antigo do `data-cst` com mensagem de sucesso
  (FAL-04), corrigido pelo PR 783. **Passar pelo campo CST com Tab, sem alterar, não limpa a Classificação.**
  *(card 2674 r3, 2026-12-31)*
- **.NET Core: a descrição do CFOP e a Classificação Tributária (IBS/CBS e IS) aparecem inteiras em texto abaixo do
  campo**, também no "Visualizar" — resolve o corte da r2 (OBS-01 e RESP-01) em 1920, 768 e 390.
  *(card 2674 r3, 2026-12-31)*

### Desligar a reforma

- Desmarcar "Nova Reforma Tributária" e salvar **põe a flag em 0 mas não apaga a linha** da tabela de reforma: ao
  remarcar e **reabrir o registro**, todos os valores voltam (CST, classificação, alíquotas, ad rem, unidade),
  inclusive o bloco de IS. O RF-15 do card manda remover; aceito pelo testador que o certo é manter, e que o
  texto do card é que muda. Confirmado também na .NET Core. *(card 2674 r1, 2026-12-23, decisão do testador;
  r2 na .NET Core)*

### NF-e — regra corrigida em 31/12/2026 (PR 794)

A regra de 29/12 (abaixo, em histórico) somava o IBS/CBS ao total já em 2026. O PR **794** ("Hml/danfe simples
crystal", merge na `homolog` em 31/12) a corrigiu — testador: "o desenvolvedor tinha feito errado". Fonte: plano
`Documentacao/plans/2026-12-30-danfe-nt2026010-v110-plan.md`, seção 2 ("Regra definida com o Matheus em
31/12/2026").

| Emitente | CFOP não marcado | Marcado, até 28/02/2027 | Marcado, a partir de 01/03/2027 |
|---|---|---|---|
| Simples (CRT 1 e 2) e Regime Normal (CRT 3) | sem IBS/CBS, leiaute atual (o informativo 0,10%/0,90% acabou) | alíquotas do cadastro no XML, **sem somar**; leiaute novo | soma ao `vNFTot`, à fatura e ao contas a receber |
| MEI (CRT 4) | sem IBS/CBS | marcação ignorada | igual |

- **Medido no Simples (FRAN PLUS, configuração 309), 31/12:** NF-e **22.181**, CFOP marcado, três itens (R$ 79,64):
  `IBSCBS` em cada item (CST 000, cClassTrib 000001, IBS UF 0,10%, CBS 0,90%, arredondado por item), `IBSCBSTot`
  0,08 / 0,72, **sem `vNFTot`**, `vNF` = `vPag` = 79,64, sem `infAdFisco`; DANFE no leiaute novo com os quadros
  preenchidos e "VALOR TOTAL DA NOTA" 79,64; título **22181/A** de 79,64 no Contas a Receber. NF-e **22.182**, a
  309 com a reforma desmarcada: XML sem nenhum grupo de IBS/CBS, total = produtos, DANFE no leiaute atual.
  *(card 2674 r3, 2026-12-31)*
- A data de início vem de `IbsCbs:DataInicioCobranca` (ver Parâmetros). A trava de transmissão da nota da Venda/OS
  com CFOP marcado **só existe a partir dessa data**.
- Plano, também: CFOP marcado com cadastro inativo ou sem CST **bloqueia a transmissão** com a lista dos CFOPs; NF-e
  de ajuste (finalidade 3) nunca leva o grupo; nota mista — um item marcado basta para o leiaute novo; Regime
  Normal sem o grupo pode tomar a **rejeição 1115** da SEFAZ de homologação (limite conhecido do plano).
- O leiaute do DANFE é do card **2072**, não deste.

**Histórico — regra de 29/12/2026 (substituída):**

- **CFOP marcado** com "Nova Reforma Tributária": o item leva o grupo `IBSCBS` com o CST, a `cClassTrib` e as
  alíquotas da configuração, e os totais levam o `IBSCBSTot`. O IBS/CBS **soma ao total** pelo campo `vNFTot`
  (total com IBS/CBS/IS); o `vNF` não muda. O `vPag`, a duplicata do DANFE, o "VALOR TOTAL DA NOTA" do DANFE e o
  título do Contas a Receber saem com o `vNFTot`. Medido na FRAN PLUS (Simples Nacional), em 2026: produto de
  R$ 100,00 com a 309 → IBS UF 0,10, CBS 0,90, total 101,00 (NF-e 22.175). *(card 2674 r2, 2026-12-29)*
- **CFOP não marcado**: nenhum grupo de IBS/CBS no XML, quadro "TOTAL DO IBS / CBS / IS" em branco no DANFE, total
  igual ao dos produtos (NF-e 22.176, a 309 com a reforma desmarcada). Não há mais alíquota fixa.
  *(card 2674 r2, 2026-12-30)*
- **O Imposto Seletivo não vai para a nota**: XML sem `IS`/`ISTot` mesmo com o IS cadastrado; "VALOR DO IMPOSTO
  SELETIVO" em branco no DANFE.
- **"Tipo de regime de apuração do IBS e da CBS"** sai em branco no DANFE (o XML não traz o dado) — OBS-03 da r2.
- **O contas a receber da nota nasce depois da transmissão** (relato do testador): por isso a trava "nota com
  contas a receber e CFOP marcado não transmite", que o dev descreveu em 29/12, não tem como ser vista pela tela.
- **O DANFE corta a última linha das informações complementares** — não é deste card: AC-02.

### Padrões das telas novas (só .NET Core)

A tela segue o transversal já decidido: filtros sempre visíveis ("Unidade de Negócio", "CFOP", "Natureza de
Operação", "Situação"), rodapé **"Total: N registro(s)"**, paginação de 10 por página, avisos no formato
"SUCESSO / ATENÇÃO" com um texto por linha, e **sair sem salvar fecha direto**, sem a confirmação da legada.
*(card 2674 r2, 2026-12-27)*

## Parâmetros que mudam o comportamento

- **"Nova Reforma Tributária"** (checkbox da aba "INFORMAÇÕES GERAIS", padrão desmarcado): mostra ou esconde a aba
  "IBS / CBS / IS" e **troca** as colunas que a linha do grid expande.
- **"Tributa Imposto Seletivo (IS)"** (checkbox do bloco IS, padrão desmarcado): habilita a cascata do IS. Desde
  24/12 não trava mais o salvamento; segundo o dev, num ambiente **sem** a tabela oficial ele nasceria
  desabilitado com aviso — estado que esta homolog já não tem como produzir.
- **`IbsCbs:DataInicioCobranca`** (Web.config do `GPI.Web`; `IbsCbs__DataInicioCobranca` no sistema novo), padrão
  **2027-03-01**, comparado com a data de emissão: antes dela o IBS/CBS vai ao XML sem somar; depois, soma ao total,
  à fatura e ao contas a receber. Só o dev muda, na homolog, a pedido ("me avise que eu antecipo a data").
  *(PR 794, card 2674 r3)*
- **CST 620**: único que abre a monofasia e, com ela, os seis campos de ad rem de IBS e CBS.
- **CSTs 515, 620, 800, 810 e 811 não salvam** desde a entrega de 29/12/2026, nas duas telas: o "Salvar" barra com
  "O CST NNN ainda não pode ser usado: o sistema não gera a nota fiscal com ele. Escolha outro CST." (toastr na
  legada, faixa "ATENÇÃO" na .NET Core), **antes de enviar** — a trava é do navegador (`ReformaTributaria.validar()`,
  lista `CSTS_SEM_EMISSAO`, na legada). Escolher o CST continua aceito e abre os campos dele (o bloco monofásico do
  620 inteiro), que não têm como ser gravados. Com isso a monofasia e os ad rem de IBS/CBS ficam fora do alcance da
  tela. Aceito pelo testador (CONF-10). *(card 2674 r2, 2026-12-29)*

## Decisões do testador

*(Matheus Nascimento, 2026-12-23, card 2674 r1)*

- **A fórmula do diferimento é a do dev** (`× (1 − %dif)`), não a do RF-08. O card é que precisa ser corrigido:
  a fórmula escrita produziria alíquota negativa.
- **O CST 220 fica sem classificação e inutilizável** até a SEFAZ publicar.
- **A lista de CSTs com redução é fechada** (200, 222, 515 para redução; 510 e 515 para diferimento). O "e afins"
  do RF-10 sai do card.
- **Os avisos de obrigatório vêm um por vez** na legada, e isso fica como está.
- **Desligar a reforma não apaga o registro**, e esse é o comportamento desejado.

*(Matheus Nascimento, 2026-12-27/28, card 2674 r2)*

- **A rodada cobre as duas telas**, legada e .NET Core. Os padrões das telas novas e a responsividade valem só
  para a .NET Core.
- **O detalhe da linha do grid deve mostrar as duas tabelas juntas** — a de reforma e a de ICMS/IPI/PIS/COFINS —
  porque os impostos antigos seguem cadastrados e obrigatórios. É a regra de negócio que transformou o achado em
  **FAL-05**.
- **A lupa do CST do IS sem filtro** e **as unidades tributáveis de IBS/CBS em texto livre** ficam como estão,
  **só neste card** (CONF-08 e CONF-09). Não viraram regra geral.
- **O cálculo da NF-e é exercitado na FRAN PLUS**, não na LOJA: é por ela que se emite nota em homologação.

*(Matheus Nascimento, 2026-12-31, card 2674 r3)*

- **A regra do cálculo foi definida com o testador** (plano do PR 794): Simples marcado leva o IBS/CBS sem somar até
  01/03/2027; não marcado sai sem nada; MEI ignora a marcação.
- **Apagar o código do crédito presumido e deixar o percentual** é observação (OBS-04), não falha.
- **Valores da tabela de alíquotas cortados pelo "%" no celular** é problema BAIXA de responsividade (RESP-02 da r3),
  embora a r2 os tivesse dado como legíveis.
- A **797** fica como massa; a **309** fica com a reforma **desmarcada** (estado da produção).

## Massa útil

- **Configuração 797** — CFOP 5401, natureza "QA 2674 R2", unidade **LOJA** na legada (= "L A MASO ME", unidade 2,
  na .NET Core; filtre por ela e pelo CFOP 5401, a grid pagina de 10 em 10): reforma marcada, CST 200/200001,
  alíquotas 1,23 / 4,56 / 7,89, redução de 50,00 no IBS Estadual (r3), `AdRemIS = 1234,5678`,
  `UnidadeTributavelIS = KG`. **Mantida como massa** (decisão do testador, r3).
- **Configurações 804** ("QA 2674 R3", legada) e **805** ("QA 2674 R3 NET", .NET Core) — criadas e **já excluídas**
  na r3.
- **Configuração 799** — criada e **já excluída** na .NET Core (CEN-102). Era a única da base com CST 620.
- **Configuração 801** — "QA 2674 R2 NET2", criada e **já excluída** na .NET Core (CEN-115), em 29/12.
- **Configuração 309** — CFOP 5101, natureza "VENDA DE PRODUÇÃO", unidade **FRAN PLUS**, com reforma (CST
  000/000001, IBS estadual 0,10, municipal 0,00, CBS 0,90 — carga efetiva total 1,0000%). **Alterada na r2** pelo
  testador para o teste de NF-e: "Tributa IS" marcado, CST do IS 000/000001, alíquota 3,50, ad rem 1234,5678, KG.
  Em 30/12, também com "Nova Reforma Tributária" **desmarcada** (M8.3, NF-e 22.176 sem IBS/CBS). Na r3 o testador
  remarcou para a NF-e 22.181 e desmarcou de novo para a 22.182; **fica desmarcada** (decisão do testador, 31/12) —
  remarque antes de testar nota com CFOP marcado.
- **Configuração 400** — CFOP 5102, "VENDA DE MERCADORIA ADQUIRIDA", FRAN PLUS, com reforma (CST 000/000001).
- Na FRAN PLUS há uma segunda configuração **CFOP 5101**, "VENDA DE PRODUÇÃO P/ NÃO CONTRIBUINTE", **sem
  reforma** (ICMS 102 / IPI 53 / PIS 7 / COFINS 7): serve de **controle** nos testes de nota, e foi com ela que o
  testador evidenciou a FAL-05 (mesma unidade, mesmo CFOP, detalhes diferentes).
- Configuração **140** (CFOP 1102, "Compra para comercialização", sem reforma) serve à regressão: reabrir e salvar
  sem mudar valor.
- Obrigatórios antigos, para montar um cadastro rápido: CST IPI `99`, Enquadramento `999`, CST PIS `98`,
  CST COFINS `98`.
- O usuário `admin1` tem acesso às **três** unidades da base (METALVALE/1, L A MASO/2, FERNANDA AOUDE/10) — não
  serve para testar anti-IDOR.
- As consultas de banco da rodada estão em
  `validacoes/2674-aba-ibs-cbs-is-na-configuracao-de-impostos/r2-2026-12-27-matheus-nascimento/consultas-banco.sql`
  (blocos M1 a M7, só `SELECT`): contagens das tabelas oficiais, estrutura, *checks*, índices, FKs, a linha de um
  registro e as configurações usadas na nota. **Consulta de IS e de IBS/CBS deve sair sempre em par** — na r2 o
  bloco de IS foi mandado sem o gêmeo de IBS/CBS e um cenário ficou sem resposta.

## Ainda não visto

- **Notas do Regime Normal** com CFOP marcado, não marcado, mista e agrupada: a unidade do Regime Normal ainda não
  tem as informações fiscais na homolog. *(fez falta: card 2674 r3, CEN-121 a CEN-124)*
- **Nota de MEI com CFOP marcado** (a marcação deve ser ignorada): "MEI tem cliente" na homolog, não testado.
  *(card 2674 r3, CEN-132)*
- **O IBS/CBS somando ao total, à fatura e ao contas a receber**, a trava da Venda/OS e o CST 620/base de cálculo de
  2027: só com a data de cobrança antecipada pelo dev na homolog — pedir a ele. *(card 2674 r3, CEN-106, CEN-107,
  CEN-119, CEN-125)*
- **CFOP marcado com a configuração inativa barrando a transmissão** (plano do PR 794). *(card 2674 r3, CEN-133)*

- **Nota com CFOP marcado e frete, seguro, outras despesas ou desconto**, de preferência de emitente do regime
  normal (com ICMS/PIS/COFINS destacados), para medir a base de cálculo do IBS/CBS. As notas da r2 tinham esses
  valores em zero. *(fez falta: card 2674 r2, CEN-107)*
- **O comportamento de 2027** *(leitura de 28/12, antes da entrega de 29/12 — desde então as notas de 2026 já
  levam IBS/CBS quando o CFOP está marcado)* (CST 620 fora do grupo comum; base de cálculo com frete, seguro, despesas e
  desconto, menos ICMS/PIS/COFINS): **não é mensurável em 2026** — o XML de uma nota de hoje não traz grupo de
  IBS/CBS para item nenhum, a SEFAZ recusa data futura e mexer no relógio do servidor afeta todo mundo.
  *(card 2674 r2, 2026-12-28)*
- **Anti-IDOR por unidade de negócio** (abrir e salvar configuração de outra unidade pela URL): falta um usuário
  restrito a uma unidade. *(fez falta: card 2674 r1 e r2)*
- **Reexecução dos scripts** de carga (`20261123_CargaTabelasOficiaisIbsCbs.sql`, mais o de IS de 24/12) e de
  migração (`20261124_ReformaTributariaImpostoSeletivoAdRem.sql`,
  `20261124_ReformaTributariaMarcarSemApagar.sql`), para medir idempotência. Na r2 só se fez o retrato "antes"
  (CST_IS Ids 1 a 5; ClassTrib_IS Ids 1 a 39). *(fez falta: card 2674 r1 e r2)*
- **"Tributa IS" num ambiente sem a tabela oficial**: desde 24/12 a homolog tem a carga, e o estado não existe
  mais aqui. *(card 2674 r2)*
- **Validação de classificação de outro CST enviada direto ao servidor**: pela tela o caso não acontece, e forjar
  a requisição sai do que o usuário alcança. Fica para uma verificação de API. *(fez falta: card 2674 r2)*
