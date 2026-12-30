@Leonardo Donato Favor ajustar

**O que foi corrigido (checklist de 23/12, 11 pontos)**

- ☑ Trocar o `select` `#cstIS` pelo campo com lupa, igual ao "CST" do IBS/CBS, abrindo o modal "Resultado da Pesquisa" — feito nas duas telas: o "CST do IS" tem lupa e abre o modal com os 5 CSTs oficiais
- ☑ Com a tabela Administracao_CST_IS ainda vazia, a lupa deve abrir e dizer que não há registro, sem erro de JS — a tabela foi carregada em 24/12, e a lupa abre sem erro
- ☑ Trocar o input de texto por `select` fechado com UN, KG, L, M³ e MWh nos três campos — feito no "Unidade tributável IS"; as unidades de IBS e CBS continuam texto livre, o que foi aceito para este card
- ☑ Conferir que o valor gravado continua cabendo no varchar(6) das três colunas — as opções da lista têm até 3 caracteres, e "KG" gravou e voltou na reabertura
- ☑ Marcar "Tributa Imposto Seletivo (IS)" e salvar: o registro tem de gravar — grava nas duas telas, com a mensagem de sucesso
- ☑ Se a escolha for bloquear o checkbox, a tela precisa dizer o motivo — não se aplica: a escolha foi gravar
- ☑ Com o checkbox marcado, alterar um campo de outra aba e salvar: a alteração não pode ser perdida — com o IS marcado, o registro de teste gravou e voltou campo a campo em todas as edições da rodada
- ☑ Refazer o CEN-41 e o CEN-48 — os dois medidos: o bloco de IS grava e volta inteiro; desmarcar o IS mantém os campos no banco, o que foi aceito como comportamento desejado
- ☑ Porte da aba para a tela .NET Core — feito: a aba "IBS / CBS / IS" está na .NET Core com o mesmo comportamento da legada
- ☑ Já nascer com as três falhas da r1 corrigidas — a .NET Core nasceu com a lupa e com o salvamento do IS funcionando
- ☑ Padronizar o valor inicial dos sete campos de ad rem em "0,0000" — os sete nascem "0,0000"

Os 11 pontos estão resolvidos. A entrega de 29/12 também foi conferida na nota: com o CFOP marcado, o XML, o DANFE e o contas a receber batem no total com IBS/CBS (R$ 101,00 num produto de R$ 100,00); com o CFOP desmarcado, a nota sai sem IBS/CBS. A trava dos CSTs 515, 620, 800, 810 e 811 funciona nas duas telas e foi aceita, mas o texto do card (RF-10, RF-13, CA-06, CT-04, CA-16 e CT-12) ainda manda cadastrar esses CSTs e precisa ser atualizado.

**O que precisa ser ajustado (3 pontos: 2 falhas e 1 de responsividade, mais 3 observações)**

**Falhas**

**Falha 01: marcar a reforma troca o detalhe da linha do grid: ICMS, IPI, PIS e COFINS somem da linha, embora sigam cadastrados**

**Onde:** as duas telas → "Configurações de Impostos" → "Buscar" → expandir a linha de uma configuração com "Nova Reforma Tributária" marcada

**Como reproduzir:** Configurações de Impostos → "Buscar" → clicar no expansor (o "+" da primeira coluna, na legada; o "v" na .NET Core) de uma configuração com "Nova Reforma Tributária" marcada (usei a 797, CFOP 5401, natureza "QA 2674 R2") → olhar o cabeçalho do detalhe → expandir também uma configuração sem reforma (a 140, CFOP 1102) e comparar

**Fonte do esperado:** Testador (Matheus Nascimento, 2026-12-28): "quando configura o IBS e CBS está tirando os dados anteriores" — até a vigência plena da reforma as duas tributações convivem na mesma configuração, e o detalhe da linha tem de mostrar **as duas tabelas juntas**. O card não fecha a questão: o RF-16 e o CA-09 dizem apenas "exibir **Código Situação Tributária** e **Classificação Tributária** quando a configuração for de reforma", sem dizer se é no lugar dos antigos ou além deles — a substituição foi escolha da entrega.

**Esperado:** na linha de uma configuração com reforma, o detalhe mostra as duas tabelas juntas — "ICMS", "IPI", "PIS" e "COFINS", como sempre mostrou, **e** "Código Situação Tributária" e "Classificação Tributária".

**Homolog (observado):** o detalhe passa a mostrar **só** "Código Situação Tributária" e "Classificação Tributária" (no 797, "200 / 200001"); ICMS, IPI, PIS e COFINS somem da linha. Nas configurações sem reforma o detalhe segue com "ICMS / IPI / PIS / COFINS" (na 140, "400 / 99 / 98 / 98"). É troca, não soma.

