# Funcionalidade — aba IBS / CBS / IS na Configuração de Impostos (Reforma Tributária)

O que a funcionalidade faz na homolog, confirmado em validações. É o ponto de partida do reteste e de todo card
que mexer na mesma área. Cada item traz a fonte: `(card NNNN rN, AAAA-MM-DD, testador)`.

## Onde fica

- **Tela legada**, não a .NET Core: `http://homologlegado.gcpro.com.br/` → Faturamento > Parâmetros >
  Configuração de Impostos. A tela nova (`https://homolog.gcpro.com.br/Faturamento/ConfiguracaoImposto`) tem só
  três abas e **não** recebeu a aba da reforma nesta entrega; o porte ficou combinado para depois.
  *(card 2674 r1, 2026-12-23, Matheus Nascimento)*
- A aba **"IBS / CBS / IS"** é a quarta, depois de "INFORMAÇÕES GERAIS", "ICMS" e "IPI / PIS / COFINS". Ela só
  aparece quando o checkbox **"Nova Reforma Tributária"**, na aba "INFORMAÇÕES GERAIS", está marcado — some e volta
  na hora, sem salvar. *(card 2674 r1, 2026-12-23)*
- Navegar direto para `/ConfiguracaoImposto/Index` **quebra o JS da tela**: depois do "Buscar", a página vira
  `/Get` e `abrirVisualizar`/`abrirEditar` param de funcionar. Entrar sempre pelo menu
  (`jQuery('#linkConfiguracaoImpostoIndex').trigger('click')`). *(card 2674 r1, 2026-12-23)*

## Correlação com a legado

Classificada **NOVA**: a Reforma Tributária não existia em lugar nenhum do GCPro antes deste card. A tela que a
recebeu é a legada, mas a aba é funcionalidade nova dentro dela — não é troca de tela, e nada foi comparado com a
legado. Segue o precedente do card 2955 r1, da mesma tela. *(card 2674 r1, 2026-12-23, Matheus Nascimento)*

## Regras confirmadas

### Cascata CST → Classificação Tributária

- São **18 CSTs** de IBS/CBS e **170** `cClassTrib`. Todo `cClassTrib` começa pelos três dígitos do seu CST
  (RN-02), sem exceção na carga inteira. *(card 2674 r1, 2026-12-23, consulta ao banco)*
- Escolher o CST recarrega a lista de classificação e **limpa** a que já estava escolhida.
- O **CST 220 "Alíquota fixa" não tem nenhuma classificação cadastrada** — é o único dos 18 nessa situação. A
  lista fica vazia, o select desabilitado e aparece o toastr vermelho **"Nenhuma Classificação Tributária
  encontrada para o CST informado (IBS)."**. Como a classificação é obrigatória, **o CST 220 não tem como ser
  salvo**. Aceito pelo testador: os códigos 220001-220003 saíram da carga por estarem sem vigência na
  NT 2025.002 v1.71. *(card 2674 r1, 2026-12-23)*

### Campos que cada CST habilita

- **Alíquota de redução** habilita em exatamente **três** CSTs: 200, 222 e 515.
- **Diferimento** habilita em exatamente **dois**: 510 e 515.
- 400, 410, 550 e 830 **zeram e travam** os campos de alíquota.
- O painel **MONOFÁSICO** só abre no CST **620**.
- O CST **011 "Tributação com alíquotas uniformes reduzidas"** **não** habilita a redução, apesar do nome — ali a
  alíquota reduzida já é a própria alíquota informada. *(card 2674 r1, 2026-12-23, varredura dos 18 CSTs)*

### Cálculo

- A **alíquota efetiva** usa `alíquota × (1 − %redução) × (1 − %diferimento)` — multiplica o diferimento, não
  subtrai. Alíquota 10,00 com diferimento 50 dá **"5,0000%"**. O RF-08 do card descreve a subtração, que daria
  −40,00; o texto do card é que está errado. *(card 2674 r1, 2026-12-23, decisão do testador)*
