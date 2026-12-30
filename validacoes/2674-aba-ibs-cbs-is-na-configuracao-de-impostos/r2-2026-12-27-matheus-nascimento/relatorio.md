# Funcionalidade nova — card 2674 · aba IBS CBS IS na Configuracao de Impostos

| Campo | Valor |
|---|---|
| Card | 2674 |
| Funcionalidade | aba IBS CBS IS na Configuracao de Impostos |
| Tela | Faturamento > Parâmetros > "Configurações de Impostos" |
| Correlação com a legado | NOVA |
| Testador | Matheus Nascimento |
| Data | 2026-12-27 |
| Rodada | r2 (anterior: `validacoes/2674-aba-ibs-cbs-is-na-configuracao-de-impostos/r1-2026-12-23-matheus-nascimento`) |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | NÃO CONFORME |

## Resumo

**Resultado:** NÃO CONFORME — as três falhas da r1 foram resolvidas (duas corrigidas, uma aceita), a aba
"IBS / CBS / IS" chegou à tela .NET Core com o mesmo comportamento da legada, e a nota da entrega de 29/12 faz o que o
dev prometeu: com o CFOP marcado, o XML, o DANFE e o contas a receber batem no total com IBS/CBS; desmarcado, a nota
sai sem IBS/CBS. Mas marcar a reforma tira ICMS, IPI, PIS e COFINS do detalhe da linha do grid, nas duas telas, e na
legada apagar o CST do IBS/CBS grava o CST antigo com mensagem de sucesso.

**Contagem:** 2 falhas (ALTA: 0 · MÉDIA: 1 · BAIXA: 1) · 0 itens a confirmar pendentes · 111 de 120 cenários verificados

- FAL-05 (MÉDIA) — marcar a reforma troca o detalhe da linha do grid: ICMS, IPI, PIS e COFINS somem da linha,
  embora sigam cadastrados
- FAL-04 (BAIXA) — apagar o "CST" do IBS/CBS não apaga o valor: a tela grava o CST antigo e confirma o sucesso
- Corrigidas da rodada anterior: r1 FAL-01 e r1 FAL-03; a r1 FAL-02 foi aceita como CONF-09
- Aceitos pelo testador, sem virar falha: CONF-01, CONF-02, CONF-03, CONF-05, CONF-06 (da r1), CONF-08 (a lupa do
  CST do IS sem filtro), CONF-09 (unidade de IBS e CBS em texto livre) e CONF-10 (a trava de 29/12 nos CSTs 515,
  620, 800, 810 e 811, contra o texto do card) — todos *(Matheus Nascimento)*
- Observações ao dev: OBS-01 (o CFOP do cabeçalho da aba cortado), OBS-02 (a trava de transmissão com contas a
  receber não tem como ser alcançada pela tela) e OBS-03 (o DANFE deixa em branco o "Tipo de regime de apuração do
  IBS e da CBS")
- Não verificados: CEN-46 (classificação de outro CST forjada na requisição — não se forja POST); CEN-58 e CEN-59
  (anti-IDOR — sem usuário restrito a uma unidade); CEN-63 e CEN-70 (reexecução dos scripts de carga e migração,
  não rodados de novo nesta rodada); CEN-82 (ambiente sem a tabela oficial — não há); CEN-106 (o CST 620 não se
  cadastra desde 29/12); CEN-107 (base de cálculo com frete, seguro, desconto — as notas do M8 não tinham esses
  valores); CEN-119 (o contas a receber só nasce depois de transmitir — OBS-02)
- Fora do card, registrado como achado conhecido: AC-02 (o DANFE corta as informações complementares)
- Responsividade: NÃO CONFORME — 1 problema(s) (ALTA: 0 · MÉDIA: 1 · BAIXA: 0) · 0 ajuste(s) visual(is) · 27 de 27 itens verificados

<!-- No encerramento: o resultado em uma frase (a entrega faz ou não o que o card pediu, no padrão das telas novas),
a linha de contagem exatamente como o conferir_relatorio.py imprime e uma
lista com:
- uma linha por falha, da mais grave para a mais leve: "- FAL-01 (ALTA) — título";
- uma linha por item a confirmar pendente: "- Pendente de decisão: CONF-01 — título";
- os PAD: "- Padrão do card 2078, cobrado neste card: PAD-01 — título";
- o que ficou sem verificar, com o motivo: "- Não verificados: CEN-07, CEN-09 (sem pedido faturado na base)";
- a correlação que ficou em aberto: "- Correlação com a legado não confirmada: <parte> (CEN-NN) — testada só pelo card";
- a correlação que mudou durante a validação: "- Triagem corrigida: <parte>, SEM CORRELAÇÃO → TROCA DE TELA (foi para a
  paridade, no qa-gcpro)";
- no reteste, as corrigidas: "- Corrigidas da rodada anterior: r1 FAL-02, r1 FAL-04";
- por último, a responsividade: "- Responsividade: <RESULTADO> — <contagem do conferir_responsividade.py>". -->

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

### FAL-05 — marcar a reforma troca o detalhe da linha do grid: ICMS, IPI, PIS e COFINS somem da linha, embora sigam cadastrados

- **Severidade:** MÉDIA
- **Cenário:** CEN-50 (tela legada), CEN-98 (tela .NET Core)
- **Fonte do esperado:** Testador (Matheus Nascimento, 2026-12-28): "quando configura o IBS e CBS está tirando os
  dados anteriores" — até a vigência plena da reforma as duas tributações convivem na mesma configuração, e o
  detalhe da linha tem de mostrar **as duas tabelas juntas**. O card não fecha a questão: o RF-16 e o CA-09 dizem
  apenas "exibir **Código Situação Tributária** e **Classificação Tributária** quando a configuração for de
  reforma", sem dizer se é no lugar dos antigos ou além deles — a substituição foi escolha da entrega.
- **Onde:** as duas telas → "Configurações de Impostos" → "Buscar" → expandir a linha de uma configuração com
  "Nova Reforma Tributária" marcada (evidências P10, P27, P36, P44)
- **Como reproduzir:** Faturamento > Parâmetros > Configurações de Impostos → "Buscar" → clicar no expansor (o "+"
  da primeira coluna, na legada; o "v" na .NET Core) de uma configuração com "Nova Reforma Tributária" marcada
  (usei a 797, CFOP 5401, natureza "QA 2674 R2") → olhar o cabeçalho do detalhe → expandir também uma configuração
  sem reforma (a 140, CFOP 1102) e comparar
- **Esperado:** na linha de uma configuração com reforma, o detalhe mostra as duas tabelas juntas — "ICMS", "IPI",
  "PIS" e "COFINS", como sempre mostrou, **e** "Código Situação Tributária" e "Classificação Tributária".
- **Homolog (observado):** o detalhe passa a mostrar **só** "Código Situação Tributária" e "Classificação
  Tributária" (no 797, "200 \| 200001"); ICMS, IPI, PIS e COFINS somem da linha. Nas configurações sem reforma o
  detalhe segue com "ICMS \| IPI \| PIS \| COFINS" (na 140, "400 \| 99 \| 98 \| 98"). É troca, não soma.
- **O dado não é perdido** — medido por dois caminhos, e é o que mantém a severidade em MÉDIA: no próprio 797,
  com a reforma marcada, as abas antigas seguem preenchidas e continuam obrigatórias ao salvar (CST do IPI "99",
  Enquadramento "999", CST do PIS "98", CST do COFINS "98" — P36); e ao desmarcar a reforma nesse mesmo registro
  (CEN-47) a linha volta a exibir "ICMS \| IPI \| PIS \| COFINS" com esses mesmos valores. O que muda é a exibição
  do detalhe, não o cadastro.
- **Outras ocorrências:** a mesma troca nas duas telas. Legada: linha do CFOP 5401 "QA 2674 R2" (P10). .NET Core:
  as duas configurações de reforma da listagem, o 797 ("200 \| 200001") e o 799 ("620 \| 620001") — P27. Varredura
  no detalhe das demais linhas do grid: as sem reforma mantiveram o formato antigo nas duas telas (P10, P34).
- **Para considerar corrigido:** expandir a linha de uma configuração com "Nova Reforma Tributária" marcada, nas
  duas telas, mostra num mesmo detalhe as colunas antigas ("ICMS", "IPI", "PIS", "COFINS") com os valores
  cadastrados **e** as novas ("Código Situação Tributária", "Classificação Tributária"); a linha sem reforma segue
  como está hoje, só com as antigas.
- **Sugestão ao dev:** hoje o detalhe escolhe **um** cabeçalho pela flag de reforma. Manter sempre o bloco antigo e
  acrescentar o da reforma quando a flag estiver ligada resolve, sem mexer no que é gravado.

| Esperado | Homolog |
|---|---|
| Testador: o detalhe da linha com reforma mostra as duas tabelas juntas. A linha sem reforma, à esquerda de P10, é o formato que tem de continuar aparecendo | ![P27 homolog — a linha de reforma expandida só com "Código Situação Tributária" e "Classificação Tributária"](prints/P27-homolog-netcore-grid-expandida.png) |
| Testador: as duas configurações do **mesmo CFOP 5101**, na **mesma unidade** (FRAN PLUS): a de cima tem reforma, a de baixo não | ![P44 homolog — "VENDA DE PRODUÇÃO" expande só com "Código Situação Tributária / Classificação Tributária"; "VENDA DE PRODUÇÃO P/ NÃO CONTRIBUINTE" expande com "ICMS / IPI / PIS / COFINS"](prints/P44-homolog-legado-franplus-5101-com-e-sem-reforma.png) |

### FAL-04 — apagar o "CST" do IBS/CBS não apaga o valor: a tela grava o CST antigo e confirma o sucesso

- **Severidade:** BAIXA
- **Cenário:** CEN-108
- **Fonte do esperado:** Modelo (cadastro: a tela não pode gravar valor diferente do que mostra, nem confirmar
  sucesso de uma alteração que não fez). O critério de correção está dentro da própria entrega: o campo gêmeo
  "CST do IS", na mesma aba, e o "CST IBS/CBS" da tela .NET Core já se comportam assim.
- **Onde:** tela legada → "Configurações de Impostos" → "Editar" numa configuração com reforma → aba
  "IBS / CBS / IS" → campo "CST" do bloco IBS/CBS (evidências P14, P15, P16)
- **Como reproduzir:** Faturamento > Parâmetros > Configurações de Impostos → "Buscar" → "Editar" numa configuração
  com "Nova Reforma Tributária" marcada e CST preenchido (usei a 797, CFOP 5401, natureza "QA 2674 R2") → aba
  "IBS / CBS / IS" → clicar no campo "CST" → Ctrl+A, Delete → Tab → "Salvar" → reabrir o mesmo registro e olhar o CST