Tela homologação — a linha de reforma expandida só com "Código Situação Tributária" e "Classificação Tributária":

![01-falha-01-homolog-netcore-grid-expandida.png](anexos-dev/01-falha-01-homolog-netcore-grid-expandida.png)

Tela homologação — "VENDA DE PRODUÇÃO" expande só com "Código Situação Tributária / Classificação Tributária"; "VENDA DE PRODUÇÃO P/ NÃO CONTRIBUINTE" expande com "ICMS / IPI / PIS / COFINS":

![02-falha-01-homolog-legado-franplus-5101-com-e-sem-reforma.png](anexos-dev/02-falha-01-homolog-legado-franplus-5101-com-e-sem-reforma.png)

**Falha 02: apagar o "CST" do IBS/CBS não apaga o valor: a tela grava o CST antigo e confirma o sucesso**

**Onde:** tela legada → "Configurações de Impostos" → "Editar" numa configuração com reforma → aba "IBS / CBS / IS" → campo "CST" do bloco IBS/CBS

**Como reproduzir:** Configurações de Impostos → "Buscar" → "Editar" numa configuração com "Nova Reforma Tributária" marcada e CST preenchido (usei a 797, CFOP 5401, natureza "QA 2674 R2") → aba "IBS / CBS / IS" → clicar no campo "CST" → Ctrl+A, Delete → Tab → "Salvar" → reabrir o mesmo registro e olhar o CST

**Fonte do esperado:** Modelo (cadastro: a tela não pode gravar valor diferente do que mostra, nem confirmar sucesso de uma alteração que não fez). O critério de correção está dentro da própria entrega: o campo gêmeo "CST do IS", na mesma aba, e o "CST IBS/CBS" da tela .NET Core já se comportam assim.

**Esperado:** campo vazio ao salvar → ou a tela barra, com o aviso que ela já sabe dar ("Informe o CST do IBS/CBS."), ou grava vazio. Nunca gravar silenciosamente o valor anterior confirmando "sucesso".

**Homolog (observado):** o texto some da tela, mas o valor continua guardado no atributo `data-cst` do campo (`data-cst="200"`), e a "Classificação Tributária" segue em "200001". "Salvar" responde **"Configuração de Imposto editada com sucesso!"**, sem nenhum aviso de obrigatório; reaberto o registro, o CST volta a exibir "200 - Alíquota reduzida". Reproduzido duas vezes, em sessões separadas da tela.

Tela homologação:

![03-falha-02-homolog-legado-cst-ibs-apagado.png](anexos-dev/03-falha-02-homolog-legado-cst-ibs-apagado.png)

**Observações**

**Observação 03: o CFOP do cabeçalho da aba "IBS / CBS / IS" é cortado em qualquer tamanho de tela**

**Onde:** tela .NET Core → "Configurações de Impostos" → "Visualizar" ou "Editar" → aba "IBS / CBS / IS" → campo "CFOP" do cabeçalho, ao lado de "Natureza da Operação" e "Unidade de Negócio"

**Como reproduzir:** Configurações de Impostos → "Buscar" → "Visualizar" numa configuração com reforma e CFOP de descrição longa (usei a 797, CFOP 5401, natureza "QA 2674 R2") → aba "IBS / CBS / IS" → ler o campo "CFOP"

**Observado:** o valor gravado é "5401 - Venda de produção do estabelecimento quando o produto esteja sujeito ao regime de substituição tributária" — 716 px de texto num campo de **377 px em 1920×1080**. Aparece "5401 - Venda de produção do estabelecimento quando o" e o resto some, sem reticências e sem tooltip. Em 768×1024 o campo cai para 208 px. Não é item da responsividade porque corta já na tela cheia.

**Atenção:** o campo é `readonly`, não `disabled` — dá para clicar nele e andar com as setas para ler o texto inteiro. Por isso é observação, e não falha: nada se perde e há como chegar à informação.

**Sugestão ao dev:** dar ao campo a largura das três colunas, ou pôr a descrição do CFOP abaixo do código, como o próprio "CST IBS/CBS" faz com "Alíquota reduzida".

Tela homologação:

![04-observacao-03-homolog-netcore-cfop-cortado-1920.png](anexos-dev/04-observacao-03-homolog-netcore-cfop-cortado-1920.png)

**Observação 04: a trava "nota com contas a receber não transmite" não tem como ser alcançada pela tela**

**Onde:** Faturamento → NF-e → "Transmitir", com o CFOP da nota marcado com "Nova Reforma Tributária"

**Como reproduzir:** emitir uma NF-e com CFOP marcado e tentar ter o contas a receber gerado **antes** de clicar em "Transmitir"

**Observado:** não há como. Pelo testador, o contas a receber da nota é gerado **depois** da transmissão; antes dela a nota não tem título. A entrega de 29/12 diz "Se a nota já tiver contas a receber e o CFOP estiver marcado, a transmissão é bloqueada com aviso", mas a rodada não achou caminho que chegue a esse estado, e o aviso não foi visto.