- A **"Carga efetiva total (IBS + CBS)"** acompanha as três linhas em tempo real. Com 1,23 / 4,56 / 7,89 e sem
  redução, dá **13,6800%**; trocando para o CST 200 com 50% de redução no IBS estadual, cai para **13,0650%**.
- A máscara de percentual **impede sair de 0 a 100**: "101" vira "1,01", "1000" vira "10,00", "99999" vira
  "100,00" e "-1" vira "0,01". *(card 2674 r1, 2026-12-23)*

### Crédito presumido

- Cada painel **PRESUMIDO** (IBS e CBS) tem lupa de código e percentual: `idCredPresIBS`/`pCredPres` e
  `idCredPresCBS`/`percentualCreditoPresumidoCBS`.
- A tabela `Administracao_CreditoPresumido_IBSCBS` tem **13** linhas, todas ativas, com as colunas `TributoIBS` e
  `TributoCBS`. **Cada lupa filtra pelo tributo do seu painel**: a do IBS traz **10** (faltam o 5, o 6 e o 9, os
  únicos com `TributoIBS = 0`) e a do CBS traz **11** (faltam o 7 e o 8). Não é falta de carga — é o filtro certo.
  *(card 2674 r1, 2026-12-23)*

### Ad rem

- Os três ad rem (IBS, CBS, IS) são `decimal(15,4)` e **não têm teto**: nenhum dos 16 *checks* da tabela cita
  `AdRem`. "1234,5678" é aceito, gravado e relido com as quatro casas. O teto de 100 existe só nas alíquotas e nos
  percentuais. *(card 2674 r1, 2026-12-23)*

### Imposto Seletivo (IS)

- O checkbox **"Tributa Imposto Seletivo (IS)"** nasce **desmarcado**, inclusive em registro antigo — a coluna
  `TributaIS` é `bit` com padrão `((0))`.
- O bloco traz o aviso literal: **"O Imposto Seletivo entra em vigor em 2027. Os campos são cadastrados agora e
  ainda não são enviados na nota."**
- **As tabelas `Administracao_CST_IS` e `Administracao_ClassTrib_IS` existem e estão vazias** — a SEFAZ não
  publicou as tabelas oficiais. Por isso o select "CST do IS" só oferece "Nenhum CST do IS cadastrado (tabela
  oficial ainda não publicada)".
- **Marcar o checkbox trava a configuração inteira:** o "CST do IS" vira obrigatório e está desabilitado, o
  "Salvar" responde **"O preenchimento do campo "CST do IS" é obrigatório."** e **nada grava**, nem as outras
  abas. A única saída é desmarcar, e a mensagem não diz isso. **(FAL-03 do card 2674 r1 — em aberto)**
  *(card 2674 r1, 2026-12-23)*

### Gravação, grid, visualização e exclusão

- Sucesso no cadastro: **"Configuração de Imposto Cadastrado com sucesso!"**; na edição: **"Configuração de
  Imposto editada com sucesso!"**.
- Obrigatórios da aba, **um aviso por clique** (o validador do cliente para no primeiro): **"Informe o CST do
  IBS/CBS."**, depois **"Selecione a Classificação Tributária do IBS/CBS."**. Os obrigatórios antigos da tela
  (`idIpi`, `idEnquadramentoLegalIpi`, `idPis`, `idCofins`) continuam exigidos e marcam os quatro de uma vez.
- No grid, a linha de uma configuração **com** reforma expande com "Código Situação Tributária | Classificação
  Tributária"; as demais seguem com "ICMS | IPI | PIS | COFINS". As duas convivem sem quebra.
- O modo **"Visualizar"** de um registro com reforma abre com as **4 abas**, e a aba nova traz os 22 campos
  **todos `readonly`**, com os valores gravados.
- Excluir pergunta **"Deseja realmente excluir esta Configuração de Imposto?"** e responde **"Configuração de
  Imposto excluída com sucesso!"**, sem erro de chave estrangeira: a `FK_FCIRT_ConfiguracaoImposto` está em
  **CASCADE** e leva a linha de reforma junto. *(card 2674 r1, 2026-12-23)*