- **Esperado:** campo vazio ao salvar → ou a tela barra, com o aviso que ela já sabe dar ("Informe o CST do
  IBS/CBS."), ou grava vazio. Nunca gravar silenciosamente o valor anterior confirmando "sucesso".
- **Homolog (observado):** o texto some da tela, mas o valor continua guardado no atributo `data-cst` do campo
  (`data-cst="200"`), e a "Classificação Tributária" segue em "200001". "Salvar" responde **"Configuração de
  Imposto editada com sucesso!"**, sem nenhum aviso de obrigatório; reaberto o registro, o CST volta a exibir
  "200 - Alíquota reduzida". Reproduzido duas vezes, em sessões separadas da tela.
- **Outras ocorrências:** nenhuma. Varredura nos dois únicos campos da aba que guardam o valor em atributo —
  `#idCstIBS` e `#cstIS`: no "CST do IS" o mesmo gesto limpa o valor, zera a classificação do IS e o "Salvar" barra
  com "O preenchimento do campo “CST do IS” é obrigatório." (P16). Na tela .NET Core, o "CST IBS/CBS" não usa
  atributo nenhum: limpa de verdade e o "SALVAR" barra (P29, CEN-97). Os demais campos da aba são `select` ou texto
  comum, que não têm como divergir.
- **Para considerar corrigido:** na tela legada, apagar o texto do campo "CST" do IBS/CBS e sair do campo deve
  limpar também o valor guardado e a "Classificação Tributária"; e "Salvar" nesse estado deve responder "Informe o
  CST do IBS/CBS." sem gravar — o mesmo que o campo "CST do IS" já faz hoje.
- **Sugestão ao dev:** o `onblur` do campo do IS limpa o `data-cst` quando o texto fica vazio; o do IBS/CBS
  (`buscarCstIbsCbs`, na legada) só o reescreve quando acha um CST. Tratar o caso do texto vazio deve bastar.

| Esperado | Homolog |
|---|---|
| Modelo: a tela não grava valor diferente do que mostra. O campo gêmeo "CST do IS", na mesma aba, limpa o valor e barra o "Salvar" | ![P14 homolog — o campo "CST" do IBS/CBS com o texto apagado, antes de salvar](prints/P14-homolog-legado-cst-ibs-apagado.png) |

## A confirmar

<!-- O que o card não diz e pode ter mais de um jeito certo, o que pode ser intencional (a entrega faz algo que o card
não pediu) e a dúvida que a correlação registrada na triagem levanta ("a legado fazia de outro jeito; o card não diz").
Quem decide é o testador (que pode perguntar ao dev ou ao gestor). Modelo:

### CONF-NN — <a questão>

- **Cenário:** CEN-NN
- **Onde:** <tela → área → elemento> (evidência P05)
- **Esperado:** <o que se esperava e de onde — ou "o card não diz">
- **Homolog:** <o que a homolog faz>
- **Por que pode ser intencional:** <opcional>
- **Pergunta:** <pergunta objetiva: "o card pede X ou Y?", "isso foi pedido?">
- **Aguardando:** <opcional: de quem depende a resposta>
- **Melhoria:** <só se o testador disse que é melhoria: sim — quem decidiu, data>
- **Decisão:** PENDENTE | ACEITO — só este card | ACEITO — todas as funcionalidades | VIROU FAL-NN
-->

<!-- Apague a frase abaixo ao registrar o primeiro item a confirmar. -->
### CONF-10 — a trava de 29/12 impede gravar o que o card manda cadastrar no CST 620 e no 515

- **Cenário:** CEN-116 (com CEN-109 a CEN-112)
- **Onde:** nas **duas** telas → Configurações de Impostos → aba "IBS / CBS / IS" → "CST" 620 e 515 → "Salvar"
  (evidências P46, P49; imagem `comparacoes/achado-07-cst620-bloqueado-x-card.png`)
- **Esperado:** o card manda cadastrar a **monofasia** no CST 620 (RF-13, CA-06, CT-04) e os **ad rem de IBS e
  CBS** acima de R$ 100,00 (CA-16, CT-12), que só existem com o 620; e manda o 515 abrir **redução e diferimento**
  (RF-10). O comentário do dev de 29/12 diz o contrário: "CSTs 515, 620, 800, 810 e 811: a tela avisa e não deixa
  salvar, porque a NF-e ainda não é gerada com eles".
- **Homolog:** o "Salvar" barra os cinco CSTs com "O CST NNN ainda não pode ser usado: o sistema não gera a nota
  fiscal com ele. Escolha outro CST.", sem enviar nada ao servidor. Mas escolher o 620 continua aceito ("CST 620
  encontrado!") e abre os campos de monofasia — na .NET Core, o bloco inteiro "TRIBUTAÇÃO MONOFÁSICA (CST 620)" —,
  que o usuário preenche e não consegue gravar.
- **Por que pode ser intencional:** é: o dev escreveu o motivo. Gravar uma configuração que a NF-e não sabe emitir
  levaria o erro para a hora da nota.
- **Pergunta:** a monofasia, os ad rem de IBS/CBS e o 515 saem do escopo deste card até a NF-e gerá-los?
- **Quem decidiu:** Matheus Nascimento, 2026-12-29
- **Decisão:** ACEITO — só este card
- **Sugestão ao dev:** atualizar o texto do card (RF-10 no 515; RF-13, CA-06 e CT-04; CA-16 e CT-12 para IBS e CBS)
  para não reabrir a questão no próximo reteste. E, já que o 620 não salva, avisar **na escolha** do CST, e não só no
  "Salvar": hoje o usuário preenche o bloco monofásico inteiro e só descobre no fim que não vai gravar.

### CONF-09 — "Unidade Tributável" de IBS e CBS é texto livre, e só a do IS virou lista fechada

- **Cenário:** CEN-81
- **Onde:** nas **duas** telas, na aba "IBS / CBS / IS" → painéis de IBS e de CBS → campo "Unidade Tributável
  (uTrib)" (evidências P06, P22)
- **Esperado:** o RF-22 do card escreve o select — "`UN`, `KG`, `L`, `M³` e `MWh`" — dentro do **bloco de Imposto
  Seletivo**, e esse foi entregue. Quem pediu os três campos foi o `checklist-dev.json` que o QA montou na r1
  (item **c02a**), a partir da r1 FAL-02. O card não pede lista fechada para IBS nem para CBS.
- **Homolog:** quatro ocorrências, duas por tela. Na legada, `#unidadeTributavelIBS` e `#unidadeTributavelCBS` são
  `<input type="text" maxlength="6">` com placeholder "Ex.: LT, KG"; na .NET Core, `#ci-rt-utrib-ibs` e
  `#ci-rt-utrib-cbs`, idênticos. Digitei "XXZZ" e o campo aceitou e guardou. A "Unidade Tributável IS", nas duas
  telas, é `<select>` com "Selecione...", UN, KG, L, M³ e MWh.
- **Por que pode ser intencional:** o dev entregou exatamente o que o card descreve; a unidade tributável de
  IBS/CBS só é exigida na monofasia, e a lista oficial dessas unidades ainda não foi publicada com a mesma
  estabilidade da do IS.
- **Pergunta:** a lista fechada deve valer também para IBS e CBS, ou fica só no Imposto Seletivo, como o card escreve?
- **Recomendação:** aceitar nesta rodada e levar ao dev como sugestão. Sem fonte no card, cobrar aqui seria cobrar
  o gosto do QA; se o time quiser os três campos padronizados, isso é card próprio.
- **Quem decidiu:** Matheus Nascimento, 2026-12-28
- **Decisão:** ACEITO — só este card
- **Sugestão ao dev:** o `uTrib` vai para o XML da NF-e em campo de domínio fechado; com texto livre, um "XXZZ"
  digitado hoje só aparece como rejeição na SEFAZ. Vale alinhar com o fiscal antes de 2027.

### CONF-08 — a lupa do "CST do IS" não tem filtro nem rodapé de contagem

- **Cenário:** CEN-75
- **Onde:** tela legada → "Configurações de Impostos" → "Editar" → aba "IBS / CBS / IS" → bloco "IMPOSTO SELETIVO
  (IS)" → lupa do campo "CST do IS" (evidência P02)
- **Esperado:** o RF-21 pede só "campo com lupa", e ele foi entregue. O RF-04, que pede "modal de pesquisa com
  Código, Descrição e filtro de texto", está escrito para o CST do **IBS/CBS**. O critério de correção da r1 FAL-01
  dizia "como o 'CST' do IBS/CBS", e esse tem filtro e paginação.
- **Homolog:** o modal do IS abre com o mesmo título "Resultado da Pesquisa" e as mesmas colunas "CST", "Descrição"
  e "Selecionar", mas **sem campo de filtro** e **sem o rodapé "Mostrando…"**: os 5 CSTs aparecem de uma vez. O
  modal do CST do IBS/CBS, na mesma aba, traz o filtro e "Mostrando 1 a 5 de 18 linhas", em 4 páginas.
- **Por que pode ser intencional:** com 5 códigos numa tela só, filtro e paginação não acrescentam nada — e a lista
  de IS só cresce quando a SEFAZ publicar mais códigos.
- **Pergunta:** os dois modais devem ser o mesmo componente, ou a lupa do IS pode ficar sem filtro enquanto a lista
  couber numa tela?
- **Recomendação:** aceitar como está. O filtro existe para lista longa; cobrar aqui seria gosto, não defeito.
- **Quem decidiu:** Matheus Nascimento, 2026-12-28
- **Decisão:** ACEITO — só este card

### CONF-01 — a fórmula da alíquota efetiva: o card subtrai o diferimento, a entrega multiplica

- **Cenário:** CEN-17
- **Onde:** tela legada → aba "IBS / CBS / IS" → campo "Alíquota efetiva" de cada linha (IBS Estadual, IBS
  Municipal, CBS)
- **Esperado:** o RF-08, lido ao pé da letra, diz `alíquota efetiva = alíquota × (1 − %redução) − %diferimento`
- **Homolog:** com o CST 515, alíquota "10,00", redução "0,00" e diferimento "50,00", a tela exibe **"5,0000%"**.
  Isso é `10 × (1 − 0,50) = 5` — a fórmula que o dev declarou no comentário de 26/11, `× (1 − %dif)`. A do card
  daria `10 − 50 = −40,00`.
- **Por que pode ser intencional:** alíquota negativa não existe; a fórmula do card produziria −40% sempre que o
  diferimento passasse da alíquota, que é o caso comum (diferimento de 50% sobre alíquota de 10%). A conta do dev
  é a que a LC 214/2025 descreve: o diferimento adia parte do tributo, proporcionalmente.
- **Pergunta:** confirma que a fórmula correta é a do dev — `alíquota × (1 − %redução) × (1 − %diferimento)` — e
  que o texto do RF-08 no card é que precisa ser corrigido?
- **Recomendação:** aceitar a entrega e corrigir o card. O risco de aceitar é zero para o usuário; o de "corrigir"
  para a fórmula do card é gravar alíquota negativa.
- **Quem decidiu:** Matheus Nascimento, 2026-12-23
- **Decisão:** ACEITO — só este card
- **Decidida na:** r1 — vale nesta rodada enquanto a diferença for a mesma.

### CONF-02 — CST 220 não tem nenhuma classificação tributária, e por isso não dá para usá-lo

- **Cenário:** CEN-13
- **Onde:** tela legada → aba "IBS / CBS / IS" → "CST" = "220 - Alíquota fixa" → campo "Classificação Tributária"
  (evidência P05)
- **Esperado:** o card não diz o que fazer quando um CST não tem `cClassTrib`; a Task 4 só pede "lista vazia, sem
  erro"
- **Homolog:** a lista fica vazia, o select desabilitado e aparece o toastr vermelho "Nenhuma Classificação
  Tributária encontrada para o CST informado (IBS)." — exatamente o que a Task 4 pede. Só que a Classificação é
  obrigatória (RF-05), então o CST 220 fica impossível de cadastrar: quem escolhe o 220 não consegue salvar.
- **Por que pode ser intencional:** o dev registrou na Task 2 que removeu os códigos 220001 a 220003 da carga por
  estarem "sem vigência" na NT 2025.002 v1.71. Se a SEFAZ não publicou classificação vigente para o 220, não
  haver como cadastrar é o comportamento certo.
- **Pergunta:** o CST 220 deve mesmo ficar sem classificação (e portanto inutilizável) até a SEFAZ publicar, ou o
  fiscal espera poder cadastrá-lo já?
- **Banco (M1.4 e M1.7, 2026-12-23):** há **um** CST sem nenhuma classificação tributária em toda a carga, e é o
  **Id 6, CST "220 — Alíquota fixa"** — exatamente o que a tela mostrou. Nenhum outro CST dos 18 está nessa
  situação, e nenhum `cClassTrib` ficou sem CST. O buraco é só do 220, e é o que o dev descreveu na Task 2.
- **Aguardando:** o fiscal, ou quem respondeu as regras da reforma no card
- **Recomendação:** aceitar como está. A mensagem é clara e o bloqueio protege contra gravar classificação
  inválida.
- **Quem decidiu:** Matheus Nascimento, 2026-12-23
- **Decisão:** ACEITO — só este card
- **Decidida na:** r1 — vale nesta rodada enquanto a diferença for a mesma.

### CONF-03 — a lista de CSTs que admitem redução é fechada; o card escreveu "e afins"

- **Cenário:** CEN-19, CEN-20
- **Onde:** tela legada → aba "IBS / CBS / IS" → campos "Alíquota de redução" e "Diferimento"
- **Esperado:** o RF-10 diz "habilitar a redução nos CSTs **200, 222, 510, 515 e afins**" — "e afins" não é lista
- **Homolog:** varri os 18 CSTs, um a um. A **redução** habilita em exatamente três: 200, 222 e 515. O
  **diferimento** habilita em exatamente dois: 510 e 515. Nos outros, os campos ficam travados. Em particular, o
  CST **011 "Tributação com alíquotas uniformes reduzidas"** — que pelo nome é uma redução — **não** habilita o
  campo.
- **Por que pode ser intencional:** no 011 a alíquota reduzida já é a própria alíquota informada, sem percentual
  de redução por cima; e o 510, que o RF-10 cita na lista da redução, é de diferimento, não de redução — o card
  pode ter misturado os dois campos na mesma frase.
- **Pergunta:** a lista fechada (redução em 200/222/515, diferimento em 510/515) está certa do ponto de vista
  fiscal, ou falta algum CST — em especial o 011?
- **Aguardando:** o fiscal
- **Recomendação:** aceitar e trocar o "e afins" do card pela lista fechada, depois do aval do fiscal.
- **Quem decidiu:** Matheus Nascimento, 2026-12-23
- **Decisão:** ACEITO — só este card
- **Decidida na:** r1 — vale nesta rodada enquanto a diferença for a mesma.

### CONF-06 — o que acontece no banco ao desligar a reforma e o IS

- **Cenário:** CEN-47, CEN-48
- **Onde:** tela legada → "Editar" de uma configuração com reforma → desmarcar "Nova Reforma Tributária" (ou
  "Tributa Imposto Seletivo (IS)") → "Salvar"
- **Esperado:** o card manda, na RF-15 e no CT-05, "remover o registro da tabela de reforma e gravar
  `ReformaTributaria = 0`"; e na RF-24, "limpar os campos de IS do registro gravado"
- **Homolog:** pela tela, os dois caminhos funcionam — a aba some na hora e o "Salvar" responde "Configuração de
  Imposto editada com sucesso!". O que a tela **não mostra** é o que sobrou no banco: se a linha da tabela de
  reforma foi removida mesmo, ou só ficou com a flag em 0, e se os campos de IS foram zerados ou continuam com o
  valor antigo.
- **O que a tela já mostrou:** a flag muda, sim — depois de desmarcar e salvar, a linha do grid voltou a expandir
  com "ICMS \| IPI \| PIS \| COFINS". Mas o **registro não é removido**: ao remarcar o checkbox (CEN-49), o CST
  620, a classificação 620001, as alíquotas 1,23 e 7,89, o ad rem 1234,5678 e a unidade "KG" voltaram todos
  preenchidos. Se a linha tivesse sido apagada, não haveria de onde trazê-los.
- **A contradição está no próprio card:** a RF-15 e o CT-05 mandam "remover o registro da tabela de reforma",
  enquanto o comentário do dev de 26/11 descreve o oposto como proposital — "quem marca de novo não perde o que já
  tinha cadastrado". As duas coisas não podem valer ao mesmo tempo, e por isso isto é pergunta, não falha.
- **Pergunta:** o registro deve mesmo ser apagado ao desmarcar (e a pessoa redigitar tudo se voltar atrás), ou
  manter os dados é o comportamento desejado e o texto da RF-15 é que precisa mudar? E, na mesma linha, os campos
  de IS devem ser zerados no banco (RF-24)?
- **Banco (M3 e M4, 2026-12-23):** a tabela de reforma tem **uma linha viva** em toda a base — Id 3, configuração
  **309**, CFOP 5101, unidade FRANPLUS, CST 000 / classificação 000001, IBS estadual 0,10 e CBS 0,90, com
  `TributaIS = 0` e todos os campos de IS em `NULL`. O M4.2 acha **0** configurações com flag 0 e linha de reforma,
  e o M4.4 não acha órfã nenhuma. Isso **não** desmente a tela: a linha que esteve com flag 0 era a do registro de
  teste, excluída no CEN-54. A prova de que desligar não apaga continua sendo o CEN-49, onde o registro foi
  **reaberto** (leitura do banco, não do formulário) e trouxe tudo de volta.
- **O que o banco não decidia na r1:** a parte do IS (RF-24). O M4.3 voltou vazio, mas a única linha da base nunca
  tinha tido IS gravado — e, enquanto a **r1 FAL-03** existisse, não havia como gravar IS para depois conferir se
  foi limpo.
- **Nesta rodada dá para medir (2026-12-28):** a r1 FAL-03 está corrigida, e o registro **797** foi gravado com o
  bloco de IS completo (CST do IS 000, classificação 000001, alíquota 3,50, ad rem 1234,5678, unidade KG). Com ele
  na base, desmarcar "Tributa IS" e salvar (CEN-48) produz, pela primeira vez, o caso que a consulta **M3.2**
  precisa para decidir a RF-24: se os cinco campos de IS ficam `NULL` (o que o card manda) ou guardam o valor
  antigo (o que o dev entregou para a reforma, e que o testador aceitou na r1).
- **Recomendação:** manter o que foi entregue e corrigir a RF-15. Apagar o registro faria qualquer desmarcar
  acidental custar o recadastro inteiro da aba; manter não causa dano, porque a flag em 0 já tira a configuração
  do regime — e o M1.5 mostra que as duas informações não se contradizem na base.
- **Aguardando:** a decisão do testador (o banco já foi consultado)
- **Quem decidiu:** Matheus Nascimento, 2026-12-23
- **Decisão:** ACEITO — só este card
- **Decidida na:** r1 — vale nesta rodada enquanto a diferença for a mesma.

### CONF-05 — os avisos de obrigatório vêm um por vez, não todos juntos

- **Cenário:** CEN-44
- **Onde:** tela legada → aba "IBS / CBS / IS" → botão "Salvar"
- **Esperado:** o dev declarou no comentário de 26/11 (task 2677) que o validador "devolve todas as mensagens de
  uma vez". O card não pede isso em nenhum critério.
- **Homolog:** com o CST e a Classificação os dois em branco, o "Salvar" mostrou só "Informe o CST do IBS/CBS.".
  Preenchido o CST, o "Salvar" seguinte mostrou "Selecione a Classificação Tributária do IBS/CBS.". Ou seja: o
  usuário descobre um problema de cada vez, e precisa de um clique por campo que falta.
- **Por que pode ser intencional:** quem barra é o validador **do cliente**, que para na primeira pendência; o
  validador do servidor, que o dev descreveu, nunca chega a ser exercido por esse caminho, porque o cliente não
  deixa a requisição sair. As duas coisas podem estar certas ao mesmo tempo.
- **Pergunta:** a tela deve juntar as pendências num aviso só, como o dev descreveu para o servidor, ou mostrar
  uma por vez é o padrão aceito nesta tela? (A mesma tela já se comporta assim nos obrigatórios antigos, que
  aparecem todos marcados em vermelho de uma vez — ali o comportamento é diferente do da aba nova.)
- **Recomendação:** sem fonte no card, não é falha. Vale uma linha para o dev, porque na mesma tela os
  obrigatórios antigos marcam os quatro campos de uma vez e os novos avisam um por vez — duas experiências
  diferentes no mesmo "Salvar".
- **Quem decidiu:** Matheus Nascimento, 2026-12-23
- **Decisão:** ACEITO — só este card
- **Decidida na:** r1 — vale nesta rodada enquanto a diferença for a mesma.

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

### OBS-01 — o CFOP do cabeçalho da aba "IBS / CBS / IS" é cortado em qualquer tamanho de tela

- **Onde:** tela .NET Core → "Configurações de Impostos" → "Visualizar" ou "Editar" → aba "IBS / CBS / IS" →
  campo "CFOP" do cabeçalho, ao lado de "Natureza da Operação" e "Unidade de Negócio" (evidência P37)
- **Como reproduzir:** Faturamento > Parâmetros > Configurações de Impostos → "Buscar" → "Visualizar" numa
  configuração com reforma e CFOP de descrição longa (usei a 797, CFOP 5401, natureza "QA 2674 R2") → aba
  "IBS / CBS / IS" → ler o campo "CFOP"
- **Observado:** o valor gravado é "5401 - Venda de produção do estabelecimento quando o produto esteja sujeito ao
  regime de substituição tributária" — 716 px de texto num campo de **377 px em 1920×1080**. Aparece
  "5401 - Venda de produção do estabelecimento quando o" e o resto some, sem reticências e sem tooltip. Em
  768×1024 o campo cai para 208 px. Não é item da responsividade porque corta já na tela cheia.
- **Atenção:** o campo é `readonly`, não `disabled` — dá para clicar nele e andar com as setas para ler o texto
  inteiro. Por isso é observação, e não falha: nada se perde e há como chegar à informação.
- **Sugestão ao dev:** dar ao campo a largura das três colunas, ou pôr a descrição do CFOP abaixo do código, como
  o próprio "CST IBS/CBS" faz com "Alíquota reduzida".

| Homolog |
|---|
| ![P37 homolog — o CFOP do cabeçalho mostra só "5401 - Venda de produção do estabelecimento quando o" em 1920×1080](prints/P37-homolog-netcore-cfop-cortado-1920.png) |

### OBS-02 — a trava "nota com contas a receber não transmite" não tem como ser alcançada pela tela

- **Onde:** Faturamento → NF-e → "Transmitir", com o CFOP da nota marcado com "Nova Reforma Tributária" (CEN-119)
- **Como reproduzir:** emitir uma NF-e com CFOP marcado e tentar ter o contas a receber gerado **antes** de clicar
  em "Transmitir"
- **Observado:** não há como. Pelo testador, o contas a receber da nota é gerado **depois** da transmissão; antes
  dela a nota não tem título. A entrega de 29/12 diz "Se a nota já tiver contas a receber e o CFOP estiver marcado,
  a transmissão é bloqueada com aviso", mas a rodada não achou caminho que chegue a esse estado, e o aviso não foi
  visto.
- **Atenção:** não é falha — nada foi medido errado. O cenário ficou NÃO VERIFICADO.
- **Sugestão ao dev:** dizer em que fluxo a nota chega ao "Transmitir" já com contas a receber (retransmissão depois
  de rejeição? nota gerada de pedido que já tem financeiro? importação?), para o QA reproduzir o aviso. Se não houver
  nenhum, a trava é só defensiva e o texto da entrega pode dizer isso.

### OBS-03 — o DANFE deixa em branco o "Tipo de regime de apuração do IBS e da CBS"

- **Onde:** DANFE da NF-e, quadro do emitente → campo "TIPO DE REGIME DE APURAÇÃO DO IBS E DA CBS", ao lado de
  "CÓDIGO DO REGIME TRIBUTÁRIO" (evidências P53, P55 e P57)
- **Como reproduzir:** Faturamento → NF-e → emitir e transmitir uma nota da FRAN PLUS com o CFOP 5101 da
  configuração 309 (com ou sem "Nova Reforma Tributária" marcada) → abrir o DANFE → ler o campo ao lado de
  "CÓDIGO DO REGIME TRIBUTÁRIO"
- **Observado:** o campo sai vazio nas duas notas da rodada — a NF-e 22.175, com IBS/CBS no XML, e a 22.176, sem.
  O XML de envio também não traz informação de regime de apuração do IBS/CBS: o DANFE não tem de onde preencher.
  "CÓDIGO DO REGIME TRIBUTÁRIO" sai preenchido ("1 - SIMPLES NACIONAL").
- **Atenção:** o card não pede esse campo, por isso é observação e não falha. O testador decidiu (2026-12-30)
  levá-lo ao dev como observação.
- **Sugestão ao dev:** dizer se o campo deve vir preenchido já nesta fase (e de qual cadastro ele sai) ou se fica em
  branco até a etapa da reforma que o gera; se for o segundo caso, nada a fazer neste card.

| Homolog |
|---|
| ![P57 DANFE da NF-e 22.176, recorte — "TIPO DE REGIME DE APURAÇÃO DO IBS E DA CBS" em branco, ao lado de "1 - SIMPLES NACIONAL"](prints/P57-homolog-danfe-nf22176-regime-apuracao-em-branco.png) |

## Rodada anterior

Reteste de [`r1-2026-12-23-matheus-nascimento`](../r1-2026-12-23-matheus-nascimento/relatorio.md). Cada falha de lá é conferida nesta rodada.

<!-- Situação de FAL: CORRIGIDA · PERSISTE (FAL-NN) · PARCIAL (FAL-NN) ·
     ACEITA (CONF-NN) · PADRONIZAÇÃO (PAD-NN) · NÃO VERIFICADA. O que persiste mantém o número.
     A confirmar que ficou pendente: REAPRESENTADA (CONF-NN), com o mesmo número.
     Evidência: os prints desta rodada que provam (P01, P03). Comentário curto depois de " — ". -->

| Item anterior | Situação nesta rodada | Evidência |
|---|---|---|
| r1 FAL-02 — "Unidade tributável IS" é texto livre, e não a lista fechada de unidades (MÉDIA) | ACEITA (CONF-09) | P01, P06, P22 — "Unidade Tributável IS" é `<select>` com as cinco unidades ("Selecione...", UN, KG, L, M³, MWh) nas duas telas. As de **IBS e CBS**, porém, continuam `<input type="text" maxlength="6">` com placeholder "Ex.: LT, KG", também nas duas telas — e o item c02a do checklist pedia os três. O RF-22 pede o select só no bloco de IS — a parte que o card cobre está corrigida. O que falta em IBS/CBS vinha do checklist c02a do QA, não do card: virou a CONF-09, aceita em 2026-12-28 |
| r1 FAL-03 — marcar "Tributa Imposto Seletivo (IS)" trava a configuração: não dá mais para salvar (MÉDIA) | CORRIGIDA | P04, P26 — na legada, com o IS preenchido, "Salvar" respondeu "Configuração de Imposto Cadastrado com sucesso!" e criou o registro 797; na .NET Core, "SUCESSO — Configuração de imposto cadastrada com sucesso." e o registro 799. Nas duas, o CST do IS deixou de ser obrigatório-e-desabilitado ao mesmo tempo |
| r1 FAL-01 — "CST do IS" é um select, e não o campo com lupa que o card pede (BAIXA) | CORRIGIDA | P01, P02, P22 — nas duas telas. Na legada o campo virou `<input type="text">` com a lupa ao lado (`ReformaTributaria.pesquisarCstIS()`), que abre o modal "Resultado da Pesquisa" com os 5 CSTs oficiais; na .NET Core, lupa própria e o mesmo comportamento. Fica a CONF-08 sobre o modal da legada não ter filtro |

## Cenários

<!-- Os cenários nascem da triagem (triagem.md): os critérios do card, os padrões das telas novas e os modelos de
teste (modelos-de-teste/) — nenhum compara com a legado; a parte que é troca de tela foi para a qa-paridade-legado.
Uma tabela por parte da funcionalidade (### <parte>), a primeira sempre a do discriminante. Uma linha por cenário; o ID (CEN-NN) não muda entre rodadas.

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-01 | (exemplo) Menu "Comercial > Pedido > Aprovação" aparece | Card (crit. 1) | item "Aprovação" no menu | — | | NÃO VERIFICADO |
| CEN-02 | (exemplo) "SALVAR" sem "Vendedor" (grava) | Card (crit. 3) | barra com "Informe o vendedor." | salvou sem aviso | P04 | FALHA (FAL-01) |
| CEN-03 | (exemplo) Valor na grid | Padrão (moeda numa linha) | "R$ 1.234,56" numa linha | numa linha | P02 | CONFORME |

Fonte: Card (crit. N) · Card (descrição) · Padrão (<decisão>) · Modelo (<arquivo>) · Testador · Triagem (A CONFIRMAR) ·
Sem fonte. O Esperado é escrito ANTES de executar, um desfecho só, com o texto literal da tela; sem fonte, é a
hipótese, marcada "(hipótese)" — e o que a contrariar vira CONF, não falha.
Cenário que grava leva "(grava)" no texto.
Status: CONFORME · FALHA (FAL-NN) · A CONFIRMAR (CONF-NN) · ACEITO (CONF-NN) · PADRONIZAÇÃO (PAD-NN) ·
NÃO VERIFICADO (motivo na coluna Homolog).
Barra vertical dentro do texto de uma célula se escreve "\|". -->
### Discriminante

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-01 | O bloco "Imposto Seletivo" e o checkbox "Tributa Imposto Seletivo (IS)" existem na aba "IBS / CBS / IS" | Card (RF-20) + comentário do dev 26/11 | o checkbox e o bloco aparecem na aba — na legado o painel de IS era "só um rótulo, sem campo nenhum atrás" | a entrega chegou. Na legada, a aba "IBS / CBS / IS" traz o painel "Imposto Seletivo (IS)" com o checkbox "Tributa Imposto Seletivo (IS)" e, marcado, o bloco inteiro de campos — não é mais só um rótulo | P01 | CONFORME | CONFORME |
| CEN-02 | Onde a entrega está: a aba "IBS / CBS / IS" na tela do **sistema novo** (`https://homolog.gcpro.com.br/`) — **de volta ao escopo** por decisão do testador em 2026-12-27 | Card (RN-09, seção "Fora": "A tela roda no .NET Core") + dev 24/12 ("a tela do .NET Core, que agora também tem a aba IBS / CBS / IS") | o modal de configuração abre com **quatro** abas e o checkbox "Nova Reforma Tributária" na aba "INFORMAÇÕES GERAIS" | a entrega chegou também aqui. Em `https://homolog.gcpro.com.br/Faturamento/ConfiguracaoImposto`, marcar "Nova Reforma Tributária" faz surgir a quarta aba, "IBS / CBS / IS", com a aba completa — topo só leitura, CST com lupa, classificação, as três linhas de alíquota, carga efetiva, crédito presumido, monofasia e o bloco de Imposto Seletivo | P21 | NÃO VERIFICADO | CONFORME |
### Checkbox "Nova Reforma Tributária" e a aba (RF-01, RF-02, RF-03)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-03 | "+ NOVO": o checkbox "Nova Reforma Tributária" na aba "INFORMAÇÕES GERAIS", desmarcado | Card (RF-01) | o checkbox aparece ao lado de "Ativo" e "Gerar Financeiro", desmarcado | o checkbox `#novaReformaTributaria` existe na aba "INFORMAÇÕES GERAIS" e nasce desmarcado | P01 + página | CONFORME | CONFORME |
| CEN-04 | Marcar "Nova Reforma Tributária" exibe a aba "IBS / CBS / IS"; desmarcar oculta | Card (CA-01, RF-02) | marcada, a aba aparece; desmarcada, some | marcando, o `#li-ibscbs` passou de `display: none` para `block` e a aba "IBS / CBS / IS" apareceu | P01 + página | CONFORME | CONFORME |
| CEN-05 | As abas "ICMS" e "IPI / PIS / COFINS" continuam acessíveis com a reforma marcada **e** desmarcada | Card (CA-02, RF-02) | as quatro abas visíveis e clicáveis nos dois estados | com a reforma marcada, as **quatro** abas aparecem na mesma barra: "INFORMAÇÕES GERAIS", "ICMS", "IPI / PIS / COFINS" e "IBS / CBS / IS" | P01 | CONFORME | CONFORME |
| CEN-06 | Topo da aba: CFOP, natureza da operação e unidade de negócio, somente leitura | Card (RF-03) | os três exibidos e não editáveis | "CFOP", "Natureza da Operação" e "Unidade de Negócio" no topo da aba, os três `readOnly`, preenchidos com "5401 - Venda de produção…", "QA 2674 R2" e "LOJA" | P01 + página | CONFORME | CONFORME |
### Enquadramento: CST e cascata do cClassTrib (RF-04, RF-05, RF-06)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-07 | A lupa do "CST": modal de pesquisa com Código, Descrição e filtro de texto | Card (RF-04) | o modal abre com as duas colunas e um campo de filtro que reduz a lista | modal "Resultado da Pesquisa" com as colunas "CST", "Descrição" e "Selecionar" e campo de filtro: digitar "Isenção" reduziu para **"Mostrando 1 a 1 de 1 linhas (filtered from 18 total entries)"**, com o CST 400 | P07 + página | CONFORME | CONFORME |
| CEN-08 | O modal do CST lista os **18** CSTs oficiais | Card (RF-18) + dev 24/11 | 18 códigos | "Mostrando 1 a 5 de 18 linhas", em 4 páginas; a primeira traz 000, 010, 011, 200 e 220 — os 18 oficiais seguem carregados depois da carga nova do IS | P07 + página | CONFORME | CONFORME |
| CEN-09 | A descrição do CST escolhido aparece junto ao campo | Card (RF-04) | ex.: "000 - Tributação integral" com a descrição ao lado | escolhido o 000, o campo passou a exibir "000 - Tributação integral" — código e descrição no próprio campo; o toastr confirma ("CST 220 encontrado!", no caso do 220) | página | CONFORME | CONFORME |
| CEN-10 | "Classificação Tributária" nasce desabilitada com o texto "Selecione o CST antes" | Card (RF-05) | campo desabilitado, com esse texto literal | o `#classTribIBS` nasce `disabled`; com o CST 000 escolhido, habilita e lista 6 códigos "000xxx" | página | CONFORME | CONFORME |
| CEN-11 | CST 000 escolhido: a Classificação lista **apenas** os `cClassTrib` do 000 | Card (CA-03, RF-05, RN-02) | só códigos que começam por "000" | CST 000 → 6 classificações, de "000001 - Situações tributadas integralmente pelo IBS e CBS." a "000006". Nenhum código de outro CST | página | CONFORME | CONFORME |
| CEN-12 | Trocar o CST de 000 para 200 limpa a Classificação já escolhida | Card (CA-03, RF-06) | o campo volta a vazio e passa a listar os do 200 | com "000001" escolhida, trocar o CST para 200 devolveu o campo a vazio e trocou a lista pelos 56 códigos do 200 | página | CONFORME | CONFORME |
| CEN-13 | CST sem `cClassTrib` cadastrado: lista vazia, sem erro | Card (Task 4, crit. de verificação) | lista vazia e a tela segue utilizável | CST 220 "Alíquota fixa": a lista fica **sem nenhuma opção**, o select `disabled`, **sem erro**, e a tela avisa em toastr "Nenhuma Classificação Tributária encontrada para o CST informado (IBS)." — igual à r1, aceito na CONF-02 | página | CONFORME | CONFORME |
| CEN-108 | Apagar o texto do campo "CST" do IBS/CBS e salvar (grava) — nasceu da execução, não estava em nenhum modelo | Modelo (cadastro: a tela não grava valor diferente do que mostra) | ou a tela barra com "Informe o CST do IBS/CBS.", ou grava vazio; nunca grava o valor antigo confirmando sucesso | o texto some da tela, mas o valor continua no atributo `data-cst` e a classificação em "200001"; "Salvar" responde "Configuração de Imposto editada com sucesso!" e, reaberto, o CST volta a "200 - Alíquota reduzida". No campo gêmeo "CST do IS" e na tela .NET Core o mesmo gesto limpa o valor e o "Salvar" barra | P14, P15, P16 | — | FALHA (FAL-04) |
### Bloco IBS e CBS: alíquotas e alíquota efetiva (RF-07, RF-08, RF-09)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-14 | Três linhas "IBS Estadual", "IBS Municipal" e "CBS" × colunas "Alíquota", "% Redução", "% Diferimento" e "Alíquota efetiva" | Card (RF-07) | as três linhas e as quatro colunas | as três linhas existem como painéis recolhíveis — IBS > "ESTADUAL", IBS > "MUNICIPAL" e o bloco "CBS" —, cada um com "Alíquota", "Alíquota de redução", "Diferimento" e "Alíquota efetiva" | P06 | CONFORME | CONFORME |
| CEN-15 | A "Alíquota" é **digitável** nas três linhas | Card (CA-13, RF-07) | campo editável, não bloqueado (o protótipo mostrava bloqueado — "isso não vale") | as três alíquotas aceitaram "1,23", "4,56" e "7,89" digitadas tecla por tecla; nenhuma é bloqueada | página | CONFORME | CONFORME |
| CEN-16 | CA-04: alíquota 0,10 com 50% de redução no IBS Estadual | Card (CA-04, RF-08) | "Alíquota efetiva" exibe 0,05 em tempo real | alíquota "0,10" e redução "50,00" no IBS Estadual → "Alíquota efetiva" exibiu **"0,0500%"** assim que saí do campo | página | CONFORME | CONFORME |
| CEN-17 | Fórmula com diferimento: alíquota 10,00, redução 0, diferimento 50 | Card (RF-08) × dev 26/11 | 5,00 — a fórmula que o dev declarou, `× (1 − %dif)` (hipótese); o RF-08 literal, `− %dif`, daria −40,00, resultado impossível para uma alíquota | com o CST 515, alíquota "10,00", redução "0,00" e diferimento "50,00" → "Alíquota efetiva" = **"5,0000%"**. Confirma de novo a fórmula do dev, `× (1 − %dif)`, aceita na CONF-01 | página | ACEITO (r1 CONF-01) | CONFORME |
| CEN-18 | "Carga efetiva total" abaixo da tabela | Card (RF-09) | a soma das três alíquotas efetivas, recalculada ao digitar | "Carga efetiva total (IBS + CBS)" exibiu **"13,6800%"** (1,23 + 4,56 + 7,89), recalculada a cada campo — o mesmo valor da r1 | P05 + página | CONFORME | CONFORME |
### Habilitação condicional por CST (RF-10, RF-11, RF-13)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-19 | CSTs que admitem redução — 200, 222 e 515 — habilitam "% Redução" | Card (RF-10) + dev 26/11 | nos três, o campo fica editável | varredura de 11 CSTs (000, 011, 200, 222, 400, 410, 510, 515, 550, 620, 830): a redução habilita em **200, 222 e 515** e em mais nenhum. O 011 segue sem habilitar, como na r1 (CONF-03) | página | CONFORME | CONFORME |
| CEN-20 | CSTs que admitem diferimento — 510 e 515 — habilitam "% Diferimento" | Card (RF-10) + dev 26/11 | nos dois, o campo fica editável | na mesma varredura, o diferimento habilita em **510 e 515** e em mais nenhum | página | CONFORME | CONFORME |
| CEN-21 | CST 000: "% Redução" e "% Diferimento" desabilitados | Card (RF-10) | os dois travados | com o CST 000, "Alíquota de redução" e "Diferimento" ficam `disabled` no estadual, no municipal e no CBS; a alíquota segue editável | página | CONFORME | CONFORME |
| CEN-22 | CST 400 (isenção): zera e desabilita **todos** os percentuais; a carga total vai a zero | Card (CA-05, CT-03, RF-11) | percentuais zerados e travados, "carga efetiva total" em "0,00%" | ao trocar para o 400, a alíquota digitada virou "0,00" e ficou `disabled` junto com redução e diferimento; "Carga efetiva total" foi a **"0,0000%"** | página | CONFORME | CONFORME |
| CEN-23 | Varredura da desoneração: CSTs 410, 550 e 830 se comportam como o 400 | Card (RF-11) | os três zeram e travam os percentuais | 410, 550 e 830 se comportam como o 400: zeram e travam alíquota, redução e diferimento, com carga "0,0000%" | página | CONFORME | CONFORME |
| CEN-24 | Monofasia habilitada **somente** no CST 620 — alternar 000 ↔ 620 | Card (CA-06, CT-04, RF-13, RN-06) | o bloco só habilita no 620 e volta a travar no 000 | com o CST 620 "Tributação monofásica", os dois "Tipo de operação monofásica" (`#tipoOperacaoIBSMono` e `#tipoOperacaoCBSMono`) ficam habilitados; com o CST 000, travados | P06 + página | CONFORME | CONFORME |
| CEN-25 | "Tipo de operação monofásica": as opções Padrão, Retenção, Restituição e Diferimento | Card (RF-13) | as quatro na lista | "Selecione...", "Monofásico padrão", "Retenção monofásica", "Restituição monofásica" e "Diferimento monofásico" — as quatro do card, iguais no IBS e no CBS | página | CONFORME | CONFORME |
### Crédito Presumido (RF-12)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-26 | Bloco "Crédito Presumido": código com lupa e "% do crédito" | Card (RF-12) | os dois campos, por aplicação | painel "PRESUMIDO" dentro do IBS e outro dentro do CBS, cada um com "Código do crédito presumido" (campo com lupa) e "Percentual do crédito presumido" | P06 | CONFORME | CONFORME |
| CEN-27 | A lupa do crédito presumido lista os códigos de `Administracao_CreditoPresumido_IBSCBS` | Card (RF-12) + dev 26/11 | a lista abre com os códigos aplicáveis ao tributo da lupa | a lupa do IBS (`#btnCredPresIBS`) abre com **"Mostrando 1 a 5 de 10 linhas"** e a do CBS (`#btnCredPresCBS`) com **"Mostrando 1 a 5 de 11 linhas"**; a do CBS já traz o código **5** na primeira página, que não aparece na do IBS. Cada lupa filtra pelo tributo do seu painel, como na r1 | página | CONFORME | CONFORME |
| CEN-28 | Quantas aplicações o bloco tem — duas no banco, três no protótipo (ponto 4 das dúvidas, **em aberto**) | Sem fonte | duas: IBS e CBS (hipótese) | duas aplicações, como no banco: `idCredPresIBS` + `pCredPres` no painel do IBS e `idCredPresCBS` + percentual no do CBS. Não há a terceira linha do protótipo nem "Condição suspensiva" | página | CONFORME | CONFORME |
### Bloco Imposto Seletivo (RF-20, RF-21, RF-22, RF-23)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-29 | Checkbox "Tributa Imposto Seletivo (IS)" desmarcado por padrão | Card (RF-20) | desmarcado ao abrir | `#tributaIS` nasce desmarcado e o bloco de IS fica oculto; o checkbox **não** está `disabled`, porque a tabela oficial agora existe (ver CEN-82) | P01 + página | CONFORME | CONFORME |
| CEN-30 | Marcar "Tributa IS" exibe o bloco "Imposto Seletivo"; desmarcar oculta | Card (CA-14, RF-20) | o bloco aparece e some pelo checkbox | marcando, o bloco "IMPOSTO SELETIVO (IS)" aparece com "CST do IS", "Classificação Tributária do IS", "Alíquota IS", "Ad rem IS" e "Unidade tributável IS" | P01 | CONFORME | CONFORME |
| CEN-31 | O aviso permanente do bloco, literal | Card (CA-17, RF-23) | "O Imposto Seletivo entra em vigor em 2027. Os campos são cadastrados agora e ainda não são enviados na nota." | em faixa amarela, literal: "O Imposto Seletivo entra em vigor em 2027. Os campos são cadastrados agora e ainda não são enviados na nota." | P01 | CONFORME | CONFORME |
| CEN-32 | "CST do IS" é campo com lupa, que abre o modal de pesquisa (r1 FAL-01) | Card (RF-21: "**CST do IS** — campo com lupa") + dev 24/12 | campo de texto com lupa ao lado, que abre o modal "Resultado da Pesquisa" com os CSTs de IS — o mesmo componente do "CST" do IBS/CBS | **corrigido**: o "CST do IS" é `<input type="text">` com o botão de lupa `#btnPesquisarCstIS` (`ReformaTributaria.pesquisarCstIS()`) ao lado, que abre o modal "Resultado da Pesquisa" — o mesmo componente do "CST" do IBS/CBS. O `<select>` da r1 não existe mais | P01 | FALHA (r1 FAL-01) | CONFORME |
| CEN-33 | Cascata do IS: a "Classificação Tributária do IS" nasce desabilitada antes de escolher o CST do IS | Card (RF-21) + dev 26/11 (2678) | select desabilitado com "Selecione o CST do IS antes", e habilitado depois de escolhido o CST | o `#classTribIS` nasce `disabled` com o texto literal "Selecione o CST do IS antes" e habilita assim que o CST do IS é escolhido | P01 + página | CONFORME | CONFORME |
| CEN-34 | Campos do bloco: ad valorem (%), ad rem (R$ por unidade) e "unidade tributável" como select | Card (RF-22) | os três, com o select trazendo UN, KG, L, M³ e MWh | **corrigido**: a "Unidade tributável IS" é `<select>` com "Selecione...", **"UN", "KG", "L", "M³" e "MWh"** — as cinco do RF-22, inclusive o "L", que o comentário do dev de 24/12 não cita. O campo de texto livre com placeholder "Ex.: LT, KG" da r1 não existe mais no bloco de IS | P01 + página | FALHA (r1 FAL-02) | CONFORME |
| CEN-35 | "Tributa IS" marcado, com o CST do IS preenchido: a configuração salva (r1 FAL-03) (grava) | Card (RF-20, RF-21) + Modelo (cadastro: a tela não pode deixar o usuário num estado de que ele não consegue sair salvando) + dev 24/12 ("Já dá para escolher o CST e salvar") | o "Salvar" responde "Configuração de Imposto editada com sucesso!" e grava, sem o beco sem saída da r1 | **corrigido**: com o "CST do IS" = "000 - Tributação integral" e a classificação "000001 - Primeiro fornecimento de bem", o "Salvar" respondeu **"Configuração de Imposto Cadastrado com sucesso!"** e gravou o registro **797**. O beco sem saída da r1 acabou: a tabela oficial de IS existe e o campo obrigatório tem o que oferecer | P04 | FALHA (r1 FAL-03) | CONFORME |
### Ad rem acima de R$ 100,00 (CA-16, CT-12, RN-11)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-36 | Digitar "1.234,5678" no ad rem de IBS, de CBS e de IS: a máscara aceita 4 casas e valor acima de 100 | Card (CA-16, CT-12, RN-11) + dev 26/11 | os três campos aceitam o valor inteiro, com as 4 casas | o "Ad rem IS" aceitou "1234,5678" digitado tecla por tecla e manteve as 4 casas; os seis ad rem monofásicos usam a mesma máscara (`maxlength=16`) e nascem "0,0000". Nenhum truncou em 100 | P06 + página | CONFORME | CONFORME |
| CEN-37 | Gravar "1.234,5678" nos três ad rem e reabrir (grava) | Card (CA-16, CT-12) | os três voltam "1.234,5678", sem truncar em 100 nem perder casas | o "Ad rem IS" recebeu "1234,5678" digitado tecla por tecla, gravou e, reaberto, voltou **"1234,5678"** — as 4 casas e o valor acima de 100, agora medido também no IS, o que a r1 não conseguiu | P05 + página | CONFORME | CONFORME |
### Gravação, validação e persistência (RF-14, CT-01, CT-02, CT-06, CT-11)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-38 | CT-01: configuração do CFOP 5102, marcar a reforma, CST 000 + `cClassTrib`, sem redução nem diferimento, salvar (grava) | Card (CT-01) | aviso de sucesso e o registro gravado | registro criado com CFOP **5401** e natureza **"QA 2674 R2"**: CST 000, classificação 000001, alíquotas 1,23 / 4,56 / 7,89 → toastr verde "Configuração de Imposto Cadastrado com sucesso!", e o registro aparece na busca com o id **797** | P04 | CONFORME | CONFORME |
| CEN-39 | Reabrir em "Editar" e conferir campo a campo: CST, Classificação e as três alíquotas | Card (CA-13) + Modelo (cadastro C10) | tudo como foi digitado | reaberto o 797 em "Editar": CST "000 - Tributação integral", classificação "000001", alíquotas "1,23", "4,56" e "7,89", efetivas "1,2300%", "4,5600%" e "7,8900%" e carga total "13,6800%" — todos como digitados | P05 | CONFORME | CONFORME |
| CEN-40 | CT-02: CST 200 com 50% de redução no IBS Estadual, salvar (grava) | Card (CT-02) | grava, com o percentual em `AliquotaReducaoIBS` | trocado o CST do 797 para "200 - Alíquota reduzida", classificação "200001", redução estadual "50,00" → "Alíquota efetiva" estadual caiu para **"0,6150%"** e a carga total para **"13,0650%"** (os mesmos números da r1); o "Salvar" respondeu "Configuração de Imposto editada com sucesso!" | página | CONFORME | CONFORME |
| CEN-41 | CT-11: bloco de IS preenchido (o que for possível), salvar e reabrir (grava) | Card (CT-11) | os valores de IS gravados e recarregados na edição | **finalmente medido**: reaberto o 797, o bloco de IS voltou inteiro — CST do IS "000 - Tributação integral", classificação "000001 - Primeiro fornecimento de bem", alíquota "3,50", ad rem "1234,5678" e unidade "KG" — lido no próprio formulário reaberto. **Confirmado também no banco** (M3.1): a linha do 797 tem `TributaIS = 1`, `CSTIS = 000`, `ClassificacaoTributariaIS = 000001`, `AliquotaIS = 3.50`, `AdRemIS = 1234.5678` e `UnidadeTributavelIS = KG` | P05, M3.1 (testador) | NÃO VERIFICADO | CONFORME |
| CEN-42 | CT-06: "Salvar" com a reforma marcada e **sem CST** (grava? não — a tela deve barrar) | Card (CT-06, RF-04) | bloqueio com aviso de campo obrigatório, no padrão da tela; nada gravado | barrou. Com os obrigatórios antigos preenchidos e a aba nova vazia, "Salvar" devolveu **"Informe o CST do IBS/CBS."** e o formulário continuou aberto; a busca posterior por "QA 2674 R2 OBRIG" não achou nenhum registro, logo nada foi gravado | P11 | CONFORME | CONFORME |
| CEN-43 | CT-06: "Salvar" com CST e **sem Classificação Tributária** (grava? não) | Card (CT-06, RF-05) | bloqueio com aviso; nada gravado | barrou. Com o CST "000 - Tributação integral" escolhido e a Classificação Tributária em branco (o select carregou as 7 opções do CST mas não seleciona nenhuma sozinho), "Salvar" devolveu **"Selecione a Classificação Tributária do IBS/CBS."**, sem gravar | P11 | CONFORME | CONFORME |
| CEN-44 | O validador do servidor devolve "todas as mensagens de uma vez" | dev 26/11 (2677) | uma resposta só, com a lista dos problemas | uma resposta só. Salvando o registro novo sem os obrigatórios antigos, o primeiro aviso veio com as quatro mensagens juntas: "O preenchimento do campo “CST COFINS” é obrigatório. / O preenchimento do campo “CST PIS” é obrigatório. / O preenchimento do campo “Enquadramento Legal IPI” é obrigatório. / O preenchimento do campo “CST IPI” é obrigatório.", e os quatro campos ganharam a borda de erro (`has-error`) | P11 | ACEITO (r1 CONF-05) | CONFORME |
| CEN-45 | Percentual fora de 0–100 ("101", "-1") nos campos da aba | dev 26/11 (2677) + Modelo (cálculo K05) | barrado com aviso; nada gravado | a máscara impede sair de 0–100 na digitação: "99999" trava em **"100,00"**, "-1" vira "0,01" (o sinal é ignorado) e "101" vira "1,01". Não há como chegar a percentual fora da faixa | página | CONFORME | CONFORME |
| CEN-46 | Classificação de **outro** CST enviada ao servidor | dev 26/11 (2677: "Classificação do mesmo CST") | recusada pelo validador | não verificável pela tela. Só se mediria forjando o envio ao servidor com um `cClassTrib` de outro CST, o que sai do que o usuário alcança pela tela (regra deste repositório). Pela tela o caso não acontece: o select só lista as classificações do CST escolhido, e trocar o CST limpa a escolha (CEN-89). Fica para uma verificação de API, fora do alcance desta rodada |  | NÃO VERIFICADO | NÃO VERIFICADO |
### Desligar a reforma e o IS (RF-15, RF-24, CT-05)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-47 | CT-05: desmarcar "Nova Reforma Tributária" numa configuração que a tinha e salvar (grava) | Card (CA-08, RF-15, CT-05) | "Registro removido da tabela de reforma, `ReformaTributaria = 0`" | desmarcar "Nova Reforma Tributária" no 797 escondeu a aba na hora (`display: none`) e "Salvar" respondeu "Configuração de Imposto editada com sucesso!". Na grid, a linha do 797 voltou a expandir com o cabeçalho antigo "ICMS \| IPI \| PIS \| COFINS" — ou seja, a tela deixou de tratá-lo como registro de reforma. A linha na tabela de reforma, porém, continua lá (CEN-49 prova): é o comportamento aceito na r1 CONF-06. A consulta M3.1 fecha a parte do banco | P12 | ACEITO (r1 CONF-06) | ACEITO (CONF-06) |
| CEN-48 | RF-24: desmarcar "Tributa IS" e salvar (grava) | Card (RF-24) | "limpar os campos de IS do registro gravado" | **medido pela primeira vez** (a r1 FAL-03 impedia): com o bloco de IS gravado no 797, desmarcar "Tributa IS" e salvar respondeu "Configuração de Imposto editada com sucesso!" e deixou `TributaIS` em 0. Mas, **reaberto** o registro e remarcado o checkbox, voltaram **todos** os campos — CST do IS "000", classificação "000001", alíquota "3,50", ad rem "1234,5678" e unidade "KG". Como a leitura veio do banco, e não do formulário, os campos de IS **não são limpos**: é o oposto do que a RF-24 manda, e exatamente o que o dev declarou como proposital. A consulta M3.2 confirma no banco | P08 | ACEITO (r1 CONF-06) | ACEITO (CONF-06) |
| CEN-49 | Remarcar a reforma depois de desmarcar | Sem fonte | os dados anteriores voltam preenchidos (hipótese — é o efeito pretendido pelo dev: "quem marca de novo não perde o que já tinha cadastrado") | os dados voltam inteiros. Reaberto o 797 (reforma desmarcada e gravada), remarcar o checkbox reexibiu a aba com **todos** os valores anteriores: CST do IBS "200 - Alíquota reduzida", classificação "200001", alíquota CBS "7,89", "Tributa Imposto Seletivo (IS)" marcado, CST do IS "000 - Tributação integral" e classificação do IS "000001". A hipótese se confirmou — é o efeito pretendido pelo dev | P12 | CONFORME | CONFORME |
### Grid e modo Visualizar (RF-16, RF-17)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-50 | Linha expandida de uma configuração **com** reforma | Card (CA-09, RF-16) + Testador | exibe "Código Situação Tributária" e "Classificação Tributária" **junto com** ICMS, IPI, PIS e COFINS | a linha do CFOP 5401 "QA 2674 R2" expande com "Código Situação Tributária \| Classificação Tributária" e os valores "000 \| 000001" — **no lugar** de ICMS/IPI/PIS/COFINS, que somem da linha embora sigam cadastrados | P10, P36 | CONFORME | FALHA (FAL-05) |
| CEN-51 | Linha expandida de uma configuração **sem** reforma | Card (RF-16, Task 6) | segue com "ICMS / IPI / PIS / COFINS", igual a hoje | segue com o formato antigo. Medido duas vezes: a configuração 140 (CFOP 1102, sem reforma) expande com "ICMS \| IPI \| PIS \| COFINS" e os valores "400 \| 99 \| 98 \| 98"; e o próprio 797, com a reforma desligada no CEN-47, voltou ao mesmo cabeçalho antigo. O expansor é o ícone `img.vermais` da primeira coluna | P10 | CONFORME | CONFORME |
| CEN-52 | As duas convivem na mesma listagem | Card (Task 6, crit. de verificação) | sem quebra de layout | convivem sem quebra. Na busca sem filtro (30 configurações na página), a linha do 797 expande com "Código Situação Tributária \| Classificação Tributária" e as das configurações comuns com "ICMS \| IPI \| PIS \| COFINS", cada uma no seu formato, na mesma listagem e sem deslocamento de coluna | P10 | CONFORME | CONFORME |
| CEN-53 | Modo "Visualizar": a aba IBS/CBS/IS com **todos** os campos bloqueados, inclusive as lupas e o checkbox de IS | Card (CA-10, RF-17, Task 6) | nada editável na aba | nada editável. No modo "Visualizar" a aba monta um container próprio (`#ibscbs-visu`) com **27 campos, nenhum deles editável** — todos bloqueados —, sem botão, sem lupa e sem o checkbox clicável. O bloco de IS aparece lido: "Tributa Imposto Seletivo (IS)" = "Sim", CST "000", classificação "000001", alíquota "3,50", ad rem "1234,5678" e unidade "KG" | P09 | CONFORME | CONFORME |
### Exclusão e regressão da tela (CT-07, CT-08, CA-12)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-54 | CT-07: excluir pelo grid a configuração de reforma criada no teste (grava) | Card (CT-07) + catálogo (card 2955 r1) | confirma com "Deseja realmente excluir esta Configuração de Imposto?" e exclui sem erro de FK | exclui sem erro. Para não desfazer o 797 (que as consultas M1–M4 ainda precisam), criei um segundo registro de teste — CFOP 5401, natureza "QA 2674 R2 DEL", com reforma e CST "000"/classificação "000001" — e excluí esse. O botão pediu confirmação com o texto exato **"Deseja realmente excluir esta Configuração de Imposto?"** e os botões "SIM" e "NÃO"; confirmado, o registro saiu da listagem sem nenhum erro de chave estrangeira, e a busca sem filtro voltou a trazer as 30 configurações de antes, com o 797 intacto | P17, P18 | CONFORME | CONFORME |
| CEN-55 | O registro de reforma cai junto, pelo `ON DELETE CASCADE` (`manual`, M4) | Card (CT-07, RN-07) | nenhuma linha órfã na tabela de reforma | `LinhasDeReformaOrfas = 0`, e a FK `FK_FCIRT_ConfiguracaoImposto` está declarada com `ON DELETE CASCADE` — é o que faz a linha de reforma cair junto com a configuração. Casa com o que a tela mostrou no CEN-54 e no CEN-102: as exclusões não deram erro de integridade | P40 (testador, M4.2) e M2.5 | CONFORME | CONFORME |
| CEN-56 | CT-08: editar uma configuração comum (sem reforma) fora da aba nova e salvar (grava) | Card (CA-12, CT-08) | comportamento idêntico ao de hoje; nenhum registro criado na tabela de reforma | idêntico ao de hoje. A configuração 140 (CFOP 1102 "Compra para comercialização") abre com apenas duas abas visíveis — "ICMS" e "IPI / PIS / COFINS" —, a aba "IBS / CBS / IS" fica oculta (`display: none`) e "Salvar" respondeu "Configuração de Imposto editada com sucesso!", sem erro. Salvo sem alterar valor nenhum, para não mexer na massa de regressão; a parte "nenhum registro criado na tabela de reforma" fica para a consulta M4.1 | P13 | CONFORME | CONFORME |
| CEN-57 | Com a reforma marcada, os obrigatórios antigos da tela continuam exigidos | Catálogo (card 2955 r1, medido) | "CST IPI", "Enquadramento Legal IPI", "CST PIS" e "CST COFINS" seguem obrigatórios | seguem obrigatórios. Com "Nova Reforma Tributária" marcada no registro novo, "Salvar" barrou com os quatro avisos antigos — "CST IPI", "Enquadramento Legal IPI", "CST PIS" e "CST COFINS" —, antes mesmo de chegar à validação da aba nova. Preenchidos com os valores do catálogo (99, 999, 98, 98), a validação passou a cobrar os campos da reforma | P11 | CONFORME | CONFORME |
### Unidade de negócio e anti-IDOR (RF-19, CT-10)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-58 | CT-10: abrir pela URL uma configuração de **outra** unidade de negócio | Card (RF-19, CT-10) | "Recusa, como a tela já faz hoje nas demais abas" | não verificável com o acesso que tenho. O `admin1` enxerga as três unidades de negócio da base (catálogo da funcionalidade), então abrir uma configuração de outra unidade é acesso legítimo, não IDOR. Faltaria um usuário restrito a uma unidade só — é a dimensão "controle negativo de permissão" do débito de cobertura |  | NÃO VERIFICADO | NÃO VERIFICADO |
| CEN-59 | CT-10: salvar pela URL uma configuração de outra unidade (grava) | Card (RF-19, CT-10) | recusa, sem gravar | mesmo motivo do CEN-58: sem um usuário restrito a uma unidade, o teste não distingue recusa de acesso legítimo |  | NÃO VERIFICADO | NÃO VERIFICADO |
### Tabelas oficiais de CST e cClassTrib (RF-18, RF-25, CA-11) — banco

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-60 | SELECT nº 1: contagem das três tabelas de apoio (`manual`, M1) | Card (CA-11, RF-18) + dev 24/11 e 26/11 | 18 CSTs, 170 `cClassTrib` e 13 créditos presumidos | 18 CSTs, 170 classificações e 13 créditos presumidos de IBS/CBS, exatamente como a r1 — a carga do IS não mexeu nas tabelas que já existiam | P38 (testador, M1.1) | CONFORME | CONFORME |
| CEN-61 | SELECT nº 2 (RN-02): `LEFT(CodigoClassTrib,3) <> CST` (`manual`, M1) | Card (CA-11, RN-02) | volta **vazio** | a consulta voltou **vazia**: em `Administracao_ClassTrib_IBSCBS`, todo `CodigoClassTrib` começa pelos três dígitos do seu CST. É o "SELECT nº 2" que o card escreve na RN-02, e vale para as 170 classificações da tabela | P42 (testador, M1.5) | CONFORME | CONFORME |
| CEN-62 | As duas tabelas de IS **deixaram de estar vazias**: a SEFAZ publicou e o dev carregou (`manual`, M1) | dev 24/12 ("a SEFAZ publicou a tabela oficial do IS em 18/12/2026, Informe Técnico 2026.004 … com 5 CSTs e 39 classificações") | `CST_IS` **5** e `ClassTrib_IS` **39** — a premissa da r1 caiu e o RF-25 passa a ser executável (ver CEN-73) | `Administracao_CST_IS` com **5** linhas e `Administracao_ClassTrib_IS` com **39**. As duas tabelas estavam vazias na r1; a premissa caiu e o RF-25 passou a ser executável | P38 (testador, M1.1) | CONFORME | CONFORME |
| CEN-63 | A carga roda duas vezes sem duplicar registro e sem mudar os Ids (`manual`, M5) | Card (Task 2, crit. de verificação) + dev 24/11 | contagens iguais depois da segunda execução | não verificado: o testador rodou só a contagem de referência (`CST_IS` Ids 1 a 5, 5 registros; `ClassTrib_IS` Ids 1 a 39, 39 registros), mas não executou o script de carga uma segunda vez. Falta repetir o script no mesmo banco e comparar com esse retrato | P41 (testador, M5) | NÃO VERIFICADO | NÃO VERIFICADO |
### Migração de banco (Task 1) — banco

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-64 | As cinco colunas de IS, com tipo e tamanho (`manual`, M2) | Card (Task 1, D2) | `CSTIS VARCHAR(10)`, `ClassificacaoTributariaIS VARCHAR(10)`, `AliquotaIS DECIMAL(5,2)`, `AdRemIS DECIMAL(15,4)`, `UnidadeTributavelIS VARCHAR(6)` | `CSTIS` e `ClassificacaoTributariaIS` em `VARCHAR(10)`, `AliquotaIS` em `DECIMAL(5,2)`, `AdRemIS` em `DECIMAL(15,4)` e `UnidadeTributavelIS` em `VARCHAR(6)` — as cinco colunas exatamente como o card pede na Task 1, D2 | testador, M2.2 | CONFORME | CONFORME |
| CEN-65 | `AdRemIBS` e `AdRemCBS` em `DECIMAL(15,4)` e **nenhum** *check* de teto nas três colunas de ad rem (`manual`, M2) | Card (Task 1, crit. 3 e 4; RN-11) | precisão 15, escala 4, e nenhum `CHECK` citando `AdRem*` com `<= 100` | `AdRemIBS`, `AdRemCBS` e `AdRemIS` os três em `DECIMAL(15,4)` (precisão 15, escala 4), e **nenhum** dos 16 *checks* da tabela cita `AdRem`: os tetos de 100 existem só nas alíquotas e nos percentuais (`CK_FCIRT_AliqIS`, `CK_FCIRT_AliqCBS`, `CK_FCIRT_PerDifIBS`…). É o que o CA-16 e a RN-11 pedem, e confirma no banco o que a tela mostrou no CEN-96 | testador, M2.2 e M2.3 | CONFORME | CONFORME |
| CEN-66 | `UnidadeTributavelIBS` e `UnidadeTributavelCBS` existem (`manual`, M2) | Card (Task 1, D3) | as duas presentes | `UnidadeTributavelIBS` e `UnidadeTributavelCBS` presentes, as duas em `VARCHAR(6)`, na mesma largura da `UnidadeTributavelIS` | testador, M2.2 | CONFORME | CONFORME |
| CEN-67 | `Administracao_CST_IS` e `Administracao_ClassTrib_IS` existem, com a FK de `IdCST` (`manual`, M2) | Card (Task 1, crit. 5) | as duas tabelas e a FK ligando `ClassTrib_IS.IdCST` a `CST_IS.Id` | as duas tabelas existem e a FK `FK_ClassTrib_IS_CST` liga `Administracao_ClassTrib_IS.IdCST` a `Administracao_CST_IS.Id`, com `ON DELETE CASCADE` — o mesmo desenho da `FK_ClassTrib_CST` do IBS/CBS. As colunas são `Id`, `IdCST`, `CodigoClassTrib VARCHAR(10)` e `Nome VARCHAR(200)` na de classificação, e `Id`, `CST VARCHAR(5)` e `Descricao VARCHAR(200)` na de CST | P39 (testador, M2.1) e M2.5 | CONFORME | CONFORME |
| CEN-68 | Coluna `TributaIS` (BIT, padrão 0) e o índice único `UQ_FCIRT_IdConfiguracaoImposto` (`manual`, M2) | dev 26/11 (2677) | as duas coisas presentes | `TributaIS` existe como `BIT` com valor padrão `((0))`, e o índice `UQ_FCIRT_IdConfiguracaoImposto` está lá, NONCLUSTERED e **único** sobre `IdConfiguracaoImposto` — é ele que impede duas linhas de reforma para a mesma configuração | testador, M2.2 e M2.4 | CONFORME | CONFORME |
| CEN-69 | Regressão da tabela: as demais colunas e *constraints* permanecem como estavam (`manual`, M2) | Card (Task 1, crit. 6) | nenhuma coluna antiga removida ou renomeada; as 3 FKs e os *checks* restantes no lugar | a tabela tem 34 colunas e nenhuma antiga saiu nem mudou de nome: `CST`, `ClassificacaoTributaria`, as seis de alíquota e redução de IBS, as de crédito presumido, as de monofásico, `PerDif*` e `Ativo` seguem onde estavam. As 3 FKs no lugar (`FK_FCIRT_ConfiguracaoImposto` e `FK_FCIRT_CFOP` em CASCADE, `FK_FCIRT_UnidadeNegocio` em NO_ACTION) e os 16 *checks* intactos. As colunas novas entraram no fim (ordens 27 a 34) | testador, M2.2, M2.3 e M2.5 | CONFORME | CONFORME |
| CEN-70 | O script de migração roda duas vezes seguidas sem erro (`manual`, M6) | Card (Task 1, crit. 1) | termina sem erro e sem alterar a estrutura | não verificado: o script de migração não foi executado uma segunda vez. Falta rodá-lo de novo no banco da homolog e reconferir a estrutura (M2.2 a M2.5), que teria de sair idêntica | — | NÃO VERIFICADO | NÃO VERIFICADO |
| CEN-71 | SELECT nº 4: inconsistência entre a flag e a tabela de reforma (`manual`, M1 e M4) | Card (CA-07, CA-08) | "deve voltar vazio" | a consulta voltou **vazia**: nenhuma configuração com a flag ligada e sem linha de reforma, nem o contrário. Desta vez o instrumento varre mais do que na r1 — a base tem **3** configurações de reforma vivas (as 309, 797 e 400), contra uma só na rodada anterior | P40 (testador, M4.1 e M4.2) | CONFORME | CONFORME |
### Imposto Seletivo com as tabelas oficiais publicadas (RF-21, RF-22, RF-25) — novo nesta rodada

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-73 | RF-25: carga das tabelas oficiais de IS — contagem e consistência (`manual`, M1) | Card (RF-25) + dev 24/12 | `Administracao_CST_IS` com **5** linhas e `Administracao_ClassTrib_IS` com **39**, cada classificação ligada a um CST existente | 5 CSTs e 39 classificações, com a distribuição 000→7, 200→15, 400→2, 410→11 e 550→4 — a mesma que eu havia contado pela tela, varrendo a lupa um CST por vez. Nenhuma classificação órfã e nenhum CST sem classificação (as duas contagens do M1.4 em 0): o buraco do CST 220 do IBS/CBS (CONF-02) não se repetiu no IS | P38 (testador, M1.1, M1.2 e M1.4) | — | CONFORME |
| CEN-74 | Todo `cClassTribIS` começa pelos três dígitos do seu CST de IS (`manual`, M1) | Sem fonte — o card escreve a RN-02 só para IBS/CBS; o comentário de 17/11 diz que a tabela de IS é "no mesmo padrão" (hipótese) | a consulta volta **vazia**, como a de IBS/CBS | a consulta voltou **vazia**: todo `cClassTribIS` começa pelos três dígitos do seu CST de IS. A hipótese do comentário de 17/11 ("no mesmo padrão") se confirma na carga oficial | P38 (testador, M1.3) | — | CONFORME |
| CEN-75 | O modal da lupa do "CST do IS" lista os **5** CSTs, com Código, Descrição e filtro | Card (RF-21, RF-04 como padrão do componente) + dev 24/12 | o modal "Resultado da Pesquisa" abre com os 5 códigos e o campo de filtro reduz a lista | o modal "Resultado da Pesquisa" abre com as colunas "CST", "Descrição" e "Selecionar" e os **5** CSTs de IS: 000 "Tributação integral", 200 "Alíquota reduzida", 400 "Isenção", 410 "Imunidade e não incidência" e 550 "Suspensão". Sem campo de filtro e sem o rodapé "Mostrando…" que o modal do CST do IBS/CBS tem — aceito pelo testador em 2026-12-28 (CONF-08) | P02 + P07 | — | ACEITO (CONF-08) |
| CEN-76 | O campo do "CST do IS" também aceita o código digitado | dev 24/12 ("Também aceita digitar o código") | digitar o código preenche o campo e dispara a cascata, sem precisar da lupa | digitado "000" tecla por tecla e saído com Tab, o campo resolveu para "000 - Tributação integral" e a cascata carregou as 7 classificações, sem precisar da lupa | página | — | CONFORME |
| CEN-77 | CST do IS **000**: a "Classificação Tributária do IS" lista **7** códigos | dev 24/12 (passo 2: "a classificação deve listar 7 códigos") | 7 opções, todas do CST 000 | CST do IS "000 - Tributação integral" → **7** classificações, de "000001 - Primeiro fornecimento de bem" a "000007 - Importação de bem material". Exatamente o que o dev previu no passo 2 | página | — | CONFORME |
| CEN-78 | Trocar para o CST do IS **200**: a classificação é limpa e passa a listar **15** | dev 24/12 (passo 3) + Card (RF-21, reset ao trocar o CST) | o campo volta a vazio e a lista traz 15 opções do 200 | com "000001" escolhida, trocar para o CST 200 devolveu o campo a "Selecione..." e trocou a lista por **15** códigos, de "200001" a "200015". O reset e a contagem batem com o passo 3 do dev | página | — | CONFORME |
| CEN-79 | "Salvar" com "Tributa IS" marcado e **sem a classificação do IS** (grava? não) | dev 24/12 (passo 4) + Card (RF-21) | bloqueio com aviso de campo obrigatório; nada gravado | com o "Tributa IS" marcado, o CST do IS preenchido e a classificação em branco, o "Salvar" barrou com o toastr **"O preenchimento do campo "Classificação Tributária do IS" é obrigatório."** e nada foi gravado — a tela continuou no formulário | P03 | — | CONFORME |
| CEN-80 | Varredura dos 5 CSTs de IS: cada um lista só as suas classificações, somando 39 | Card (RF-21: cascata dependente) + dev 24/12 | a soma das listas dos 5 CSTs é 39, sem código de outro CST em nenhuma | varredura dos 5 CSTs de IS, um a um: 000 → 7, 200 → 15, 400 → 2, 410 → 11, 550 → 4. **Soma 39**, o número que o dev declarou, e nenhuma lista traz código de outro CST — todo código começa pelos três dígitos do seu CST | página | — | CONFORME |
| CEN-81 | Os três campos de "unidade tributável" (IBS, CBS e IS) viraram lista fechada (r1 FAL-02) | Card (RF-22) + checklist c02a da r1 | os três são `<select>` com `UN`, `KG`, `L`, `M³` e `MWh` | **corrigido só no IS.** A "Unidade tributável IS" virou `<select>` com as cinco unidades, mas os campos de IBS e CBS continuam `<input type="text" maxlength="6">` com o placeholder "Ex.: LT, KG" — o item **c02a** do checklist pedia os três. O RF-22 só escreve o select para o IS, então isto é pergunta, não falha: ver CONF-09 nas **duas** telas, e o campo aceita qualquer texto ("XXZZ" foi digitado e guardado). O RF-22 do card escreve o select só para o bloco de IS: sem fonte no card, virou CONF-09, aceita pelo testador em 2026-12-28 | P06, P22 | — | ACEITO (CONF-09) |
| CEN-82 | "Tributa IS" desabilitado no ambiente sem a tabela oficial, com aviso | dev 24/12 ("Se o ambiente não tiver a tabela, o 'Tributa IS' fica desabilitado, com aviso") | o checkbox nasce desabilitado, com o motivo escrito na tela | não verificável nesta homologação. O dev carregou as tabelas oficiais em 24/12, então o ambiente **tem** a tabela e o checkbox aparece habilitado — o estado "sem a tabela" não existe mais aqui. Provar que o instrumento mede exigiria um ambiente sem a carga, que o QA não tem |  | — | NÃO VERIFICADO |
| CEN-83 | Os **sete** campos de ad rem nascem "0,0000", inclusive ao trocar o tipo de operação monofásica (r1 OBS-02) | dev 24/12 (Observação 05) | os sete em "0,0000", nas quatro opções de tipo monofásico | **corrigido**: com o CST 620 e os painéis monofásicos abertos, os **sete** campos de ad rem nascem "0,0000" — `adRemPadraoIBS`, `adRemIBSReten`, `adRemIBSRest`, `adRemPadraoCBS`, `adRemCBSReten`, `adRemCBSRest` e `adRemIS`. Os três do IBS, que na r1 nasciam "0,00", agora acompanham os demais | P06 + página | — | CONFORME |
### A aba na tela .NET Core (RN-09) — novo nesta rodada

Tela **nova**: aqui valem os padrões das telas novas e a `qa-responsividade`, que não se aplicavam à legada.

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-84 | .NET Core: checkbox "Nova Reforma Tributária" na aba "INFORMAÇÕES GERAIS", desmarcado | Card (RF-01) | o checkbox aparece junto de "Ativo" e "Gerar Financeiro", desmarcado | está lá. Em "INFORMAÇÕES GERAIS", `#ci-reforma-tributaria` aparece na mesma linha de "Ativo" e "Gerar Financeiro" e nasce **desmarcado** (os outros dois nascem marcados) | P20 | — | CONFORME |
| CEN-85 | .NET Core: marcar exibe a aba "IBS / CBS / IS" e desmarcar oculta, com "ICMS" e "IPI / PIS / COFINS" sempre visíveis | Card (CA-01, CA-02, RF-02) | a aba aparece e some pelo checkbox; as outras três seguem acessíveis nos dois estados | aparece e some. Com o checkbox desmarcado a tela mostra três abas — "INFORMAÇÕES GERAIS", "ICMS", "IPI / PIS / COFINS"; marcado, surge a quarta, "IBS / CBS / IS", e as outras três seguem acessíveis. Desmarcar (CEN-100) a retira de novo | P20, P21 | — | CONFORME |
| CEN-86 | .NET Core: topo da aba com CFOP, natureza da operação e unidade de negócio, só leitura | Card (RF-03) | os três exibidos e não editáveis | os três só leitura. "CFOP", "Natureza da Operação" e "Unidade de Negócio" têm `readonly` e se preenchem sozinhos a partir da aba "INFORMAÇÕES GERAIS": digitado o CFOP 5401 e a natureza "QA 2674 R2 NET" lá, a aba passou a exibir "5401 - Venda de produção do estabelecimento…", "QA 2674 R2 NET" e "L A MASO ME" | P21 | — | CONFORME |
| CEN-87 | .NET Core: "CST IBS/CBS" com lupa e modal de pesquisa com os **18** CSTs | Card (RF-04, RF-18) | o modal abre com Código, Descrição e filtro, e lista 18 | o modal abre com os 18. A lupa (`a.uk-form-icon` → `abrirLookupCstIbsCbs()`) abre **"SELECIONE O CST IBS/CBS"**, com as colunas "CÓDIGO" e "DESCRIÇÃO", campo "Filtrar..." e as 18 linhas numa página só. Digitar "Isenção" no filtro reduziu para uma linha, "400 Isenção". Aqui o modal tem filtro — ao contrário do da legada (CONF-08) | P23 | — | CONFORME |
| CEN-88 | .NET Core: "Classificação Tributária" nasce desabilitada com "Selecione o CST antes" e lista só os do CST escolhido | Card (RF-05, RN-02) | o texto literal no campo desabilitado; escolhido o CST, só os `cClassTrib` dele | nasce desabilitada com o texto exato **"Selecione o CST antes"**. Escolhido o CST "200", o select habilita com **56** classificações e **todas** começam por "200" (varri os 56 valores, nenhum fora do CST). O bloco de IS repete o padrão: "Selecione o CST do IS antes" | P23, P24 | — | CONFORME |
| CEN-89 | .NET Core: trocar o CST limpa a classificação já escolhida | Card (CA-03, RF-06) | o campo volta a vazio e a lista troca | limpa. Com a classificação em "200001", troquei o CST para "010": o select voltou a vazio e passou a listar só as 2 classificações do 010. Repetido em cada um dos 11 CSTs da varredura do CEN-92, sempre limpou | P24 | — | CONFORME |
| CEN-90 | .NET Core: três linhas (IBS Estadual, IBS Municipal, CBS) com alíquota **digitável** e alíquota efetiva em tempo real | Card (CA-04, RF-07, RF-08) | alíquota 0,10 com 50% de redução exibe 0,05 de alíquota efetiva, sem recarregar a página | calcula na hora. Alíquota "0,10" com "50,00" de redução no IBS Estadual exibiu alíquota efetiva **"0,0500%"**, sem recarregar a página. As três linhas estão lá: "IBS Estadual", "IBS Municipal" e "CBS", cada uma com alíquota, % redução, % diferimento e alíquota efetiva | P24 | — | CONFORME |
| CEN-91 | .NET Core: "carga efetiva total" abaixo das três linhas | Card (RF-09) | a soma das três alíquotas efetivas, recalculada ao digitar | soma e recalcula. Com 0,10 (50% de redução), 4,56 e 7,89, as efetivas ficaram "0,0500%", "4,5600%" e "7,8900%" e a "Carga efetiva total (IBS + CBS)" marcou **"12,5000%"** — a soma exata, refeita a cada digitação | P24 | — | CONFORME |
| CEN-92 | .NET Core: habilitação condicional por CST — redução (200, 222, 515), diferimento (510, 515), desoneração (400, 410, 550, 830) e monofasia só no 620 | Card (RF-10, RF-11, RF-13, RN-06) + decisão do testador na r1 (CONF-03) | o mesmo comportamento medido na legada, CST a CST | o mesmo comportamento da legada, CST a CST. Varri os 11: redução editável só em **200, 222 e 515**; diferimento só em **510 e 515**; nos de desoneração — **400, 410, 550 e 830** — alíquota, redução e diferimento ficam todos bloqueados e a carga vai a "0,0000%"; monofasia ("Tipo de Operação") só no **620**. O CST 011 não habilita redução, como na legada | P24 | — | CONFORME |
| CEN-93 | .NET Core: bloco "Crédito Presumido" com código por lupa e "% do crédito", em IBS e CBS | Card (RF-12) | os dois campos nos dois painéis, com a lupa filtrando pelo tributo | os dois blocos, com a lupa filtrando por tributo. "SELECIONE O CRÉDITO PRESUMIDO IBS" traz 10 códigos (1, 2, 3, 4, 7, 8, 10, 11, 12, 13) e "SELECIONE O CRÉDITO PRESUMIDO CBS" traz 11 (1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13) — a mesma separação medida na legada. Cada painel tem "Código Crédito Presumido" e "% Crédito" | P22 | — | CONFORME |
| CEN-94 | .NET Core: bloco de IS completo, com o aviso de 2027 literal | Card (CA-14, CA-17, RF-20 a RF-23) | checkbox desmarcado, bloco com CST (lupa), classificação, ad valorem, ad rem, unidade em lista fechada e o aviso "O Imposto Seletivo entra em vigor em 2027. Os campos são cadastrados agora e ainda não são enviados na nota." | o bloco está completo e o aviso é literal: **"O Imposto Seletivo entra em vigor em 2027. Os campos são cadastrados agora e ainda não são enviados na nota."** O checkbox "Tributa Imposto Seletivo (IS)" nasce desmarcado; marcado, abre "CST do IS *" (texto com lupa), "Classificação Tributária do IS *" (select, desabilitado, "Selecione o CST do IS antes"), "Alíquota IS (%)" ("0,00"), "Ad rem IS (R$)" ("0,0000") e "Unidade Tributável IS" — **select** com "Selecione...", UN, KG, L, M³ e MWh. As três falhas da r1 estão corrigidas também aqui | P22 | — | CONFORME |
| CEN-95 | .NET Core: gravar uma configuração com reforma e reabrir campo a campo (grava) | Card (CA-07, CA-13, CT-01, RF-14) | aviso de sucesso e, reaberto, todos os campos como digitados | grava e relê inteiro. Salvo com "SUCESSO — Configuração de imposto cadastrada com sucesso.", criou o registro **799** (CFOP 5401, natureza "QA 2674 R2 NET", unidade L A MASO ME). Reaberto em "Editar", voltaram todos: CST "620", classificação "620001", "Tipo de Operação" monofásica nos dois painéis, ad rem de IBS e CBS, unidades tributáveis, e o bloco de IS com CST "000", classificação "000001", alíquota "3,50", ad rem e unidade "KG" | P25, P26, P28 | — | CONFORME |
| CEN-96 | .NET Core: ad rem "1.234,5678" em IBS, CBS e IS, gravado e relido (grava) | Card (CA-16, CT-12, RN-11) | os três voltam íntegros, sem truncar em 100 nem perder casas | os três voltam íntegros. Digitado "1234,5678" em "Ad rem IBS", "Ad rem CBS" e "Ad rem IS", salvo e reaberto, os três leram **"1234,5678"** — quatro casas decimais preservadas, sem truncar em 100. Os campos de ad rem de IBS e CBS só aparecem com o CST 620 e um "Tipo de Operação" monofásica escolhido; o do IS está sempre visível no bloco **Confirmado no banco** (M3.1): `AdRemIS = 1234.5678` gravado com as quatro casas, e o M2.3 mostra que não existe nenhum *check* de teto nas colunas de ad rem (ver CEN-65) | P25, P28, M3.1 (testador) | — | CONFORME |
| CEN-97 | .NET Core: obrigatórios da aba barram o "Salvar" (grava? não) | Card (CT-06, RF-04, RF-05) | bloqueio com aviso de campo obrigatório, no padrão da tela nova; nada gravado | barra com as duas mensagens juntas. Apagado o texto do "CST IBS/CBS", o campo limpa de verdade (não há atributo guardando o valor, ao contrário da legada — ver FAL/CONF do Achado 3) e a classificação volta a desabilitada. "SALVAR" respondeu **"ATENÇÃO — O preenchimento do campo “CST IBS/CBS” é obrigatório. O preenchimento do campo “Classificação Tributária” é obrigatório."**, marcou os dois campos com a borda de erro (`uk-form-danger`) e não gravou | P29 | — | CONFORME |
| CEN-98 | .NET Core: a linha do grid de uma configuração com reforma expande com "Código Situação Tributária" e "Classificação Tributária" | Card (CA-09, RF-16) + Testador | as duas colunas **junto com** ICMS/IPI/PIS/COFINS; as demais linhas seguem como antes | expande no formato novo. Com as duas configurações de reforma na listagem, cada linha abre com "CÓDIGO SITUAÇÃO TRIBUTÁRIA \| CLASSIFICAÇÃO TRIBUTÁRIA": o 797 com "200 \| 200001" e o 799 com "620 \| 620001". As duas telas leem o mesmo banco — o 797, criado na legada, aparece aqui | P27, P36 | — | FALHA (FAL-05) |
| CEN-99 | .NET Core: modo "Visualizar" abre a aba com **todos** os campos bloqueados | Card (CA-10, RF-17) | nada editável na aba, inclusive lupas e o checkbox de IS | nada editável. O modal "VISUALIZAR CONFIGURAÇÃO DE IMPOSTO" envolve os campos num `<fieldset disabled>`: dos **34 campos da aba, os 34 estão travados** — conferido um a um pelo navegador, que recusa o clique ("element is not enabled") no CST, nas alíquotas, nos ad rem, no checkbox "Tributa Imposto Seletivo (IS)" e no select da unidade do IS. As lupas somem (nenhuma no modal) e o único botão é "FECHAR", sem "SALVAR" | P30 | — | CONFORME |
| CEN-100 | .NET Core: desmarcar "Nova Reforma Tributária" e salvar (grava) | Card (CA-08, CT-05) + decisão do testador na r1 (CONF-06) | salva, a aba some e a flag vai a 0; o registro de reforma é mantido, como aceito na r1 | salva e a aba some. Desmarcado o checkbox no 799, a aba "IBS / CBS / IS" saiu na hora e "SALVAR" respondeu **"SUCESSO — Configuração de imposto atualizada com sucesso."**; a linha do grid voltou a expandir com "ICMS \| IPI \| PIS \| COFINS" e os valores "99 \| 98 \| 98". Como na legada, o registro de reforma **é mantido**: remarcando o checkbox, voltaram CST "620", classificação "620001", ad rem "1234,5678" e o bloco de IS inteiro — o comportamento aceito na r1 CONF-06 | P27 | — | ACEITO (CONF-06) |
| CEN-101 | .NET Core: configuração **sem** reforma continua salvando como antes (grava) | Card (CA-12, CT-08) | comportamento idêntico ao de hoje; nenhum registro criado na tabela de reforma | idêntico ao de hoje. A configuração 140 (CFOP 1102 "Compra para comercialização", sem reforma) abre com três abas — "INFORMAÇÕES GERAIS", "ICMS" e "IPI / PIS / COFINS" —, o checkbox da reforma desmarcado e sem a aba nova; "SALVAR" respondeu "SUCESSO — Configuração de imposto atualizada com sucesso.", sem erro. Salvo sem alterar valor nenhum; a parte "nenhum registro criado na tabela de reforma" fica para a consulta M4.1 | P34 | — | CONFORME |
| CEN-102 | .NET Core: excluir a configuração de reforma criada no teste (grava) | Card (CT-07, RN-07) | confirmação, exclusão sem erro de FK e a linha de reforma cai pelo cascade | exclui sem erro. Com o 799 de volta com a reforma marcada e gravada, "Excluir" abriu a confirmação **"Deseja realmente excluir esta configuração de imposto?"** com os botões "CANCELAR" e "EXCLUIR"; confirmado, veio **"SUCESSO — Configuração de imposto excluída com sucesso."**, sem erro de chave estrangeira, e a listagem passou de 2 para "Total: 1 registro(s)" — restando só o 797. A ausência de linha órfã na tabela de reforma fica para a consulta M4.2 | P32, P33 | — | CONFORME |
| CEN-103 | .NET Core: transversal das telas novas na tela de Configuração de Impostos | Padrão (decisões do time: filtros sempre visíveis, "Total: N registro(s)", paginação, moeda numa linha, sair sem salvar) | a tela segue os padrões já decididos para as telas novas | segue os padrões. Filtros sempre visíveis, sem botão de expandir ("Unidade de Negócio", "CFOP", "Natureza de Operação" e "Situação"); rodapé **"Total: 30 registro(s)"** no formato decidido; paginação de 10 por página ("1 2 3"); colunas "CFOP", "NATUREZA DE OPERAÇÃO", "SITUAÇÃO" e "AÇÕES"; e sair sem salvar fecha direto, sem a confirmação da legada — que é justamente o que o padrão manda ("Sair sem salvar não precisa da confirmação da legado", T12 do transversal). Os avisos usam o formato "SUCESSO / ATENÇÃO" com um texto por linha | P19, P35 | — | CONFORME |
### Regressão fiscal (CT-09, CT-13, RN-08, RN-10) — ampliada pelo cálculo da nota entregue em 24/12

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-72 | Emitir e transmitir uma NF-e com o CFOP da configuração de reforma, com IS cadastrado (`manual`, M7 — transmite à SEFAZ) | Card (CT-13, RN-10) + dev 24/12 ("O Imposto Seletivo continua sendo só cadastro: ainda não vai para o XML nem para o DANFE") | XML **sem** o grupo de IS | bate. O XML da NF-e 22.175 **não tem grupo de Imposto Seletivo**: nenhum `IS` no imposto do item e nenhum `ISTot` nos totais, embora a configuração 309 tenha o IS cadastrado (3,50%, ad rem 1234,5678, KG). No DANFE, "VALOR DO IMPOSTO SELETIVO" sai em branco | P53 e `anexos-testador/M8.1-xml-envio-nf22175-cfop5101.xml` (testador, M8.1) | NÃO VERIFICADO | CONFORME |
| CEN-117 | O **DANFE** da nota do CEN-104 bate com o XML (`manual`, M8) | dev 29/12 ("Conferir se XML, DANFE e contas a receber batem com esse total") | DANFE com IBS R$ 0,10, CBS R$ 0,90 e total R$ 101,00 | bate. DANFE da NF-e **22.175**, série 1, FRAN PLUS, "VENDA DE PRODUÇÃO", CFOP 5101, autorizada (protocolo 135260011977825, 29/12/2026 16:09:47): no quadro "TOTAL DO IBS / CBS / IS", **"VALOR DA CBS" 0,90**, **"VALOR DO IBS UF" 0,10**, "VALOR DO IBS MUNICÍPIO" 0,00 e "VALOR DO IMPOSTO SELETIVO" em branco; "VALOR TOTAL DOS PRODUTOS" 100,00, frete, seguro, desconto e outras despesas 0,00, e **"VALOR TOTAL DA NOTA" 101,00**. No item: base "IBS/CBS 100,00", alíquotas "CBS 0,90%", "IBS UF 0,10%", "IBS MUN 0,00%" e "[cClassTrib 000001]" — as da configuração 309 | P53 (testador, M8.1) | — | CONFORME |
| CEN-118 | O **contas a receber** da nota do CEN-104 bate com o total (`manual`, M8) | dev 29/12 (idem) | título (ou soma das parcelas) de R$ 101,00 | bate. Em Financeiro > Contas a Receber, o título da NF-e 22.175 — documento **"22175/A"**, FRANPLUS, cliente "FRANCA PLUS COMERCIO DE COSMETICOS LTDA", emissão 29/12/2026, vencimento 10/01/2027, situação "PENDENTES" — tem **valor 101,00**, e o "Total" da busca é **"R$ 101,00"**. É o mesmo valor da duplicata do DANFE e do `vNFTot`/`vPag` do XML | P54 (testador, M8.2) e P53 | — | CONFORME |
| CEN-119 | Nota que **já tem contas a receber**, com CFOP marcado: a transmissão é bloqueada com aviso (`manual`, M8) | dev 29/12 ("Se a nota já tiver contas a receber e o CFOP estiver marcado, a transmissão é bloqueada com aviso") | "Transmitir" barra com um aviso na tela e a nota não vai à SEFAZ (o texto do aviso o dev não deu: lê-se no print) | não verificável: segundo o testador (30/12), a nota só gera o contas a receber **depois** de transmitida, então não existe nota com CFOP marcado que chegue ao "Transmitir" já com contas a receber. A trava protege um estado que o fluxo da tela não produz — pergunta ao dev na OBS-02 |  | — | NÃO VERIFICADO |
| CEN-104 | NF-e em **2026**, FRAN PLUS, CFOP **5101 marcado** (configuração 309: IBS estadual 0,10, municipal 0,00, CBS 0,90), um produto de R$ 100,00 sem outros valores: o XML traz o IBS/CBS e o soma ao total (`manual`, M8 — transmite à SEFAZ). **Esperado reescrito em 29/12, antes de executar** | dev 29/12 ("Em 2026, um produto de R$ 100,00 … deve ter IBS de R$ 0,10, CBS de R$ 0,90 e total de R$ 101,00") — substitui o dev 24/12 e a RN-08 do card | nota autorizada; no XML, IBS R$ 0,10, CBS R$ 0,90 e total da nota R$ 101,00 | bate. XML de envio da NF-e **22.175** (FRAN PLUS, `CRT` 1, CFOP 5101, `dhEmi` 2026-12-29). No item, o grupo `IBSCBS` traz `CST` 000, `cClassTrib` 000001, `vBC` 100.00, `pIBSUF` 0.1000 / `vIBSUF` **0.10**, `pIBSMun` 0.0000 / `vIBSMun` 0.00, `vIBS` 0.10 e `pCBS` 0.9000 / `vCBS` **0.90**. Nos totais, o `IBSCBSTot` repete 100.00 / 0.10 / 0.90, e o **`vNFTot` — o total da nota com IBS/CBS/IS — é 101.00**, igual ao `vPag` 101.00. O `vNF` (`ICMSTot`) segue **100.00**: o R$ 1,00 entra no campo de total com IBS/CBS, não no `vNF`. O DANFE (CEN-117) imprime os 101,00 como "VALOR TOTAL DA NOTA" | P53 e `anexos-testador/M8.1-xml-envio-nf22175-cfop5101.xml` (testador, M8.1) | — | CONFORME |
| CEN-105 | NF-e em **2026**, FRAN PLUS, com um CFOP **não marcado** (a segunda configuração 5101, "VENDA DE PRODUÇÃO P/ NÃO CONTRIBUINTE", sem reforma): sai sem IBS/CBS (`manual`, M8). **Esperado reescrito em 29/12, antes de executar** | dev 29/12 ("CFOP não marcado: a nota sai sem IBS/CBS, no XML e no DANFE. Não existe mais alíquota fixa") | nota autorizada, XML sem o grupo de IBS/CBS, os campos de IBS/CBS em branco no DANFE e total R$ 100,00 | bate. O testador fez com outra massa: em vez da segunda configuração 5101, **desmarcou "Nova Reforma Tributária" na própria 309** (CFOP 5101, "VENDA DE PRODUÇÃO", FRAN PLUS) e emitiu a NF-e **22.176** com três produtos (29,19 + 31,80 + 18,65 = R$ 79,64). A condição do cenário é a mesma — CFOP não marcado na hora da emissão — e o teste ganha um controle melhor: mesma configuração, mesmo cliente, só a marcação muda. Nota autorizada (protocolo 135260011993631, 30/12/2026 09:26:41). No XML de envio (`CRT` 1, CFOP 5101, `dhEmi` 2026-12-30) **não há grupo `IBSCBS` em nenhum item, nem `IBSCBSTot` nem `vNFTot`** nos totais; `vProd` 79.64, `vNF` **79.64** e `vPag` 79.64. No DANFE, o quadro "TOTAL DO IBS / CBS / IS" sai todo em branco, os itens trazem só os rótulos de IBS/CBS sem valor, e "VALOR TOTAL DA NOTA" e a duplicata 001 são **79,64** — o total é o dos produtos, sem acréscimo. O esperado dizia R$ 100,00 porque supunha um produto de R$ 100,00; o que ele mede é total = produtos | P55, P56 e `anexos-testador/M8.3-xml-envio-nf22176-cfop5101-sem-reforma.xml` (testador, M8.3) | — | CONFORME |
| CEN-106 | O CST **620** não sai no grupo comum do IBS/CBS, em qualquer data (`manual`, M7) | dev 24/12 ("O CST 620 deixou de sair no grupo comum do IBS/CBS, em qualquer data. O grupo monofásico ainda não é gerado") | o XML não traz o grupo comum de IBS/CBS para o item com CST 620, e também não traz o monofásico | não verificável: desde a entrega de 29/12 as duas telas barram o "Salvar" com o CST 620 (medido nos CEN-109 e CEN-111), e a base não tem nenhuma configuração com ele (a 799, a única, foi excluída no CEN-102). Sem configuração com o 620, não há nota com o 620 |  | — | NÃO VERIFICADO |
| CEN-107 | A base de cálculo passou a considerar frete, seguro, outras despesas e desconto, e a retirar ICMS, PIS e COFINS (`manual`, M7) | dev 24/12 — que escreve "Essa regra ainda depende de confirmação do fiscal" (sem fonte fechada) | a base do IBS/CBS no XML reflete a fórmula nova (hipótese — sem o aval do fiscal, divergência é pergunta) | não verificado: a única nota com IBS/CBS da rodada (NF-e 22.175, M8.1) tinha frete, seguro, outras despesas e desconto em 0,00, e por ser do Simples Nacional não destaca ICMS, PIS nem COFINS — o `vBC` 100.00 igual ao `vProd` é o que a regra nova e a antiga dariam. Falta uma nota com CFOP marcado e esses valores preenchidos, de preferência de um emitente do regime normal |  | — | NÃO VERIFICADO |
### Bloqueio de CSTs na tela (entrega de 29/12) — novo nesta rodada

Regra entregue em 29/12: "CSTs 515, 620, 800, 810 e 811: a tela avisa e não deixa salvar, porque a NF-e ainda não é
gerada com eles". O dev não deu o texto do aviso: o esperado é o bloqueio, e o texto se lê na tela.

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-109 | Legada: "Salvar" o 797 com o CST **620** (grava? não — deve barrar) | dev 29/12 | aviso na tela e nada gravado; reaberto, o 797 segue com o CST 200 | barrou. No 797, CST "620 - Tributação monofásica" com a classificação "620001": a escolha só avisa "CST 620 encontrado!" e abre o "Tipo de operação monofásica"; o "Salvar" devolveu o toastr vermelho **"O CST 620 ainda não pode ser usado: o sistema não gera a nota fiscal com ele. Escolha outro CST."**, o formulário seguiu aberto e **nenhuma requisição saiu** (observador de rede instalado antes do clique). A trava é do navegador: `ReformaTributaria.validar()` confere a lista `CSTS_SEM_EMISSAO` antes de enviar | P46 + página | — | CONFORME |
| CEN-110 | Legada: a mesma trava nos CSTs **515, 800, 810 e 811**, um por vez (grava? não) | dev 29/12 | os quatro barram com aviso; nada gravado | os quatro barram com o mesmo texto, trocando só o número: **"O CST 515 / 800 / 810 / 811 ainda não pode ser usado: o sistema não gera a nota fiscal com ele. Escolha outro CST."**, cada um com uma classificação escolhida (515001, 800001, 810001, 811001). Nenhum envio do "Salvar" — a única requisição na janela foi a telemetria do Application Insights | página | — | CONFORME |
| CEN-111 | .NET Core: "SALVAR" com o CST **620** (grava? não) | dev 29/12 ("no legado e no .NET Core") | faixa "ATENÇÃO" com o aviso e nada gravado | barrou. No registro novo "QA 2674 R2 NET2", CST "620" com a classificação "620001": "SALVAR" respondeu a faixa **"ATENÇÃO — O CST 620 ainda não pode ser usado: o sistema não gera a nota fiscal com ele. Escolha outro CST."**, o modal seguiu aberto e nenhuma requisição saiu | P49 + página | — | CONFORME |
| CEN-112 | .NET Core: a mesma trava nos CSTs **515, 800, 810 e 811** (grava? não) | dev 29/12 | os quatro barram com aviso; nada gravado | os quatro barram com a mesma faixa "ATENÇÃO" e o mesmo texto da legada, trocando o número (515, 800, 810, 811); nenhuma requisição | página | — | CONFORME |
| CEN-113 | Os vizinhos da lista continuam salvando: **510** (vizinho do 515) e **830** (vizinho do 800/810/811) no 797, na legada, e depois volta ao 200 (grava) | Modelo (cadastro: a regra nova não pode barrar o que não está nela) + dev 29/12 (a lista é fechada em cinco) | os três salvam com "Configuração de Imposto editada com sucesso!" e, reaberto, o CST é o salvo | salvam. No 797, saindo do 811 barrado, o **510** (classificação 510001) respondeu "Configuração de Imposto editada com sucesso!" e, reaberto, voltou "510 - Diferimento"; o **830** (830001) também salvou e voltou "830 - Exclusão de base de cálculo", com carga "0,0000%". Depois o 797 foi devolvido ao estado da massa — CST 200/200001, alíquotas 1,23 / 4,56 / 7,89, redução estadual 50,00, carga "13,0650%", bloco de IS intacto (3,50 / 1234,5678 / KG) — salvo e relido campo a campo | P47 + página | — | CONFORME |
| CEN-114 | Trocar de um CST barrado para um permitido destrava o "Salvar", sem recarregar a tela (grava) | Modelo (cadastro: a tela não pode deixar o usuário num estado de que ele não consegue sair salvando) | escolhido o 620 e barrado, trocar para o 000 e salvar grava normalmente | destrava sem recarregar, nas duas telas: na legada, do 811 barrado para o 510 e salvo (CEN-113); na .NET Core, do 811 barrado para o 000 e "SALVAR" respondeu "SUCESSO — Configuração de imposto cadastrada com sucesso." | P47, P50 | — | CONFORME |
| CEN-115 | .NET Core: cadastro novo com reforma e CST permitido grava e relê inteiro — refaz o CEN-95, que tinha gravado com o 620 (grava; o registro "QA 2674 R2 NET2" é excluído no fim) | Card (CA-07, CA-13, CT-01) | "SUCESSO — Configuração de imposto cadastrada com sucesso." e, reaberto, todos os campos como digitados | grava e relê. Cadastro novo na .NET Core — CFOP 5401, natureza "QA 2674 R2 NET2", obrigatórios antigos 99 / 999 / 98 / 98, reforma marcada, CST 000/000001, alíquota IBS estadual 0,10 e CBS 0,90 —, gravado como o registro **801**. Reaberto em "Editar": CFOP "5401", natureza "QA 2674 R2 NET2", reforma marcada, CST "000", classificação "000001", alíquotas "0,10" / "0,00" / "0,90", efetivas "0,1000%" e "0,9000%", carga "1,0000%". Excluído no fim: "Deseja realmente excluir esta configuração de imposto?" → "EXCLUIR" → "SUCESSO — Configuração de imposto excluída com sucesso.", e a listagem voltou a ter só o 797 | P50, P52 | — | CONFORME |
| CEN-116 | O que o bloqueio faz com o que o card manda cadastrar no 620 e no 515: monofasia (RF-13, CA-06, CT-04) e os ad rem de IBS e CBS acima de R$ 100,00 (CA-16, CT-12), que **só aparecem com o 620** | Card (RF-13, CA-06, CT-04, CA-16, CT-12) × dev 29/12 | **hipótese**: a tela ainda abre os campos ao escolher o 620, mas não há como gravá-los — o card e o dev se contradizem, e o desfecho é pergunta (CONF), não falha | a hipótese se confirmou. Nas duas telas, escolher o 620 **ainda abre** a monofasia — na legada, os dois "Tipo de operação monofásica" habilitados; na .NET Core, o bloco "TRIBUTAÇÃO MONOFÁSICA (CST 620)" com "Tipo de Operação" e "Unidade Tributável (uTrib)" —, mas o "Salvar" barra o 620. Logo: a monofasia (RF-13, CA-06, CT-04) e os ad rem de IBS e CBS (CA-16, CT-12), que só existem com o 620, **não podem mais ser gravados**; o 515 (redução **e** diferimento, RF-10) também não. O card manda cadastrar; o dev, em 29/12, travou. Aceito pelo testador em 2026-12-29 (CONF-10) | P46, P49 + página | — | ACEITO (CONF-10) |
| CEN-120 | Remedir no build de 29/12 os dois achados abertos da r2: FAL-04 (legada, CST apagado grava o antigo) e FAL-05 (o detalhe do grid sem ICMS/IPI/PIS/COFINS) | Reteste (a entrega pode ter mexido no vizinho) | os dois continuam como foram registrados — o dev não os conhecia | os dois continuam. **FAL-05**: na legada o 797 expande só com "Código Situação Tributária \| Classificação Tributária" e "200 \| 200001"; na .NET Core o 801 só com "CÓDIGO SITUAÇÃO TRIBUTÁRIA \| CLASSIFICAÇÃO TRIBUTÁRIA" e "000 \| 000001". **FAL-04**: no 797, apagado o texto do "CST", o campo ficou vazio, o `data-cst` seguiu "200", e o "Salvar" enviou `CstIBS=200` e confirmou "Configuração de Imposto editada com sucesso!". Vizinho medido: o mesmo gesto **não** fura a trava nova — com o 620 escolhido e o texto apagado, o "Salvar" barra o 620 (envio bloqueado no navegador, nada chegou ao servidor). A FAL-04, que também persiste, é do CEN-108 | P45, P51, P48 + página | — | FALHA (FAL-05) |
## Evidências

### P01 — A aba na legada, com o bloco de Imposto Seletivo corrigido

| Homolog |
|---|
| ![P01 A aba na legada, com o bloco de Imposto Seletivo corrigido](prints/P01-homolog-legado-bloco-is-corrigido.png) |

### P02 — O modal do "CST do IS" na legada, com os 5 códigos oficiais

| Homolog |
|---|
| ![P02 O modal do "CST do IS" na legada, com os 5 códigos oficiais](prints/P02-homolog-legado-modal-cst-is-5-codigos.png) |

### P03 — Legada: salvar o IS sem classificação é barrado

| Homolog |
|---|
| ![P03 Legada: salvar o IS sem classificação é barrado](prints/P03-homolog-legado-is-sem-classificacao-barrado.png) |

### P04 — Legada: a configuração com IS salva com sucesso (registro 797)

| Homolog |
|---|
| ![P04 Legada: a configuração com IS salva com sucesso (registro 797)](prints/P04-homolog-legado-is-salvo-com-sucesso.png) |

### P05 — Legada: o bloco de IS relido depois de salvar

| Homolog |
|---|
| ![P05 Legada: o bloco de IS relido depois de salvar](prints/P05-homolog-legado-is-relido-apos-salvar.png) |

### P06 — Legada: "Unidade Tributável" de IBS e CBS ainda é texto livre

| Homolog |
|---|
| ![P06 Legada: "Unidade Tributável" de IBS e CBS ainda é texto livre](prints/P06-homolog-legado-unidades-ibs-cbs-ainda-texto.png) |

### P07 — Legada: o modal do CST do IBS/CBS, com filtro

| Homolog |
|---|
| ![P07 Legada: o modal do CST do IBS/CBS, com filtro](prints/P07-homolog-legado-modal-cst-ibscbs-com-filtro.png) |

### P08 — Legada: o IS depois de desmarcar e remarcar "Tributa IS"

| Homolog |
|---|
| ![P08 Legada: o IS depois de desmarcar e remarcar "Tributa IS"](prints/P08-homolog-legado-is-apos-desmarcar-e-remarcar.png) |

### P09 — Legada: o modo "Visualizar" com a aba inteira bloqueada

| Homolog |
|---|
| ![P09 Legada: o modo "Visualizar" com a aba inteira bloqueada](prints/P09-homolog-legado-visualizar-aba-bloqueada.png) |

### P10 — Legada: a grid com linha de reforma e linha comum, expandidas

| Homolog |
|---|
| ![P10 Legada: a grid com linha de reforma e linha comum, expandidas](prints/P10-homolog-legado-grid-linhas-expandidas.png) |

### P11 — Legada: os obrigatórios antigos e os da aba nova barrando o "Salvar"

| Homolog |
|---|
| ![P11 Legada: os obrigatórios antigos e os da aba nova barrando o "Salvar"](prints/P11-homolog-legado-obrigatorios-reforma.png) |

### P12 — Legada: a reforma remarcada traz todos os valores de volta

| Homolog |
|---|
| ![P12 Legada: a reforma remarcada traz todos os valores de volta](prints/P12-homolog-legado-reforma-remarcada.png) |

### P13 — Legada: a configuração comum (CFOP 1102) sem a aba nova

| Homolog |
|---|
| ![P13 Legada: a configuração comum (CFOP 1102) sem a aba nova](prints/P13-homolog-legado-regressao-config-comum.png) |

### P14 — Legada: o campo "CST" do IBS/CBS com o texto apagado

| Homolog |
|---|
| ![P14 Legada: o campo "CST" do IBS/CBS com o texto apagado](prints/P14-homolog-legado-cst-ibs-apagado.png) |

### P15 — Legada: o "Salvar" aceita e confirma, mesmo com o CST apagado

| Homolog |
|---|
| ![P15 Legada: o "Salvar" aceita e confirma, mesmo com o CST apagado](prints/P15-homolog-legado-cst-ibs-apagado-salvou.png) |

### P16 — Legada: no campo gêmeo "CST do IS", o mesmo gesto barra

| Homolog |
|---|
| ![P16 Legada: no campo gêmeo "CST do IS", o mesmo gesto barra](prints/P16-homolog-legado-cst-is-apagado-barrou.png) |

### P17 — Legada: a confirmação de exclusão

| Homolog |
|---|
| ![P17 Legada: a confirmação de exclusão](prints/P17-homolog-legado-excluir-confirmacao.png) |

### P18 — Legada: a configuração de teste excluída

| Homolog |
|---|
| ![P18 Legada: a configuração de teste excluída](prints/P18-homolog-legado-excluido.png) |

### P19 — A tela .NET Core de Configurações de Impostos

| Homolog |
|---|
| ![P19 A tela .NET Core de Configurações de Impostos](prints/P19-homolog-netcore-grid-configuracao-impostos.png) |

### P20 — NET Core: o formulário novo, com o checkbox da reforma

| Homolog |
|---|
| ![P20 NET Core: o formulário novo, com o checkbox da reforma](prints/P20-homolog-netcore-form-novo.png) |

### P21 — NET Core: marcar a reforma faz surgir a aba "IBS / CBS / IS"

| Homolog |
|---|
| ![P21 NET Core: marcar a reforma faz surgir a aba "IBS / CBS / IS"](prints/P21-homolog-netcore-aba-apareceu.png) |

### P22 — NET Core: o bloco de Imposto Seletivo completo, com o aviso de 2027

| Homolog |
|---|
| ![P22 NET Core: o bloco de Imposto Seletivo completo, com o aviso de 2027](prints/P22-homolog-netcore-bloco-is.png) |

### P23 — NET Core: o modal "SELECIONE O CST IBS/CBS", com filtro e os 18 CSTs

| Homolog |
|---|
| ![P23 NET Core: o modal "SELECIONE O CST IBS/CBS", com filtro e os 18 CSTs](prints/P23-homolog-netcore-modal-cst.png) |

### P24 — NET Core: alíquota efetiva e carga efetiva total em tempo real

| Homolog |
|---|
| ![P24 NET Core: alíquota efetiva e carga efetiva total em tempo real](prints/P24-homolog-netcore-calculos.png) |

### P25 — NET Core: a aba preenchida antes de salvar

| Homolog |
|---|
| ![P25 NET Core: a aba preenchida antes de salvar](prints/P25-homolog-netcore-preenchido.png) |

### P26 — NET Core: gravado com sucesso (registro 799)

| Homolog |
|---|
| ![P26 NET Core: gravado com sucesso (registro 799)](prints/P26-homolog-netcore-salvou.png) |

### P27 — NET Core: a grid com as duas configurações de reforma expandidas

| Homolog |
|---|
| ![P27 NET Core: a grid com as duas configurações de reforma expandidas](prints/P27-homolog-netcore-grid-expandida.png) |

### P28 — NET Core: tudo relido depois de salvar, inclusive os três ad rem

| Homolog |
|---|
| ![P28 NET Core: tudo relido depois de salvar, inclusive os três ad rem](prints/P28-homolog-netcore-relido.png) |

### P29 — NET Core: os obrigatórios da aba barrando o "SALVAR"

| Homolog |
|---|
| ![P29 NET Core: os obrigatórios da aba barrando o "SALVAR"](prints/P29-homolog-netcore-obrigatorio.png) |

### P30 — NET Core: o modo "Visualizar", com os 34 campos travados

| Homolog |
|---|
| ![P30 NET Core: o modo "Visualizar", com os 34 campos travados](prints/P30-homolog-netcore-visualizar.png) |

### P32 — NET Core: a confirmação de exclusão

| Homolog |
|---|
| ![P32 NET Core: a confirmação de exclusão](prints/P32-homolog-netcore-excluir.png) |

### P33 — NET Core: a configuração de teste excluída

| Homolog |
|---|
| ![P33 NET Core: a configuração de teste excluída](prints/P33-homolog-netcore-excluido.png) |

### P34 — NET Core: a configuração comum (CFOP 1102) sem a aba nova

| Homolog |
|---|
| ![P34 NET Core: a configuração comum (CFOP 1102) sem a aba nova](prints/P34-homolog-netcore-sem-reforma.png) |

### P35 — NET Core: sair sem salvar fecha direto, como manda o padrão

| Homolog |
|---|
| ![P35 NET Core: sair sem salvar fecha direto, como manda o padrão](prints/P35-homolog-netcore-sair-sem-salvar.png) |

### P36 — NET Core: com a reforma marcada, as abas antigas do 797 seguem preenchidas

| Homolog |
|---|
| ![P36 NET Core: o 797 em "Visualizar" — CST do IPI 99, Enquadramento 999, CST do PIS 98 e CST do COFINS 98 continuam gravados](prints/P36-homolog-netcore-abas-antigas-preservadas.png) |

### P37 — NET Core: o CFOP do cabeçalho da aba cortado em 1920×1080

| Homolog |
|---|
| ![P37 NET Core: o campo "CFOP" da aba "IBS / CBS / IS" mostra só parte da descrição, sem reticências](prints/P37-homolog-netcore-cfop-cortado-1920.png) |

### P38 — Banco: a carga das tabelas oficiais de IS (M1.1 a M1.4)

| Homolog |
|---|
| ![P38 banco — CST_IS 5 e ClassTrib_IS 39; as de IBS/CBS iguais à r1 (18/170/13); a distribuição por CST; a consulta de consistência vazia; órfãs em 0](prints/P38-homolog-banco-carga-tabelas-is.png) |

### P39 — Banco: as colunas das duas tabelas de IS (M2.1)

| Homolog |
|---|
| ![P39 banco — Administracao_CST_IS (Id, CST varchar(5), Descricao) e Administracao_ClassTrib_IS (Id, IdCST, CodigoClassTrib varchar(10), Nome)](prints/P39-homolog-banco-colunas-tabelas-is.png) |

### P40 — Banco: integridade da tabela de reforma (M4.1 e M4.2)

| Homolog |
|---|
| ![P40 banco — o SELECT nº 4 do card voltou vazio; 0 linhas órfãs; e as três configurações de reforma vivas: 309, 797 e 400](prints/P40-homolog-banco-integridade-reforma.png) |

### P41 — Banco: o retrato dos Ids da carga de IS, antes de repetir o script (M5)

| Homolog |
|---|
| ![P41 banco — CST_IS com Ids 1 a 5 e 5 registros; ClassTrib_IS com Ids 1 a 39 e 39 registros](prints/P41-homolog-banco-ids-da-carga.png) |

### P42 — Banco: o SELECT nº 2 do card (RN-02) na tabela de IBS/CBS (M1.5)

| Homolog |
|---|
| ![P42 banco — a consulta de consistência entre cClassTrib e CST de IBS/CBS voltou sem nenhuma linha](prints/P42-homolog-banco-rn02-ibscbs.png) |

### P43 — Legada, FRAN PLUS: a configuração 309 com o Imposto Seletivo cadastrado, para o teste de NF-e

| Homolog |
|---|
| ![P43 legada — a 309 (CFOP 5101, "VENDA DE PRODUÇÃO") com CST 000, classificação 000001, "Tributa Imposto Seletivo (IS)" = Sim, CST do IS 000, classificação 000001, alíquota 3,50, ad rem 1234,5678 e unidade KG; carga efetiva total 1,0000%](prints/P43-homolog-legado-309-is-configurado.png) |

### P44 — Legada, FRAN PLUS: duas configurações do mesmo CFOP 5101, uma com reforma e outra sem

| Homolog |
|---|
| ![P44 legada — "VENDA DE PRODUÇÃO" (com reforma) expande só com "Código Situação Tributária / Classificação Tributária"; "VENDA DE PRODUÇÃO P/ NÃO CONTRIBUINTE" (sem reforma) expande com "ICMS / IPI / PIS / COFINS"](prints/P44-homolog-legado-franplus-5101-com-e-sem-reforma.png) |

### P45 — Legada, build de 29/12: o 797 ainda expande só com CST e classificação (FAL-05)

| Homolog |
|---|
| ![P45 legada — a linha do 797 expandida com "Código Situação Tributária \| Classificação Tributária" e "200 \| 200001", sem ICMS/IPI/PIS/COFINS](prints/P45-homolog-legado-grid-797-build-2912.png) |

### P46 — Legada: o "Salvar" com o CST 620 é barrado

| Homolog |
|---|
| ![P46 legada — 797 com CST "620 - Tributação monofásica" e o toastr "O CST 620 ainda não pode ser usado: o sistema não gera a nota fiscal com ele. Escolha outro CST."](prints/P46-homolog-legado-cst620-barrado.png) |

### P47 — Legada: o CST 510, vizinho da lista, salva

| Homolog |
|---|
| ![P47 legada — "Configuração de Imposto editada com sucesso!" com o 797 no CST 510](prints/P47-homolog-legado-cst510-salvo.png) |

### P48 — Legada: 620 escolhido e texto apagado — a trava segura (envio bloqueado no navegador)

| Homolog |
|---|
| ![P48 legada — campo CST vazio com o 620 guardado, e o "Salvar" barrando o 620; nada foi enviado ao servidor](prints/P48-homolog-legado-cst620-apagado-envio-bloqueado.png) |

### P49 — .NET Core: o "SALVAR" com o CST 620 é barrado, e o bloco monofásico continua na tela

| Homolog |
|---|
| ![P49 .NET Core — faixa "ATENÇÃO — O CST 620 ainda não pode ser usado…" e, abaixo, o bloco "TRIBUTAÇÃO MONOFÁSICA (CST 620)" aberto](prints/P49-homolog-netcore-cst620-barrado.png) |

### P50 — .NET Core: do 811 barrado para o 000, o cadastro grava

| Homolog |
|---|
| ![P50 .NET Core — "SUCESSO — Configuração de imposto cadastrada com sucesso." com o CST 000](prints/P50-homolog-netcore-cst000-salvo-depois-do-barrado.png) |

### P51 — .NET Core, build de 29/12: o 801 expande só com CST e classificação (FAL-05)

| Homolog |
|---|
| ![P51 .NET Core — a linha do 801 expandida com "CÓDIGO SITUAÇÃO TRIBUTÁRIA \| CLASSIFICAÇÃO TRIBUTÁRIA" e "000 \| 000001"](prints/P51-homolog-netcore-grid-801-build-2912.png) |

### P52 — .NET Core: o 801 relido em "Editar"

| Homolog |
|---|
| ![P52 .NET Core — CST "000", classificação "000001", alíquotas 0,10 / 0,00 / 0,90 e carga "1,0000%" relidos](prints/P52-homolog-netcore-801-relido.png) |

### P53 — NF-e 22.175 (FRAN PLUS, CFOP 5101 marcado): o DANFE com IBS/CBS somado ao total

Mandado pelo testador no M8.1 (PDF original em `anexos-testador/M8.1-danfe-nf22175-cfop5101.pdf`).

| Homolog |
|---|
| ![P53 DANFE — "VALOR DA CBS" 0,90, "VALOR DO IBS UF" 0,10, IS em branco, "VALOR TOTAL DA NOTA" 101,00 e duplicata de 101,00](prints/P53-homolog-danfe-nf22175-cfop5101-com-reforma.png) |

### P54 — Contas a Receber: o título da NF-e 22.175 com R$ 101,00

Mandado pelo testador no M8.2.

| Homolog |
|---|
| ![P54 Contas a Receber — documento "22175/A", vencimento 10/01/2027, valor 101,00, "Total R$ 101,00"](prints/P54-homolog-legado-contas-a-receber-nf22175.png) |

### P55 — NF-e 22.176 (FRAN PLUS, CFOP 5101 desmarcado): o DANFE sem IBS/CBS

Mandado pelo testador no M8.3 (PDF original em `anexos-testador/M8.3-danfe-nf22176-cfop5101-sem-reforma.pdf`).

| Homolog |
|---|
| ![P55 DANFE — quadro "TOTAL DO IBS / CBS / IS" em branco, "VALOR TOTAL DA NOTA" 79,64 e duplicata de 79,64](prints/P55-homolog-danfe-nf22176-cfop5101-sem-reforma.png) |

### P56 — Legada, FRAN PLUS: a 309 com "Nova Reforma Tributária" desmarcada, antes da NF-e 22.176

Mandado pelo testador no M8.3.

| Homolog |
|---|
| ![P56 legada — CFOP 5101, "VENDA DE PRODUÇÃO", "Ativo" e "Gerar Financeiro" marcados, "Nova Reforma Tributária" desmarcada](prints/P56-homolog-legado-309-reforma-desmarcada.png) |

### P57 — DANFE da NF-e 22.176, recorte: o "Tipo de regime de apuração do IBS e da CBS" em branco

Recorte do P55 (mandado pelo testador no M8.3), para o item OBS-03.

| Homolog |
|---|
| ![P57 DANFE, recorte — "CÓDIGO DO REGIME TRIBUTÁRIO" "1 - SIMPLES NACIONAL" e, ao lado, "TIPO DE REGIME DE APURAÇÃO DO IBS E DA CBS" vazio](prints/P57-homolog-danfe-nf22176-regime-apuracao-em-branco.png) |

## Histórico

- 2026-12-27 — reteste aberto por Matheus Nascimento, a pedido ("Reteste o card 2674 … após ajustes realizados pelo
  desenvolvedor"). `git fetch`: `main` em dia com o remoto (0 à frente, 0 atrás); `qa-gcpro` em `b2dd0e0c`, em dia.
- 2026-12-27 — comentário de entrega novo lido no card (id **3416474**, Leonardo Donato, 24/12/2026): as três falhas
  da r1 corrigidas **nas duas telas**, a tabela oficial do IS publicada pela SEFAZ em 18/12/2026 (IT 2026.004) e
  carregada em homologação com 5 CSTs e 39 classificações, e o **cálculo da NF-e a partir de 2027** incluído na
  entrega.
- 2026-12-27 — **escopo decidido pelo testador**: a rodada cobre **as duas telas** (a legada, onde as três falhas
  foram registradas, e a .NET Core, que o card manda na RN-09) e **os CT-09 e CT-13 são testados** por passo a passo,
  com emissão e transmissão de NF-e em homologação. Reverte, para esta rodada, o "só legado" de 2026-12-23: a
  `qa-responsividade` e os padrões das telas novas passam a valer para a .NET Core, e a ressalva da tela legada
  continua só para ela.
- 2026-12-27 — `triagem corrigida:` duas partes novas na `triagem.md` — **21** (porte da aba para a .NET Core) e
  **22** (cálculo da NF-e a partir de 2027), as duas SEM CORRELAÇÃO. A classificação segue **NOVA**.
- 2026-12-27 — 35 cenários novos montados (CEN-73 a CEN-107), somando **107**: 11 do bloco de IS com as tabelas
  oficiais, 20 da aba na tela .NET Core e 4 do cálculo da nota.
- 2026-12-27 — `atrito:` o Playwright não abriu — "Browser is already in use". Pelo guia (`navegador.md`, C63), o
  dono foi identificado antes de pedir qualquer coisa: o Chrome (PID 26076, aberto às 21:09:32) pertence à sessão
  `claude.exe` **12488** (21:02:07), **outra** sessão, que valida o card **3044** (a pasta
  `validacoes/3044-…/r1-2026-12-27-matheus-nascimento` recebeu print às 21:07). Esta sessão é a `claude.exe` 13284
  (21:04:22). Nada foi encerrado; a decisão foi levada ao testador.
- 2026-12-27 — **rodada em stand-by, por decisão do testador**: esperar a sessão do card 3044 encerrar, em vez de
  derrubar o Chrome dela ou passar os 103 cenários de tela para o modo prints. Nenhum cenário de tela foi verificado
  até aqui — nada foi medido na homolog nesta rodada. Entregues ao testador, para correr em paralelo: o passo a passo
  **M1** (carga das tabelas oficiais de IS — CEN-73, CEN-74, CEN-60), **M2** (colunas das duas tabelas de IS) e
  **M7** (CT-09 e CT-13: emitir e transmitir NF-e e ler o XML — CEN-72, CEN-104 a CEN-107), com o
  `consultas-banco.sql` desta pasta. A tabela dos testes que gravam foi mostrada e aguarda o OK.

- 2026-12-28 — **legada medida de ponta a ponta**: as três falhas da r1 conferidas (FAL-01 e FAL-03 corrigidas;
  FAL-02 corrigida no IS e persistindo em IBS/CBS), as tabelas oficiais de IS varridas (5 CSTs, 39 classificações
  exatas), e os cenários de obrigatório, grid, desligar/remarcar, regressão e exclusão fechados. Criados e usados
  dois registros de teste: o **797** ("QA 2674 R2", mantido para as consultas M1–M4) e o **"QA 2674 R2 DEL"**,
  criado só para o CEN-54 e já excluído.
- 2026-12-28 — **Achado 3** (legada): apagar o texto do campo "CST" do IBS/CBS não apaga o valor — ele fica no
  atributo `data-cst` e o servidor grava o CST antigo, com "Configuração de Imposto editada com sucesso!" e sem
  aviso. O campo gêmeo "CST do IS" faz certo, e a tela .NET Core também. Apresentado ao testador, aguardando decisão.
- 2026-12-28 — `previsão errada:` esperava que o CEN-42 ("salvar sem CST") se medisse apagando o texto do campo →
  o servidor recebeu o CST antigo, porque o valor mora em `data-cst`. O teste só mede num **registro novo**, sem CST
  nenhum — refeito assim, a tela barrou com "Informe o CST do IBS/CBS.". A premissa errada virou o Achado 3.
- 2026-12-28 — `atrito:` a tela da legada entra num estado em que o formulário continua no DOM mas invisível e a
  grid some (acontece depois de um "Visualizar" ou de chamar `abrirEditar` fora de hora). A recuperação que funciona
  — reentrar pelo menu e refazer a busca — não está no catálogo da funcionalidade, que só avisa sobre a URL direta.
- 2026-12-28 — **tela .NET Core medida**: os 20 cenários da aba (CEN-84 a CEN-103) verificados, todos conformes. As
  três falhas da r1 estão corrigidas aqui também, e o campo "CST IBS/CBS" **não** tem o defeito do Achado 3. Criado
  e excluído o registro **799** ("QA 2674 R2 NET"). O desvio do Achado 2 (unidade tributável de IBS e CBS em texto
  livre) **também está nesta tela** — a varredura passou de 2 para 4 ocorrências.
- 2026-12-28 — `previsão errada:` li `element.disabled` para medir o modo "Visualizar" da .NET Core e concluí que
  25 de 34 campos estavam editáveis. Era o instrumento: os campos ficam dentro de um `<fieldset disabled>`, e nesse
  caso o DOM mantém `disabled = false` no input. Medido pelo navegador (`isEnabled`), os **34 estão travados** —
  CEN-99 conforme. Nenhum achado foi aberto com a leitura errada.
- 2026-12-28 — ao restaurar o estado do 797 para montar a imagem do Achado 3, selecionei uma opção do select de
  classificação por `dispatchEvent` em vez de pelo clique na tela. Aquele "Salvar" foi barrado e nada foi gravado
  por essa via; nenhum veredito desta rodada depende dela. Os demais cenários usaram só a tela.
- 2026-12-28 — 83 de 107 cenários verificados. Os 24 restantes: 19 dependem do testador (15 de banco, nos passos
  M1 a M6, e 5 de NF-e, no M7) e 5 não são verificáveis nesta homologação (CEN-46, CEN-58, CEN-59, CEN-82 e o
  CEN-55, que é consulta).

- 2026-12-28 — **decisão do testador sobre os dois achados** (Matheus Nascimento):
  - Achado 3 → **FAL-04 (BAIXA)**, com o cenário **CEN-108**, criado na hora porque o caso nasceu da execução.
  - Achado 2 → **CONF-09, ACEITO — só este card**. Antes de propor, reli o card: o **RF-22 escreve o select só
    para o bloco de Imposto Seletivo**, e a própria r1 já havia registrado isso ao abrir a FAL-02. Quem pediu os
    três campos foi o `checklist-dev.json` da r1 (item c02a). Sem fonte no card, não podia virar falha.
- 2026-12-28 — `atrito:` o `checklist-dev.json` da r1 pediu ao dev mais do que o card pede (o select nos três
  campos de unidade tributável, quando o RF-22 só cobre o do IS) e não registrava a fonte de cada item. No reteste
  isso produziu um "achado" que o card não sustenta e custou uma rodada de leitura do card para desfazer. O
  checklist deveria citar, por item, de onde vem o esperado — card, padrão, modelo ou sugestão do QA —, separando
  o que faz o card voltar do que é recomendação.
- 2026-12-28 — a FAL-04 fecha a leitura da r1 FAL-02 na tabela da rodada anterior como **ACEITA (CONF-09)**: a
  parte que o card cobre (o IS) está corrigida; a que falta (IBS e CBS) não tinha fonte no card.

- 2026-12-28 — **achado trazido pelo testador, no meio da responsividade**: "quando configura o IBS e CBS está
  tirando os dados anteriores". Apurado antes de classificar: (a) nada é apagado — no 797, com a reforma marcada,
  as abas antigas seguem preenchidas e obrigatórias (P36), e o CEN-47 já havia mostrado a linha voltando ao
  formato antigo com os mesmos valores ao desmarcar a reforma; (b) o card não fecha a questão — o RF-16 e o CA-09
  só dizem "exibir ... quando a configuração for de reforma", sem dizer se é no lugar ou além. Sem fonte seria
  CONF; com a regra de negócio informada pelo testador ("as duas tabelas juntas", 2026-12-28), virou
  **FAL-05 (MÉDIA)**, nos cenários **CEN-50** e **CEN-98**, que estavam CONFORMES contra a leitura literal do card.
- 2026-12-28 — `atrito:` CEN-50 e CEN-98 foram escritos com o esperado colado na letra do RF-16 ("exibe as duas
  colunas"), que era ambíguo, e passaram como CONFORMES. A ambiguidade só apareceu quando o testador olhou a tela.
  Esperado tirado de um critério ambíguo do card deveria virar pergunta ao testador na montagem dos cenários, não
  um conforme.
- 2026-12-28 — o print `R06-...` foi renomeado para `P36-homolog-netcore-abas-antigas-preservadas.png`: o prefixo
  `R` é da responsividade, e este é print de cenário da validação.

- 2026-12-28 — **responsividade encerrada**: NÃO CONFORME, 1 problema (MÉDIA), 0 ajustes visuais, 27 de 27 itens
  verificados (9 estados × 3 tamanhos, todos medidos pelo agente). Detalhe em `responsividade.md`.
- 2026-12-28 — **decisão do testador** (Matheus Nascimento): Achado 5 → RESP-01 (MÉDIA), no `responsividade.md`;
  Achado 6 → **OBS-01** aqui, porque o CFOP do cabeçalho corta já em 1920×1080 e não depende do tamanho da janela.

- 2026-12-28 — **consultas de banco rodadas pelo testador** (M1 a M5). Fecharam **12 cenários**: CEN-55, 60, 62,
  64, 65, 66, 67, 68, 69, 71, 73 e 74, todos CONFORMES, e confirmaram no banco o que a tela já tinha mostrado nos
  CEN-41 e CEN-96. Os números mais importantes: `CST_IS` 5 e `ClassTrib_IS` 39, com 000→7, 200→15, 400→2,
  410→11 e 550→4 — a **mesma distribuição que eu havia contado pela tela**, um CST por vez na lupa; os três
  `AdRem` em `DECIMAL(15,4)` **sem nenhum *check* de teto**; e `AdRemIS = 1234.5678` gravado íntegro no 797.
- 2026-12-28 — `atrito:` o `consultas-banco.sql` que entreguei tinha a consulta da RN-02 só para a tabela de IS
  (M1.3), e o **CEN-61 pede a de IBS/CBS** — o "SELECT nº 2" que o próprio card escreve. O cenário ficou sem
  resposta por falta minha ao montar o arquivo, não por falta do testador. O par de consultas (IS e IBS/CBS) devia
  ter saído junto, já que o cenário de IS (CEN-74) nasceu como espelho do de IBS/CBS.
- 2026-12-28 — CEN-63 e CEN-70 seguem **NÃO VERIFICADOS**: dependem de executar de novo o script de carga e o de
  migração, e o testador rodou só as consultas de leitura.

- 2026-12-28 — M1.5 rodado: **CEN-61 CONFORME**, a consulta da RN-02 em IBS/CBS voltou vazia. Com ele, 97 de 108
  cenários verificados; restam 11 — CEN-63 e CEN-70 (executar scripts duas vezes), os 5 de NF-e e os 4 que esta
  homologação não permite medir.

- 2026-12-28 — **massa do teste de NF-e decidida pelo testador**: a emissão sai pela **FRAN PLUS**, não pela LOJA
  ("consigo emitir nota por ela em homologação"). As duas configurações de reforma de lá — a **309** (CFOP 5101,
  "VENDA DE PRODUÇÃO") e a **400** (CFOP 5102, "VENDA DE MERCADORIA ADQUIRIDA") — têm reforma com **CST 000**, que
  é o que o CEN-104 pede. O 797, da LOJA, sai dos testes de nota e fica só como registro das consultas de banco.
- 2026-12-28 — **massa alterada pelo testador, a desfazer no fim**: na configuração **309** foi marcado "Tributa
  IS" e preenchido o bloco (CST do IS 000, classificação 000001, alíquota 3,50, ad rem **1234,5678**, unidade KG) —
  P43. Sem isso não havia como medir o CT-13 na FRAN PLUS, porque nenhuma configuração de lá tinha IS. **Desfazer
  no encerramento** (M7.4): desmarcar "Tributa IS" e salvar. Pelo CONF-06, desmarcar não limpa os campos no banco —
  comportamento conhecido e aceito neste card.
- 2026-12-28 — o print P44, que o testador mandou para perguntar qual configuração alterar, mostra o **FAL-05 com
  as duas linhas na mesma tela e na mesma unidade**: duas configurações do CFOP 5101, a com reforma exibindo só
  "Código Situação Tributária · Classificação Tributária" e a sem reforma exibindo "ICMS · IPI · PIS · COFINS".
  É evidência melhor que a montada, que comparava registros de unidades diferentes.

- 2026-12-29 — **conferência dos prints dos itens** (passo 5 do encerramento): P27, P44, P14 e P37 abertos um a um
  e conferidos contra o que o texto afirma. Dois reparos de escrita: o texto alternativo do P37 dizia "contornado"
  e o print não tem contorno (trocado pelo que ele de fato mostra); e a coluna Homolog do CEN-41 trazia a frase
  quebrada "A leitura veio do banco, não do formulário **Confirmado no banco**", resto de uma edição anterior —
  reescrita para "lido no próprio formulário reaberto. **Confirmado também no banco**".
- 2026-12-29 — **catálogo da funcionalidade atualizado**
  (`conhecimento/funcionalidades/aba-ibs-cbs-is-na-configuracao-de-impostos.md`): ele estava como a r1 o deixou e
  três pontos já estavam desatualizados — dizia que a aba não existia na .NET Core, que as tabelas oficiais de IS
  estavam vazias e que marcar "Tributa IS" travava o salvamento. Entraram a estrutura da tabela de reforma
  (M2.2 a M2.5), a carga oficial de IS, as mensagens das duas telas, as armadilhas de navegação (filtro de unidade
  na .NET Core, seletores da grid), a massa da r2 e as decisões do testador desta rodada.
- 2026-12-29 — retomada a pedido ("teste o card 2674"). `git fetch`: `main` em dia com o remoto; `qa-gcpro` em
  dia. O testador estava fora do computador: o card foi lido pelo **Azure CLI** já autenticado na máquina (só
  leitura), sem precisar de login novo no MCP do Azure.
- 2026-12-29 — **entrega nova do dev no meio da rodada** (comentário **3422617**, Leonardo Donato, 29/12, 11:10):
  o cálculo da NF-e foi reescrito (CFOP marcado → IBS/CBS pelo cadastro, somado ao total; CFOP não marcado → nota
  sem IBS/CBS; transmissão bloqueada se a nota já tem contas a receber) e entrou uma trava na tela para os CSTs
  515, 620, 800, 810 e 811. **Decisão do testador:** absorver na r2, que ainda não foi publicada (o dev não sabe da
  FAL-04 nem da FAL-05). OK do testador para os testes que gravam desta leva, só em registros `QA`.
- 2026-12-29 — `triagem corrigida:` parte 22 reescrita e parte 23 nova (bloqueio de CSTs), as duas SEM
  CORRELAÇÃO; segue NOVA. Cenários: **CEN-104 e CEN-105 com o esperado reescrito antes de executar** (o de 24/12
  dizia "valores não mudam", e o de 29/12 manda somar), CEN-106 fica sem objeto, e entram os CEN-109 a CEN-120
  (8 de tela, pelo agente, e 3 de nota, no passo a passo M8). O M7 de 24/12 fica substituído pelo M8.
- 2026-12-29 — **leva de tela da entrega de 29/12** (Playwright, legada e .NET Core, `admin1`, 1920×1080): CEN-109
  a CEN-116 e CEN-120 medidos — 9 cenários, prints P45 a P52. Gravado: o 797 salvo com 510, 830 e de volta ao 200
  (estado da massa restaurado e relido campo a campo); criado e **excluído** o **801** ("QA 2674 R2 NET2", .NET
  Core). Os cliques de "Salvar" com CST barrado não enviaram nada (observador de rede antes do clique). O teste "620
  com o texto apagado" (vizinho da FAL-04) foi feito com o envio **bloqueado no navegador**: nada chegou ao servidor.
- 2026-12-29 — **Achado 7** → **CONF-10, ACEITO — só este card** (Matheus Nascimento): a trava dos CSTs 515/620
  vale, e os RF-10 (515), RF-13/CA-06/CT-04 e CA-16/CT-12 (IBS e CBS) ficam para o texto do card.
- 2026-12-29 — `previsão errada:` o esperado do CEN-106 (o 620 fora do grupo comum na nota) caiu sem teste — a
  entrega de 29/12 tornou o 620 impossível de cadastrar. A rodada mediu um build que mudou embaixo dela; o cenário
  ficou sem objeto, não com defeito.
- 2026-12-29 — 106 de 120 cenários verificados. Faltam o M8 do testador (CEN-104, 105, 117, 118, 119 e o CEN-72,
  que sai da mesma nota), CEN-63 e CEN-70 (scripts rodados de novo) e os não mensuráveis (CEN-46, 58, 59, 82, 106,
  107). Navegador fechado: rodada em stand-by esperando os prints do M8.
- 2026-12-29 — **M8.1 recebido**: o testador mandou o PDF do DANFE da NF-e 22.175 (FRAN PLUS, CFOP 5101,
  autorizada às 16:09:47), salvo como P53 e guardado em `anexos-testador/`. CEN-117 CONFORME; CEN-104, CEN-118 e
  CEN-72 com o DANFE batendo, mas ainda esperando o XML e o print do Contas a Receber.
- 2026-12-29 — **XML do M8.1 recebido** (arquivo de envio `enviNFe` da NF-e 22.175, guardado em
  `anexos-testador/`): CEN-104 e CEN-72 CONFORMES. O XML separa os dois totais: `vNF` 100.00 e `vNFTot` 101.00 (o
  campo do layout para o total com IBS/CBS/IS), com `vPag` 101.00. O esperado do dev, "total de R$ 101,00", está no
  `vNFTot`; o `vNF` não muda.
- 2026-12-29 — **M8.2 recebido** (print do Contas a Receber, salvo como P54): CEN-118 CONFORME — título "22175/A"
  de R$ 101,00. XML, DANFE e contas a receber batem no mesmo total, como o dev pediu.
- 2026-12-30 — **M8.3 recebido** (DANFE, XML e print da configuração; salvos como P55 e P56 e em `anexos-testador/`): CEN-105 CONFORME — a NF-e 22.176 saiu sem IBS/CBS e com total igual ao dos produtos (R$ 79,64). O testador usou a 309 com a reforma desmarcada em vez da segunda configuração 5101; a condição é a mesma.
- 2026-12-30 — **massa alterada pelo testador, a desfazer no fim**: a 309 está com "Nova Reforma Tributária" **desmarcada**. Para o M8.4 (CEN-119) ela precisa voltar marcada; no encerramento, voltar ao estado de antes da r2 (reforma marcada, "Tributa IS" desmarcado). Pelo CONF-06, desmarcar não apaga a linha de reforma, então remarcar traz os valores de volta — conferir o CST 000/000001 e as alíquotas 0,10/0,90 ao remarcar.
- 2026-12-30 — **M8.4 cancelado:** o testador informou que o contas a receber da nota só é gerado depois de
  transmitir, então o CEN-119 (transmissão bloqueada para nota que já tem contas a receber) não tem como ser
  reproduzido pela tela. CEN-119 NÃO VERIFICADO; a pergunta foi para o dev como OBS-02.
- 2026-12-30 — **decisões do testador sobre as notas** (Matheus Nascimento): o IBS/CBS somado ao total no Simples
  Nacional em 2026 **não vira CONF** (o dev mandou somar e bateu); o "Tipo de regime de apuração do IBS e da CBS" em
  branco no DANFE vira **OBS-03**; as informações complementares cortadas no DANFE (o XML traz o texto inteiro)
  viram **AC-02** em `conhecimento/achados-conhecidos.md`, fora deste card. **Encerrar agora**: a 309 fica para o
  testador desfazer (remarcar a reforma, desmarcar "Tributa IS", salvar).
- 2026-12-30 — pendências do encerramento, aceitas pelo testador: CEN-63 e CEN-70 (scripts de migração e carga não
  rodados de novo nesta rodada), CEN-46, 58, 59 e 82 (não alcançáveis pelo olhar do usuário ou sem o ambiente que os
  produz), CEN-106 (sem objeto desde a trava de 29/12), CEN-107 (base de cálculo com frete/seguro/desconto, não
  coberta pelas notas M8) e CEN-119 (OBS-02). Responsividade já ENCERRADA (NÃO CONFORME, RESP-01 MÉDIA).
- 2026-12-30 — **encerrada: NÃO CONFORME** — 2 falhas (FAL-05 MÉDIA, FAL-04 BAIXA), 0 CONF pendentes, 111 de 120
  cenários verificados; responsividade NÃO CONFORME (RESP-01 MÉDIA). Massa a desfazer pelo testador: configuração
  309 (remarcar "Nova Reforma Tributária", desmarcar "Tributa IS", salvar); a 797 fica para excluir.
- 2026-12-30 — artefatos: `relatorio-dev.md` (com "O que foi corrigido": os 11 pontos do checklist da r1 resolvidos),
  `anexos-dev/` (7 prints; o da OBS-03 é o recorte P57, porque o DANFE inteiro passava de 64 KB), `checklist-dev.json`,
  `pagina-dev.html` e `card-2674-20261227-R2.pdf`. A página **não foi publicada no Artifact**, como no 3045 r3: o
  comentário foi para o card pelo MCP.
- 2026-12-30 — **comentário de resultado publicado no card: id 3423695** (REPROVADO). Corrigido uma vez com
  `action: update` no mesmo id (versão 2).
- 2026-12-30 — `atrito:` o MCP do Azure escapa `<` e `>` dentro de código em Markdown: `` `<select>` `` saiu como
  "&lt;select&gt;" no comentário publicado. Corrigido tirando os sinais (`select`, `fieldset disabled`) e com um
  update. O `comentario_card.py` não avisa disso.
- 2026-12-30 — `atrito:` o `gerar_relatorio_dev.py` cortou o texto alternativo do P44 no `\|` (barra escapada, que o
  relatório usa dentro de célula de tabela) e **deixou o print fora de `anexos-dev/`** sem avisar — a Falha 01 ia ao
  dev com uma imagem quebrada. Corrigido trocando `\|` por "/" no texto alternativo e gerando de novo.
- 2026-12-30 — com o OK do testador, gravados em `evolucao/candidatos.md`: CAND-023 (critério ambíguo vira CONFORME),
  CAND-024 (checklist sem fonte por item) e CAND-025 (`\|` no texto alternativo perde o print). Métricas e débito
  atualizados (integração externa real medida, zera; permissão por unidade vai a 2).
- 2026-12-27 — validação aberta por Matheus Nascimento.
- 2026-12-30 — relatório do dev na ordem de uso (--ordem): Falha 01 = FAL-05, Falha 02 = FAL-04, Observação 03 = OBS-01, Observação 04 = OBS-02, Observação 05 = OBS-03, Responsividade 06 = RESP-01.