**Atenção:** não é falha — nada foi medido errado. O cenário ficou NÃO VERIFICADO.

**Sugestão ao dev:** dizer em que fluxo a nota chega ao "Transmitir" já com contas a receber (retransmissão depois de rejeição? nota gerada de pedido que já tem financeiro? importação?), para o QA reproduzir o aviso. Se não houver nenhum, a trava é só defensiva e o texto da entrega pode dizer isso.

**Observação 05: o DANFE deixa em branco o "Tipo de regime de apuração do IBS e da CBS"**

**Onde:** DANFE da NF-e, quadro do emitente → campo "TIPO DE REGIME DE APURAÇÃO DO IBS E DA CBS", ao lado de "CÓDIGO DO REGIME TRIBUTÁRIO"

**Como reproduzir:** Faturamento → NF-e → emitir e transmitir uma nota da FRAN PLUS com o CFOP 5101 da configuração 309 (com ou sem "Nova Reforma Tributária" marcada) → abrir o DANFE → ler o campo ao lado de "CÓDIGO DO REGIME TRIBUTÁRIO"

**Observado:** o campo sai vazio nas duas notas da rodada — a NF-e 22.175, com IBS/CBS no XML, e a 22.176, sem. O XML de envio também não traz informação de regime de apuração do IBS/CBS: o DANFE não tem de onde preencher. "CÓDIGO DO REGIME TRIBUTÁRIO" sai preenchido ("1 - SIMPLES NACIONAL").

**Atenção:** o card não pede esse campo, por isso é observação e não falha. O testador decidiu (2026-12-30) levá-lo ao dev como observação.

**Sugestão ao dev:** dizer se o campo deve vir preenchido já nesta fase (e de qual cadastro ele sai) ou se fica em branco até a etapa da reforma que o gera; se for o segundo caso, nada a fazer neste card.

Tela homologação:

![05-observacao-05-homolog-danfe-nf22176-regime-apuracao-em-branco.png](anexos-dev/05-observacao-05-homolog-danfe-nf22176-regime-apuracao-em-branco.png)

**Responsividade (janela menor, tablet e celular)**

**Responsividade 06: a "Classificação Tributária" escolhida fica cortada no tablet e no celular, e no "Visualizar" não há como lê-la**

**Tamanho:** tablet 768×1024 e celular 390×844 — modo dispositivo do navegador (F12 → Ctrl+Shift+M). Em 1366×768 e em 1920×1080 o texto cabe.

**Onde:** "Visualizar" ou "Editar" de uma configuração com reforma → aba "IBS / CBS / IS" → campo "Classificação Tributária (cClassTrib)", no bloco "ENQUADRAMENTO IBS / CBS"; e "Classificação Tributária do IS", no bloco "IMPOSTO SELETIVO (IS)"

**Como reproduzir:** Configurações de Impostos → pôr a janela em 768×1024 → "Buscar" → "Visualizar" numa configuração com "Nova Reforma Tributária" marcada (usei a 797, CFOP 5401, natureza "QA 2674 R2") → aba "IBS / CBS / IS" → ler o campo "Classificação Tributária (cClassTrib)"

**Observado:** o texto da classificação escolhida mede 570 px. O campo tem 616 px em 1366×768, mas cai para **404 px em 768×1024** e **265 px em 390×844**. Em 768 lê-se "200001 - Serviços de transporte de bens até as zonas de proce" e o resto é cortado no meio da palavra, sem reticências e sem tooltip. Medindo a lista inteira: em 768, **46 das 57** classificações do IBS/CBS não cabem no campo; em 390, **54 das 57**, e **6 das 8** do IS. No modo "Visualizar" o campo está dentro de um `fieldset disabled`: não dá para abrir a lista nem andar com as setas, então não há outro jeito de ler a classificação que está valendo.

**Esperado:** em 768×1024 e em 390×844, a classificação escolhida aparece inteira no campo — ou há como lê-la sem sair da tela (quebra de linha, tooltip com o texto completo, ou o texto abaixo do campo, como o CST IBS/CBS já faz com "Alíquota reduzida") — inclusive no modo "Visualizar", onde o campo está bloqueado.

Tela homologação — tablet 768, a classificação cortada no "Visualizar", contornada:

![06-responsividade-06-homolog-classtrib-cortada-768.png](anexos-dev/06-responsividade-06-homolog-classtrib-cortada-768.png)

Tela homologação — celular 390, a mesma classificação cortada ainda mais cedo:

![07-responsividade-06-homolog-visualizar-aliquotas-390.png](anexos-dev/07-responsividade-06-homolog-visualizar-aliquotas-390.png)