### Desligar a reforma

- Desmarcar "Nova Reforma Tributária" e salvar **põe a flag em 0 mas não apaga a linha** da tabela de reforma: ao
  remarcar e **reabrir o registro**, todos os valores voltam (CST, classificação, alíquotas, ad rem, unidade). O
  RF-15 do card manda remover; aceito pelo testador que o certo é manter, e que o texto do card é que muda.
  *(card 2674 r1, 2026-12-23, decisão do testador)*

## Parâmetros que mudam o comportamento

- **"Nova Reforma Tributária"** (checkbox da aba "INFORMAÇÕES GERAIS", padrão desmarcado): mostra ou esconde a aba
  "IBS / CBS / IS" e troca as colunas que a linha do grid expande.
- **"Tributa Imposto Seletivo (IS)"** (checkbox do bloco IS, padrão desmarcado): habilita a cascata do IS — e, hoje,
  trava o salvamento (FAL-03).

## Decisões do testador

Todas de *(Matheus Nascimento, 2026-12-23, card 2674 r1)*:

- **A fórmula do diferimento é a do dev** (`× (1 − %dif)`), não a do RF-08. O card é que precisa ser corrigido:
  a fórmula escrita produziria alíquota negativa.
- **O CST 220 fica sem classificação e inutilizável** até a SEFAZ publicar. A mensagem é clara e o bloqueio
  protege contra gravar classificação inválida.
- **A lista de CSTs com redução é fechada** (200, 222, 515 para redução; 510 e 515 para diferimento). O "e afins"
  do RF-10 sai do card.
- **Os avisos de obrigatório vêm um por vez** na aba nova, e isso fica como está — embora os obrigatórios antigos
  da mesma tela marquem os quatro campos de uma vez.
- **Desligar a reforma não apaga o registro**, e esse é o comportamento desejado.
- **O escopo da rodada foi só a tela legada.** O porte da aba para a .NET Core é etapa posterior, não falha deste
  card.

## Massa útil

- **Configuração 309** — CFOP 5101, unidade **FRANPLUS**, a **única** da base com reforma: CST 000, classificação
  000001, IBS estadual 0,10, CBS 0,90, `TributaIS = 0` e campos de IS em `NULL`. É a linha Id 3 da tabela de
  reforma. Não mexer: é massa de outro uso. *(card 2674 r1, 2026-12-23)*
- Configuração **140** (CFOP 1102, "Compra para comercialização") serviu ao teste de regressão: reaberta e salva
  sem mudança de valor.
- O registro de teste da rodada (CFOP 5401, natureza "QA 2674", id 796, unidade LOJA) foi **excluído** no fim. A
  base ficou sem rastro.
- Obrigatórios antigos, para montar um cadastro rápido: CST IPI `99`, Enquadramento `999`, CST PIS `98`,
  CST COFINS `98`.
- O usuário `admin1` tem acesso às **três** unidades da base (METALVALE/1, L A MASO/2, FERNANDA AOUDE/10) — não
  serve para testar anti-IDOR.

## Ainda não visto

- **Gravar e reler o bloco de IS** — impedido pela FAL-03. *(fez falta: card 2674 r1)*
- **Anti-IDOR por unidade de negócio** (abrir e salvar configuração de outra unidade pela URL): falta um usuário
  restrito a uma unidade. *(fez falta: card 2674 r1)*
- **Reexecução dos scripts** de carga (`20261123_CargaTabelasOficiaisIbsCbs.sql`) e de migração
  (`20261124_ReformaTributariaImpostoSeletivoAdRem.sql`, `20261124_ReformaTributariaMarcarSemApagar.sql`), para
  medir idempotência. *(fez falta: card 2674 r1)*
- **NF-e transmitida à SEFAZ** com o CFOP da configuração de reforma, para conferir que o XML sai sem o grupo de
  IS. *(fez falta: card 2674 r1)*
- **A lupa do crédito presumido do CBS** foi lida só no total (11 linhas) e na primeira página; as 11 não foram
  conferidas uma a uma. *(fez falta: card 2674 r1)*
