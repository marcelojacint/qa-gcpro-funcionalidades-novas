**QA — card 2674 · aba IBS CBS IS na Configuracao de Impostos · rodada r1: REPROVADO**

@Leonardo Donato Favor ajustar

**Falhas**

**Falha 01: "CST do IS" é um select, e não o campo com lupa que o card pede**

**Onde:** tela legada → "Configurações de Impostos" → "NOVO" → aba "IBS / CBS / IS" → bloco "IMPOSTO SELETIVO (IS)" → campo "CST do IS"

**Como reproduzir:** Configuração de Impostos → "NOVO" → marcar "Nova Reforma Tributária" → aba "IBS / CBS / IS" → marcar "Tributa Imposto Seletivo (IS)" → olhar o campo "CST do IS"

**Fonte do esperado:** Card (RF-21: "**CST do IS** — campo com lupa, obrigatório quando o bloco está ativo")

**Esperado:** campo de texto com o botão de lupa ao lado, que abre o modal "Resultado da Pesquisa" — o mesmo componente do "CST" do IBS/CBS e do crédito presumido, que estão na mesma aba

**Homolog (observado):** é um `<select>` comum (`#cstIS`), sem lupa e sem modal, com uma única opção: "Nenhum CST do IS cadastrado (tabela oficial ainda não publicada)".

Tela homologação:

_(print 01-falha-01-homolog-legado-bloco-imposto-seletivo.png — no PDF anexo card-2674-20261223-R1.pdf)_

**Falha 02: "Unidade tributável IS" é texto livre, e não a lista fechada de unidades**

**Onde:** tela legada → aba "IBS / CBS / IS" → bloco "IMPOSTO SELETIVO (IS)" → campo "Unidade tributável IS"

**Como reproduzir:** Configuração de Impostos → "NOVO" → marcar "Nova Reforma Tributária" → aba "IBS / CBS / IS" → marcar "Tributa Imposto Seletivo (IS)" → clicar no campo "Unidade tributável IS"

**Fonte do esperado:** Card (RF-22: "**Unidade tributável** — select com `UN`, `KG`, `L`, `M³` e `MWh`")

**Esperado:** um `<select>` fechado com as cinco unidades do card — `UN`, `KG`, `L`, `M³` e `MWh`

**Homolog (observado):** é `<input type="text" maxlength="6">` com o placeholder "Ex.: LT, KG" — aceita qualquer coisa que caiba em 6 caracteres. Digitei "KG" e o campo guardou; nada impede "XX" ou "quilo".

Tela homologação:

_(print 01-falha-01-homolog-legado-bloco-imposto-seletivo.png — no PDF anexo card-2674-20261223-R1.pdf)_

**Falha 03: marcar "Tributa Imposto Seletivo (IS)" trava a configuração: não dá mais para salvar**

**Onde:** tela legada → "Configurações de Impostos" → "Editar" → aba "IBS / CBS / IS" → bloco "IMPOSTO SELETIVO (IS)"

**Como reproduzir:** Configuração de Impostos → "BUSCAR" → "Editar" numa configuração com "Nova Reforma Tributária" marcada → aba "IBS / CBS / IS" → marcar "Tributa Imposto Seletivo (IS)" → "Salvar"

**Fonte do esperado:** Card (RF-20, que permite marcar o checkbox a qualquer momento, e RF-21, que torna o "CST do IS" obrigatório quando o bloco está ativo) + Modelo (cadastro: a tela não pode deixar o usuário num estado de que ele não consegue sair salvando)

**Esperado:** ou o salvamento passa (o CST do IS fica pendente até a SEFAZ publicar a tabela), ou o checkbox não pode ser marcado enquanto não houver CST do IS para escolher. O que não pode é a tela exigir um campo que ela mesma não deixa preencher.

**Homolog (observado):** ao marcar o checkbox, o "CST do IS" ganha o asterisco de obrigatório, mas continua `disabled` e com a única opção "Nenhum CST do IS cadastrado (tabela oficial ainda não publicada)". O "Salvar" então responde com o toastr vermelho **"O preenchimento do campo "CST do IS" é obrigatório."** e **nada é gravado** — nem as alterações das outras abas. Repeti o salvamento três vezes, com o mesmo resultado.

Tela homologação:

_(print 02-falha-03-homolog-legado-is-cst-obrigatorio-mas-desabilitado.png — no PDF anexo card-2674-20261223-R1.pdf)_

**Observações**

**Observação 04: a entrega está na tela legada; a tela .NET Core segue sem a aba (porte combinado para depois)**

**Onde:** homolog do sistema novo (`https://homolog.gcpro.com.br/Faturamento/ConfiguracaoImposto`) → "+ NOVO" → modal "NOVA CONFIGURAÇÃO DE IMPOSTO"

**Como reproduzir:** "Configuração de Impostos" → "+ NOVO" → olhar as abas do modal e a linha de checkboxes da aba "INFORMAÇÕES GERAIS"

**Observado:** o modal abre com **três** abas — "INFORMAÇÕES GERAIS", "ICMS" e "IPI / PIS / COFINS" — e só os checkboxes "Ativo" e "Gerar Financeiro". A palavra "Reforma" **não aparece nenhuma vez** no HTML (0 ocorrências), e não há aba oculta. É o estado que o próprio card descreve como anterior à entrega: "Tela .NET Core (a que está em produção) — ❌ **A aba não existe** — 3 abas, e o service grava `ReformaTributaria = false` fixo".

**Sugestão ao dev:** ao portar, reaproveitar as SPs e a carga já feitas e trazer só a camada de tela (`_Form.cshtml`, `_Grid.cshtml` e `configuracaoImposto.ts` do `GCPro.Web.Mvc/Areas/Faturamento`), além de tirar o `ReformaTributaria = false` fixo da linha 102 do `ConfiguracaoImpostoService` — e já nascer com as três falhas desta rodada corrigidas.

Tela homologação:

_(print 03-observacao-04-homolog-netcore-3-abas-sem-reforma.png — no PDF anexo card-2674-20261223-R1.pdf)_

**Observação 05: os campos de ad rem nascem com casas decimais diferentes entre si**

**Onde:** tela legada → aba "IBS / CBS / IS" → blocos monofásicos do IBS e do CBS

**Como reproduzir:** abrir uma configuração com reforma → aba "IBS / CBS / IS" → CST 620 → "Tipo de operação monofásica" = "Monofásico padrão" → olhar o valor inicial dos campos "Ad rem" do IBS e do CBS

**Observado:** todos os campos de ad rem usam a mesma classe (`rt-adrem`) e o mesmo `maxlength` (16), mas o valor inicial difere: `adRemPadraoIBS`, `adRemIBSReten` e `adRemIBSRest` nascem **"0,00"** (duas casas), enquanto `adRemPadraoCBS`, `adRemCBSReten`, `adRemCBSRest` e `adRemIS` nascem **"0,0000"** (quatro). Ao digitar, todos passam a mostrar quatro casas e aceitam valor acima de 100 — não há perda de precisão, é só o valor de partida que está desalinhado.

**Sugestão ao dev:** padronizar o valor inicial dos sete campos em "0,0000", para a coluna não ficar com dois formatos na mesma tela e para não dar a impressão de que o ad rem do IBS guarda só duas casas.
