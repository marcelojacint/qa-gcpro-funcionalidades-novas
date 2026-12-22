# Funcionalidade — campos fiscais com valor 00 na Configuração de Impostos (tela do legado)

O que a funcionalidade faz na homolog, confirmado em validações. É o ponto de partida do reteste e de todo card
que mexer na mesma área. Cada item traz a fonte: `(card NNNN rN, AAAA-MM-DD, testador)`.

## Onde fica

- **Tela do legado** (`http://homologlegado.gcpro.com.br/`), menu **Faturamento > Parâmetros > "Configuração de
  Impostos"** (`#linkConfiguracaoImpostoIndex`). O submenu "Parâmetros" precisa ser aberto antes; o link fica
  invisível com ele fechado. Título da tela: "Configurações de Impostos". *(card 2955 r1, 2026-12-22, Matheus Nascimento)*
- Existe a tela equivalente no **sistema novo**, que o card 2954 declara correta ("grava o valor 00 normalmente —
  verificado ponta a ponta"). Qual das duas é servida depende de a opção de menu estar chaveada no ambiente
  (DV-02 do 2954). *(card 2955 r1, 2026-12-22, do card)*
- A tela abriu **direto da máquina do agente**, sem VM. *(card 2955 r1, 2026-12-22, Matheus Nascimento)*
- A busca filtra por **Unidade Negócio** (METALVALE PRODUTOS PARA CALC LTDA = 1, L A MASO ME = 2, FERNANDA AOUDE
  MASO ME = 10), CFOP, "Descrição Natureza Operação" e "Ativo" (Sim/Não/Todos). O cadastro **não tem campo de
  unidade**: ela vem da sessão — com `admin1` na LOJA, os registros nasceram na **L A MASO ME (2)**.
  *(card 2955 r1, 2026-12-22, Matheus Nascimento)*
- Abas do formulário: "INFORMAÇÕES GERAIS", "ICMS", "IPI / PIS / COFINS" e, só com "Nova Reforma Tributária"
  marcada, "IBS / CBS / IS". *(card 2955 r1, 2026-12-22)*

## Correlação com a legado

Caso fora do padrão dos dois repositórios: **o card corrige a própria tela legada**, não é funcionalidade nova nem
troca de tela. Classificado NOVA por decisão do testador, com o card como único oráculo, sem padrões de tela nova e
sem `qa-responsividade`. A tela **não está no `padroes-legado/` do qa-gcpro** — nunca passou por paridade.
*(card 2955 r1, 2026-12-22, Matheus Nascimento — ver `triagem.md` da rodada)*

## Regras confirmadas

- **O valor `0` grava nos quatro campos**, no cadastro e na edição: CST ICMS, CST IPI, Modalidade ICMS e Modalidade
  ICMS-ST. Reabrindo em "Visualizar" ou em "Editar", o valor está lá. *(card 2955 r1, 2026-12-22, Matheus Nascimento)*
- **Reeditar um registro que já tem `00`, sem tocar no campo, não apaga o valor** — a RN-08 do 2954 ("a tela legada
  corrompe o dado mesmo quando ele nasceu correto") deixou de valer. *(card 2955 r1, 2026-12-22)*
- **Campo em branco continua em branco:** com CSOSN preenchido e CST ICMS vazio, o CST não vira `0`.
  *(card 2955 r1, 2026-12-22)*
- **Campos obrigatórios da tela — seis, pelo atributo `validation`:** "CFOP", "Natureza da Operação", "CST IPI",
  "Enquadramento Legal IPI", "CST PIS" e "CST COFINS". **Nenhum campo da aba ICMS é obrigatório** (nem CST ICMS, nem
  CSOSN). Faltando um, o "Salvar" não envia nada e a tela avisa um a um: "O preenchimento do campo “CST IPI” é
  obrigatório." (idem para os outros). A trava é a `formValid` do `Content/js/common.js`, comum a todas as telas da
  legado. *(card 2955 r1, 2026-12-22, Matheus Nascimento)*
- **O aviso é efêmero (toastr):** some em ~5 s. Ler o `#toast-container` depois disso mostra vazio e faz parecer que
  a tela barrou calada. Medir no instante do clique. *(card 2955 r1, 2026-12-22 — previsão errada da rodada)*
- **Campos com descrição do código ao lado:** CST ICMS, CSOSN, CST IPI, Enquadramento, CST PIS, CST COFINS e CST do
  IBS mostram a descrição assim que o código é digitado — `0` no CST ICMS traz "Tributada integralmente", `0` no CST
  IPI traz "Entrada com Recuperação de Crédito", `400` no CSOSN traz "Não tributada pelo Simples Nacional".
  *(card 2955 r1, 2026-12-22)*
- **Máscaras:** CST ICMS, CST IPI, CST PIS e CST COFINS aceitam 3 dígitos; CFOP e CSOSN, 4; Enquadramento, 4. Os
  campos **não mostram zero à esquerda**: `0` fica `0`, não `00`. *(card 2955 r1, 2026-12-22)*
- **Modalidade ICMS** (`comboModalidadeIcms`), opções e códigos, nesta ordem na tela: "Valor da operação" = `3`,
  "Preço Tabelado máx. (Valor)" = `2`, "Pauta (Valor)" = `1`, "Margem valor agregado (%)" = `0`. **Não há opção
  vazia**, e o formulário envia `3` quando ninguém escolheu nada. *(card 2955 r1, 2026-12-22)*
- **Modalidade ICMS-ST** (`comboModalidadeIcmsSt`): "Margem Valor Agregado %" = `4`, "Preço tabelado ou máximo
  sugerido" = `0`, "Lista Negativa valor" = `1`, "Lista Positiva valor" = `2`, "Lista Neutra valor" = `3`, "Pauta
  valor" = `5`, "Valor da Operação" = `6`. Também sem opção vazia. *(card 2955 r1, 2026-12-22)*
- **Regra de exibição da aba ICMS:** "Modalidade ICMS", "Base Cálculo" e as alíquotas só aparecem com o **CFOP
  preenchido** e o CST ICMS em `[0, 10, 20, 30, 51, 70, 90]`, ou o CSOSN em `[900, 201, 202, 203]`. A "Modalidade
  ICMS-ST" só com CST `10`, `30` ou `70` (ou aqueles CSOSN). "Gera ICMS" e "Gera ICMS-ST" só com CSOSN `900`.
  *(card 2955 r1, 2026-12-22)*
- **A Modalidade ICMS-ST só é enviada** quando o CSOSN é 201/202/203 ou o CST ICMS é 10/30/70; fora disso vai `null`.
  Trocar o CST de `10` para `0` numa edição esconde o campo. *(card 2955 r1, 2026-12-22)*
- **A grid do "RESULTADO DA BUSCA" tem linha de detalhe** com "ICMS / IPI / PIS / COFINS" — a coluna ICMS mostra o
  CSOSN quando há CSOSN, e o CST quando há CST. Serve para ler o CST de todas as configurações **sem abrir uma a
  uma**. *(card 2955 r1, 2026-12-22, Matheus Nascimento)*
- **"Fechar" com alteração pendente** pergunta "As informações serão perdidas, deseja continuar?" (SIM/NÃO) e, com
  "Sim", não grava nada. **"Excluir"** pergunta "Deseja realmente excluir esta Configuração de Imposto?".
  *(card 2955 r1, 2026-12-22)*
- **Mesmo CFOP repetido na mesma unidade é permitido** — há várias configurações com CFOP 5102 na mesma unidade.
  *(card 2955 r1, 2026-12-22)*
- **Validação do Enquadramento pelo CST IPI** (`validaEnquadramento`, lida no código, **não testada**): IPI 2 ou 52
  exige 301–399; IPI 5 ou 55, 101–199; IPI 4 ou 54, 001–099. *(card 2955 r1, 2026-12-22 — a confirmar)*

## Parâmetros que mudam o comportamento

- **"Nova Reforma Tributária"** (caixa na aba "INFORMAÇÕES GERAIS", desmarcada por padrão): marcada, abre a aba
  "IBS / CBS / IS", que exige "CST" (ex.: `000 - Tributação integral`) e "Classificação Tributária" (ex.:
  `000001 - Situações tributadas integralmente pelo IBS e CBS.`). Com ela marcada, dá para gravar com CST ICMS,
  CSOSN, "Base Cálculo" e "Modalidade ICMS-ST" vazios — mas **os quatro campos de IPI/PIS/COFINS continuam
  obrigatórios**. *(card 2955 r1, 2026-12-22, Matheus Nascimento)*
- A caixa é um **iCheck**: o `<input>` fica com `opacity: 0` e quem recebe o clique é o `<ins class="iCheck-helper">`
  irmão. Clicar no input direto não marca. *(card 2955 r1, 2026-12-22)*

## Decisões do testador

- **Card de correção na própria legado se valida aqui, como NOVA**, com o card como único oráculo, sem padrões de
  tela nova e sem `qa-responsividade`. Exceção sem precedente nos dois repositórios.
  *(Matheus Nascimento, 2026-12-22, card 2955 r1)*
- **Três pontos descartados**, sem virar FAL nem CONF: o critério 6 falar em "nos quatro campos" quando dois não
  ficam em branco pela tela; o CT-06 pedir que a Reforma Tributária salve sem os impostos antigos quando a tela
  exige os quatro de IPI/PIS/COFINS; e o campo exibir `0` onde o critério 1 diz "00".
  *(Matheus Nascimento, 2026-12-22, card 2955 r1)*
- **Task aprovada com o CT-08 em aberto.** O comentário publicado no card diz APROVADO; o relatório da rodada fica
  INCONCLUSIVO, que é o que a régua do `conferir_relatorio.py` produz com um cenário não verificado.
  *(Matheus Nascimento, 2026-12-22, card 2955 r1)*

## Massa útil

- **Nenhuma configuração da homolog tem CST ICMS preenchido.** As 29 da METALVALE/L A MASO e as 16 da FERNANDA AOUDE
  usam **CSOSN** (400, 101, 102, 103, 900) — é o retrato do que o card 2954 descreve: a base é de Simples Nacional, e
  por isso o defeito passou um ano sem aparecer. Quem for testar CST ICMS **precisa criar a configuração**.
  *(card 2955 r1, 2026-12-22, Matheus Nascimento)*
- **Não há unidade em Regime Normal (CRT 3) identificada** na homolog — o card pede uma para o CT-08.
  *(card 2955 r1, 2026-12-22)*
- **CFOP 5401** existe e é válido: "Venda de produção do estabelecimento quando o produto esteja sujeito ao regime de
  substituição tributária". Serve de CFOP de teste. *(card 2955 r1, 2026-12-22)*
- Combinação que grava sem reclamação, para montar massa rápido: CFOP `5401`, natureza qualquer, CST ICMS `0`,
  Modalidade "Valor da operação", Base Cálculo `100,00`, Alíquota Estado `20,00`, e na aba IPI/PIS/COFINS
  `53` / `999` / `07` / `07`. *(card 2955 r1, 2026-12-22)*
- Os quatro registros `QA 2955` criados na rodada foram **excluídos no encerramento**: a base ficou como estava.
  *(card 2955 r1, 2026-12-22)*

## Ainda não visto

- **A emissão da nota com a configuração corrigida (CT-08 do card):** se o item sai com base de cálculo, alíquota e
  valor de ICMS calculados, e se o XML transmitido traz o grupo de ICMS — e com que código, `00` ou `0`.
  *(fez falta: card 2955 r1 — deixado de fora por decisão do testador; transmite à SEFAZ e não se desfaz)*
- **A existência da linha de código `0` nas quatro tabelas de domínio, no banco** (DV-01 do card). Pela tela, o `0` é
  reconhecido no CST ICMS e no CST IPI, e as duas modalidades têm a opção na lista — falta a consulta ao banco, que
  só o testador roda. *(fez falta: card 2955 r1)*
- **A configuração de Reforma Tributária gravada sem os campos de IPI/PIS/COFINS**, se existir, não é reeditável pela
  tela legada sem preenchê-los — espelho do R-07 do card 2954, que diz o mesmo da tela do sistema novo. Não testado.
  *(fez falta: card 2955 r1)*
- **A validação do Enquadramento pelo CST IPI** (lida no código, não exercitada). *(fez falta: card 2955 r1)*
