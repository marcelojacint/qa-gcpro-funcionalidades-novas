# Funcionalidade nova — card 2674 · aba IBS CBS IS na Configuracao de Impostos

| Campo | Valor |
|---|---|
| Card | 2674 |
| Funcionalidade | aba IBS CBS IS na Configuracao de Impostos |
| Tela | Faturamento > Parâmetros > "Configurações de Impostos" |
| Correlação com a legado | NOVA |
| Testador | Matheus Nascimento |
| Data | 2026-12-31 |
| Rodada | r3 (anterior: `validacoes/2674-aba-ibs-cbs-is-na-configuracao-de-impostos/r2-2026-12-27-matheus-nascimento`) |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | INCONCLUSIVO |

## Resumo

**Resultado:** INCONCLUSIVO — as duas falhas da r2 foram corrigidas nas duas telas, e a entrega de 31/12 faz o que a
regra corrigida pede (PR 794) na nota do Simples: com o CFOP marcado, o XML leva o IBS/CBS pelas alíquotas do cadastro
sem somar ao total, e o DANFE e o contas a receber batem com os produtos; desmarcado, a nota sai sem IBS/CBS, no
leiaute atual. Nenhuma falha nova. Ficam sem verificar as notas do Regime Normal (a unidade não tem a configuração
fiscal), do MEI e as que dependem da data de cobrança antecipada pelo dev; e a responsividade saiu NÃO CONFORME
(RESP-02, BAIXA), o que volta o card.

**Contagem:** 0 falhas (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 itens a confirmar pendentes · 105 de 134 cenários verificados

- Corrigidas da rodada anterior: r2 FAL-05 e r2 FAL-04; também r2 OBS-01 (CFOP cortado) e r2 RESP-01
  (classificação cortada); r2 OBS-03 aceita pela resposta do dev
- Aceitos pelo testador, sem virar falha: CONF-01, CONF-02, CONF-03, CONF-05, CONF-06, CONF-08, CONF-09 e CONF-10
  (das rodadas anteriores) *(Matheus Nascimento)*
- Observação ao dev: OBS-04 (apagar o código do crédito presumido deixa o percentual gravado, sem código)
- Regra do cálculo corrigida em 31/12 pelo PR 794 ("o desenvolvedor tinha feito errado", testador): esperados de
  CEN-104, CEN-105, CEN-117, CEN-118 e CEN-121 a CEN-123 reescritos antes de executar
- Não verificados: CEN-121 a CEN-124 (Regime Normal — a unidade ainda não tem as informações fiscais); CEN-132 (MEI —
  fica para a próxima rodada); CEN-106, CEN-107, CEN-119 e CEN-125 (só com a data de cobrança antecipada pelo dev,
  a pedir); CEN-133 (M2.4 opcional, não feito); CEN-55, CEN-60 a CEN-71, CEN-73 e CEN-74 (banco da r2 não refeito —
  reteste pontual, o PR 788 só acrescentou uma procedure de nota); CEN-46, CEN-58, CEN-59 e CEN-82 (os mesmos motivos
  da r2: POST forjado, usuário restrito a uma unidade, ambiente sem a tabela oficial)
- Responsividade: NÃO CONFORME — 1 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 1) · 0 ajuste(s) visual(is) · 27 de 27 itens verificados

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

<!-- Apague a frase abaixo ao registrar a primeira falha. -->
Nenhuma falha registrada.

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
- **Decidida na:** r2 — vale nesta rodada enquanto a diferença for a mesma.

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
- **Decidida na:** r2 — vale nesta rodada enquanto a diferença for a mesma.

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
- **Decidida na:** r2 — vale nesta rodada enquanto a diferença for a mesma.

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
- **Decidida na:** r2 — vale nesta rodada enquanto a diferença for a mesma.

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
- **Decidida na:** r2 — vale nesta rodada enquanto a diferença for a mesma.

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
- **Decidida na:** r2 — vale nesta rodada enquanto a diferença for a mesma.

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
- **Decidida na:** r2 — vale nesta rodada enquanto a diferença for a mesma.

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
- **Decidida na:** r2 — vale nesta rodada enquanto a diferença for a mesma.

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

### OBS-04 — apagar o código do crédito presumido deixa o percentual gravado, sem código

- **Onde:** tela legada → "Configurações de Impostos" → "Editar" → aba "IBS / CBS / IS" → painéis "PRESUMIDO" de IBS
  e de CBS (evidência P21)
- **Como reproduzir:** Faturamento > Parâmetros > Configurações de Impostos → "Buscar" → "Editar" numa configuração
  com reforma e crédito presumido preenchido (usei a 804, CFOP 5401, "QA 2674 R3", com código 1 e 10,00% no IBS, 1 e
  20,00% no CBS) → aba "IBS / CBS / IS" → abrir "PRESUMIDO" → apagar o "Código do crédito presumido" (Ctrl+A,
  Delete, Tab) nos dois painéis → "Salvar" → reabrir
- **Observado:** o ajuste pedido funciona — o código é gravado vazio e, reaberto, o campo mostra "0", o mesmo que uma
  configuração que nunca teve crédito (a 797). Mas o "Percentual do crédito presumido" continua 10,00 e 20,00: a
  configuração fica com um percentual de crédito sem código que diga a que crédito ele se refere.
- **Atenção:** o card não diz o que fazer com o percentual quando o código sai, por isso é observação e não falha.
- **Sugestão ao dev:** ao apagar o código, zerar também o percentual do mesmo painel (ou barrar o "Salvar" com
  percentual sem código), para o cadastro não guardar um crédito que a nota não tem como usar.

| Homolog |
|---|
| ![P21 homolog — reaberta, o código do crédito presumido do IBS mostra "0" e o percentual segue 10,00](prints/P21-homolog-legado-credito-apagado-gravou-vazio.png) |

## Rodada anterior

Reteste de [`r2-2026-12-27-matheus-nascimento`](../r2-2026-12-27-matheus-nascimento/relatorio.md). Cada falha de lá é conferida nesta rodada.

<!-- Situação de FAL: CORRIGIDA · PERSISTE (FAL-NN) · PARCIAL (FAL-NN) ·
     ACEITA (CONF-NN) · PADRONIZAÇÃO (PAD-NN) · NÃO VERIFICADA. O que persiste mantém o número.
     A confirmar que ficou pendente: REAPRESENTADA (CONF-NN), com o mesmo número.
     Evidência: os prints desta rodada que provam (P01, P03). Comentário curto depois de " — ". -->

| Item anterior | Situação nesta rodada | Evidência |
|---|---|---|
| r2 FAL-05 — marcar a reforma troca o detalhe da linha do grid: ICMS, IPI, PIS e COFINS somem da linha, embora sigam cadastrados (MÉDIA) | CORRIGIDA — nas duas telas a linha com reforma expande com "ICMS / IPI / PIS / COFINS" e "Código Situação Tributária / Classificação Tributária" juntos; a sem reforma segue só com as antigas | P17, P25 |
| r2 FAL-04 — apagar o "CST" do IBS/CBS não apaga o valor: a tela grava o CST antigo e confirma o sucesso (BAIXA) | CORRIGIDA — apagar o CST limpa o valor e a Classificação, e o "Salvar" barra com "Informe o CST do IBS/CBS.", no "NOVO" e no "Editar" | P05, P20 |
| r2 OBS-01 — o CFOP do cabeçalho da aba "IBS / CBS / IS" é cortado (.NET Core) | CORRIGIDA — a descrição do CFOP aparece inteira abaixo do campo, no "Editar" e no "Visualizar" (CEN-130) | P26, P35 |
| r2 OBS-02 — a trava "nota com contas a receber não transmite" não tem como ser alcançada pela tela | NÃO VERIFICADA — o dev indicou o caminho (Venda do tipo Nota Fiscal), mas pela regra de 31/12 a trava só existe a partir de 01/03/2027 (CEN-119) | |
| r2 OBS-03 — o DANFE deixa em branco o "Tipo de regime de apuração do IBS e da CBS" | ACEITA — o dev respondeu "o campo fica em branco de propósito nesta fase … Nada a fazer neste card" | |
| r2 RESP-01 — a "Classificação Tributária" cortada no tablet e no celular, e ilegível no "Visualizar" | CORRIGIDA — o texto inteiro da classificação abaixo do select, também no "Visualizar": em 1920×1080 (CEN-131) e, na responsividade, em 768×1024 e 390×844 (R14, R24) | P26, P27 |

## Cenários

<!-- Os cenários nascem da triagem (triagem.md): os critérios do card, os padrões das telas novas e os modelos de
teste (modelos-de-teste/) — nenhum compara com a legado; a parte que é troca de tela foi para a qa-paridade-legado.
Uma tabela por parte da funcionalidade (### <parte>), a primeira sempre a do discriminante. Uma linha por cenário; o ID (CEN-NN) não muda entre rodadas.

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-NN | (exemplo) Menu "Comercial > Pedido > Aprovação" aparece | Card (crit. 1) | item "Aprovação" no menu | — | | NÃO VERIFICADO |
| CEN-NN+1 | (exemplo) "SALVAR" sem "Vendedor" (grava) | Card (crit. 3) | barra com "Informe o vendedor." | salvou sem aviso | P04 | FALHA (FAL-01) |
| CEN-NN+2 | (exemplo) Valor na grid | Padrão (moeda numa linha) | "R$ 1.234,56" numa linha | numa linha | P02 | CONFORME |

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
| CEN-01 | O bloco "Imposto Seletivo" e o checkbox "Tributa Imposto Seletivo (IS)" existem na aba "IBS / CBS / IS" | Card (RF-20) + comentário do dev 26/11 | o checkbox e o bloco aparecem na aba — na legado o painel de IS era "só um rótulo, sem campo nenhum atrás" | checkbox "Tributa Imposto Seletivo (IS)" e o bloco presentes nas duas telas | P11, P31 | CONFORME | CONFORME |
| CEN-02 | Onde a entrega está: a aba "IBS / CBS / IS" na tela do **sistema novo** (`https://homolog.gcpro.com.br/`) — **de volta ao escopo** por decisão do testador em 2026-12-27 | Card (RN-09, seção "Fora": "A tela roda no .NET Core") + dev 24/12 ("a tela do .NET Core, que agora também tem a aba IBS / CBS / IS") | o modal de configuração abre com **quatro** abas e o checkbox "Nova Reforma Tributária" na aba "INFORMAÇÕES GERAIS" | o modal da .NET Core abre com quatro abas e o checkbox "Nova Reforma Tributária" em "INFORMAÇÕES GERAIS" | P28 | CONFORME | CONFORME |

### Checkbox "Nova Reforma Tributária" e a aba (RF-01, RF-02, RF-03)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-03 | "+ NOVO": o checkbox "Nova Reforma Tributária" na aba "INFORMAÇÕES GERAIS", desmarcado | Card (RF-01) | o checkbox aparece ao lado de "Ativo" e "Gerar Financeiro", desmarcado | legada: checkbox ao lado de "Ativo" e "Gerar Financeiro", desmarcado no "NOVO" | P01 | CONFORME | CONFORME |
| CEN-04 | Marcar "Nova Reforma Tributária" exibe a aba "IBS / CBS / IS"; desmarcar oculta | Card (CA-01, RF-02) | marcada, a aba aparece; desmarcada, some | marcado: aba "IBS / CBS / IS" aparece; desmarcado: some (legada e .NET Core) | P02 + página | CONFORME | CONFORME |
| CEN-05 | As abas "ICMS" e "IPI / PIS / COFINS" continuam acessíveis com a reforma marcada **e** desmarcada | Card (CA-02, RF-02) | as quatro abas visíveis e clicáveis nos dois estados | "ICMS" e "IPI / PIS / COFINS" visíveis e clicáveis nos dois estados | P02 + página | CONFORME | CONFORME |
| CEN-06 | Topo da aba: CFOP, natureza da operação e unidade de negócio, somente leitura | Card (RF-03) | os três exibidos e não editáveis | CFOP, natureza e unidade (LOJA) em campos `readonly` | P02 | CONFORME | CONFORME |

### Enquadramento: CST e cascata do cClassTrib (RF-04, RF-05, RF-06)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-07 | A lupa do "CST": modal de pesquisa com Código, Descrição e filtro de texto | Card (RF-04) | o modal abre com as duas colunas e um campo de filtro que reduz a lista | modal "Resultado da Pesquisa" com "CST", "Descrição" e filtro; "reduz" deixa só 011 e 200 | P03 | CONFORME | CONFORME |
| CEN-08 | O modal do CST lista os **18** CSTs oficiais | Card (RF-18) + dev 24/11 | 18 códigos | "Mostrando 1 a 5 de 18 linhas" | P03 | CONFORME | CONFORME |
| CEN-09 | A descrição do CST escolhido aparece junto ao campo | Card (RF-04) | ex.: "000 - Tributação integral" com a descrição ao lado | "000 - Tributação integral" no campo | P04 | CONFORME | CONFORME |
| CEN-10 | "Classificação Tributária" nasce desabilitada com o texto "Selecione o CST antes" | Card (RF-05) | campo desabilitado, com esse texto literal | select desabilitado com "Selecione o CST antes" | P02 | CONFORME | CONFORME |
| CEN-11 | CST 000 escolhido: a Classificação lista **apenas** os `cClassTrib` do 000 | Card (CA-03, RF-05, RN-02) | só códigos que começam por "000" | 6 classificações, todas começando por "000" | página | CONFORME | CONFORME |
| CEN-12 | Trocar o CST de 000 para 200 limpa a Classificação já escolhida | Card (CA-03, RF-06) | o campo volta a vazio e passa a listar os do 200 | trocar 000 → 200 volta a "Nenhuma..." e lista 56 do 200 | página | CONFORME | CONFORME |
| CEN-13 | CST sem `cClassTrib` cadastrado: lista vazia, sem erro | Card (Task 4, crit. de verificação) | lista vazia e a tela segue utilizável | CST 220: select desabilitado e toastr "Nenhuma Classificação Tributária encontrada para o CST informado (IBS)." — a mesma diferença aceita | P06 | CONFORME | ACEITO (CONF-02) |
| CEN-108 | Apagar o texto do campo "CST" do IBS/CBS e salvar (grava) — nasceu da execução, não estava em nenhum modelo | Modelo (cadastro: a tela não grava valor diferente do que mostra) | ou a tela barra com "Informe o CST do IBS/CBS.", ou grava vazio; nunca grava o valor antigo confirmando sucesso | legada, "Editar" da 804: apagar o CST limpa o campo, o `data-cst` e a Classificação ("Selecione o CST antes", desabilitada); "Salvar" barra com "Informe o CST do IBS/CBS.", sem enviar nada — **r2 FAL-04 corrigida** | P20 | FALHA (r2 FAL-04) | CONFORME |

### Bloco IBS e CBS: alíquotas e alíquota efetiva (RF-07, RF-08, RF-09)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-14 | Três linhas "IBS Estadual", "IBS Municipal" e "CBS" × colunas "Alíquota", "% Redução", "% Diferimento" e "Alíquota efetiva" | Card (RF-07) | as três linhas e as quatro colunas | painéis IBS (Estadual, Municipal) e CBS com "Alíquota", "Alíquota de redução", "Diferimento" e "Alíquota efetiva"; na .NET Core, tabela com as três linhas | P09, P30 | CONFORME | CONFORME |
| CEN-15 | A "Alíquota" é **digitável** nas três linhas | Card (CA-13, RF-07) | campo editável, não bloqueado (o protótipo mostrava bloqueado — "isso não vale") | alíquota editável nas três linhas, nas duas telas | P09, P30 | CONFORME | CONFORME |
| CEN-16 | CA-04: alíquota 0,10 com 50% de redução no IBS Estadual | Card (CA-04, RF-08) | "Alíquota efetiva" exibe 0,05 em tempo real | 0,10 com 50% de redução → "0,0500%", já durante a digitação (legada e .NET Core) | P09, P30 | CONFORME | CONFORME |
| CEN-17 | Fórmula com diferimento: alíquota 10,00, redução 0, diferimento 50 | Card (RF-08) × dev 26/11 | 5,00 — a fórmula que o dev declarou, `× (1 − %dif)` (hipótese); o RF-08 literal, `− %dif`, daria −40,00, resultado impossível para uma alíquota | 515, alíquota 10,00 e diferimento 50,00 → "5,0000%" — a mesma diferença aceita | P10 | CONFORME | ACEITO (CONF-01) |
| CEN-18 | "Carga efetiva total" abaixo da tabela | Card (RF-09) | a soma das três alíquotas efetivas, recalculada ao digitar | "Carga efetiva total" 0,9500% com 0,05 + 0,90; acompanha a digitação | P09, P30 | CONFORME | CONFORME |

### Habilitação condicional por CST (RF-10, RF-11, RF-13)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-19 | CSTs que admitem redução — 200, 222 e 515 — habilitam "% Redução" | Card (RF-10) + dev 26/11 | nos três, o campo fica editável | redução habilita só em 200, 222 e 515 (varredura de 15 CSTs nas duas telas) | página | CONFORME | CONFORME |
| CEN-20 | CSTs que admitem diferimento — 510 e 515 — habilitam "% Diferimento" | Card (RF-10) + dev 26/11 | nos dois, o campo fica editável | diferimento habilita só em 510 e 515 | página | CONFORME | CONFORME |
| CEN-21 | CST 000: "% Redução" e "% Diferimento" desabilitados | Card (RF-10) | os dois travados | CST 000: redução e diferimento travados | página | CONFORME | CONFORME |
| CEN-22 | CST 400 (isenção): zera e desabilita **todos** os percentuais; a carga total vai a zero | Card (CA-05, CT-03, RF-11) | percentuais zerados e travados, "carga efetiva total" em "0,00%" | 400: alíquotas, redução e diferimento travados, carga "0,0000%" | página | CONFORME | CONFORME |
| CEN-23 | Varredura da desoneração: CSTs 410, 550 e 830 se comportam como o 400 | Card (RF-11) | os três zeram e travam os percentuais | 410, 550 e 830 iguais ao 400 | página | CONFORME | CONFORME |
| CEN-24 | Monofasia habilitada **somente** no CST 620 — alternar 000 ↔ 620 | Card (CA-06, CT-04, RF-13, RN-06) | o bloco só habilita no 620 e volta a travar no 000 | "Tipo de Operação" monofásico desabilitado no 000 e habilitado no 620, voltando a travar no 000 (legada); na .NET Core, só no 620 | P08 + página | CONFORME | CONFORME |
| CEN-25 | "Tipo de operação monofásica": as opções Padrão, Retenção, Restituição e Diferimento | Card (RF-13) | as quatro na lista | "Monofásico padrão", "Retenção monofásica", "Restituição monofásica", "Diferimento monofásico" | P08 + página | CONFORME | CONFORME |

### Crédito Presumido (RF-12)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-26 | Bloco "Crédito Presumido": código com lupa e "% do crédito" | Card (RF-12) | os dois campos, por aplicação | código com lupa e percentual, nos painéis PRESUMIDO de IBS e de CBS | P14 | CONFORME | CONFORME |
| CEN-27 | A lupa do crédito presumido lista os códigos de `Administracao_CreditoPresumido_IBSCBS` | Card (RF-12) + dev 26/11 | a lista abre com os códigos aplicáveis ao tributo da lupa | lupa do IBS: 10 códigos (1, 2, 3, 4, 7, 8, 10, 11, 12, 13); do CBS: 11 (1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13) — nas duas telas | P14 + página | CONFORME | CONFORME |
| CEN-28 | Quantas aplicações o bloco tem — duas no banco, três no protótipo (ponto 4 das dúvidas, **em aberto**) | Sem fonte | duas: IBS e CBS (hipótese) | duas aplicações (IBS e CBS) | P14 | CONFORME | CONFORME |

### Bloco Imposto Seletivo (RF-20, RF-21, RF-22, RF-23)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-29 | Checkbox "Tributa Imposto Seletivo (IS)" desmarcado por padrão | Card (RF-20) | desmarcado ao abrir | desmarcado ao abrir | P11 | CONFORME | CONFORME |
| CEN-30 | Marcar "Tributa IS" exibe o bloco "Imposto Seletivo"; desmarcar oculta | Card (CA-14, RF-20) | o bloco aparece e some pelo checkbox | marcar exibe CST, classificação, alíquota, ad rem e unidade; desmarcar oculta | P11 | CONFORME | CONFORME |
| CEN-31 | O aviso permanente do bloco, literal | Card (CA-17, RF-23) | "O Imposto Seletivo entra em vigor em 2027. Os campos são cadastrados agora e ainda não são enviados na nota." | "O Imposto Seletivo entra em vigor em 2027. Os campos são cadastrados agora e ainda não são enviados na nota." nas duas telas | P02, P31 | CONFORME | CONFORME |
| CEN-32 | "CST do IS" é campo com lupa, que abre o modal de pesquisa (r1 FAL-01) | Card (RF-21: "**CST do IS** — campo com lupa") + dev 24/12 | campo de texto com lupa ao lado, que abre o modal "Resultado da Pesquisa" com os CSTs de IS — o mesmo componente do "CST" do IBS/CBS | campo com lupa (`#btnPesquisarCstIS`) que abre "Resultado da Pesquisa" com os 5 CSTs | P12 | CONFORME | CONFORME |
| CEN-33 | Cascata do IS: a "Classificação Tributária do IS" nasce desabilitada antes de escolher o CST do IS | Card (RF-21) + dev 26/11 (2678) | select desabilitado com "Selecione o CST do IS antes", e habilitado depois de escolhido o CST | "Selecione o CST do IS antes", desabilitado até escolher o CST | P11 | CONFORME | CONFORME |
| CEN-34 | Campos do bloco: ad valorem (%), ad rem (R$ por unidade) e "unidade tributável" como select | Card (RF-22) | os três, com o select trazendo UN, KG, L, M³ e MWh | ad valorem, ad rem e unidade em select com "Selecione...", UN, KG, L, M³, MWh | P11, P31 | CONFORME | CONFORME |
| CEN-35 | "Tributa IS" marcado, com o CST do IS preenchido: a configuração salva (r1 FAL-03) (grava) | Card (RF-20, RF-21) + Modelo (cadastro: a tela não pode deixar o usuário num estado de que ele não consegue sair salvando) + dev 24/12 ("Já dá para escolher o CST e salvar") | o "Salvar" responde "Configuração de Imposto editada com sucesso!" e grava, sem o beco sem saída da r1 | 804 gravada com o IS completo: "Configuração de Imposto Cadastrado com sucesso!" | P16 | CONFORME | CONFORME |

### Ad rem acima de R$ 100,00 (CA-16, CT-12, RN-11)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-36 | Digitar "1.234,5678" no ad rem de IBS, de CBS e de IS: a máscara aceita 4 casas e valor acima de 100 | Card (CA-16, CT-12, RN-11) + dev 26/11 | os três campos aceitam o valor inteiro, com as 4 casas | ad rem do IS aceita "1234,5678" nas duas telas; os de IBS e CBS só existem no 620, que não salva (CONF-10) | P15, P31 | CONFORME | CONFORME |
| CEN-37 | Gravar "1.234,5678" nos três ad rem e reabrir (grava) | Card (CA-16, CT-12) | os três voltam "1.234,5678", sem truncar em 100 nem perder casas | ad rem do IS gravado e relido "1234,5678" na 804 e na 805; IBS/CBS pelo CONF-10 | P18, P35 | CONFORME | CONFORME |

### Gravação, validação e persistência (RF-14, CT-01, CT-02, CT-06, CT-11)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-38 | CT-01: configuração do CFOP 5102, marcar a reforma, CST 000 + `cClassTrib`, sem redução nem diferimento, salvar (grava) | Card (CT-01) | aviso de sucesso e o registro gravado | 804 (CFOP 5401, "QA 2674 R3") gravada com CST 200/200001 | P16 | CONFORME | CONFORME |
| CEN-39 | Reabrir em "Editar" e conferir campo a campo: CST, Classificação e as três alíquotas | Card (CA-13) + Modelo (cadastro C10) | tudo como foi digitado | reaberta: CST 200, 200001, 1,23 / 4,56 / 7,89, carga 13,6800%, crédito 1/10,00 e 1/20,00 | P18 | CONFORME | CONFORME |
| CEN-40 | CT-02: CST 200 com 50% de redução no IBS Estadual, salvar (grava) | Card (CT-02) | grava, com o percentual em `AliquotaReducaoIBS` | 797 (.NET Core) com 50,00 de redução no IBS Estadual regravada e relida: 50,00 e efetiva 0,6150% | P38 | CONFORME | CONFORME |
| CEN-41 | CT-11: bloco de IS preenchido (o que for possível), salvar e reabrir (grava) | Card (CT-11) | os valores de IS gravados e recarregados na edição | IS relido: 000, 000001, 3,50, 1234,5678, KG | P18 | CONFORME | CONFORME |
| CEN-42 | CT-06: "Salvar" com a reforma marcada e **sem CST** (grava? não — a tela deve barrar) | Card (CT-06, RF-04) | bloqueio com aviso de campo obrigatório, no padrão da tela; nada gravado | "Informe o CST do IBS/CBS.", nada enviado | P05 | CONFORME | CONFORME |
| CEN-43 | CT-06: "Salvar" com CST e **sem Classificação Tributária** (grava? não) | Card (CT-06, RF-05) | bloqueio com aviso; nada gravado | "Selecione a Classificação Tributária do IBS/CBS.", nada enviado | P07 | CONFORME | CONFORME |
| CEN-44 | O validador do servidor devolve "todas as mensagens de uma vez" | dev 26/11 (2677) | uma resposta só, com a lista dos problemas | legada: um aviso por clique (CST, depois Classificação) — a mesma diferença aceita | P05, P07 | CONFORME | ACEITO (CONF-05) |
| CEN-45 | Percentual fora de 0–100 ("101", "-1") nos campos da aba | dev 26/11 (2677) + Modelo (cálculo K05) | barrado com aviso; nada gravado | máscara: "101" → "1,01", "1000" → "10,00", "99999" → "100,00", "-1" → "0,01" | página | CONFORME | CONFORME |
| CEN-46 | Classificação de **outro** CST enviada ao servidor | dev 26/11 (2677: "Classificação do mesmo CST") | recusada pelo validador | sem caminho pela tela (forjar requisição sai do que o usuário alcança) | — | NÃO VERIFICADO | NÃO VERIFICADO |

### Desligar a reforma e o IS (RF-15, RF-24, CT-05)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-47 | CT-05: desmarcar "Nova Reforma Tributária" numa configuração que a tinha e salvar (grava) | Card (CA-08, RF-15, CT-05) | "Registro removido da tabela de reforma, `ReformaTributaria = 0`" | desmarcar e salvar: "editada com sucesso!", a linha volta a "ICMS / IPI / PIS / COFINS"; o registro de reforma é mantido — a mesma diferença aceita | P24 + página | ACEITO (r2 CONF-06) | ACEITO (CONF-06) |
| CEN-48 | RF-24: desmarcar "Tributa IS" e salvar (grava) | Card (RF-24) | "limpar os campos de IS do registro gravado" | desmarcar "Tributa IS" e salvar grava; ao remarcar, o IS volta inteiro (000, 000001, 3,50, 1234,5678, KG) — a mesma diferença aceita | página | ACEITO (r2 CONF-06) | ACEITO (CONF-06) |
| CEN-49 | Remarcar a reforma depois de desmarcar | Sem fonte | os dados anteriores voltam preenchidos (hipótese — é o efeito pretendido pelo dev: "quem marca de novo não perde o que já tinha cadastrado") | remarcada, a reforma volta com CST 200/200001 e as alíquotas gravadas por último | P24 | CONFORME | CONFORME |

### Grid e modo Visualizar (RF-16, RF-17)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-50 | Linha expandida de uma configuração **com** reforma | Card (CA-09, RF-16) + Testador | exibe "Código Situação Tributária" e "Classificação Tributária" **junto com** ICMS, IPI, PIS e COFINS | legada: a 797 e a 804 expandem com "ICMS / IPI / PIS / COFINS" (99 / 98 / 98) **e** "Código Situação Tributária / Classificação Tributária" (200 / 200001) — **r2 FAL-05 corrigida** | P17 | FALHA (r2 FAL-05) | CONFORME |
| CEN-51 | Linha expandida de uma configuração **sem** reforma | Card (RF-16, Task 6) | segue com "ICMS / IPI / PIS / COFINS", igual a hoje | a 140 segue "ICMS / IPI / PIS / COFINS" (400 / 99 / 98 / 98) | página | CONFORME | CONFORME |
| CEN-52 | As duas convivem na mesma listagem | Card (Task 6, crit. de verificação) | sem quebra de layout | as duas convivem na mesma listagem, sem quebra | P17, P25 | CONFORME | CONFORME |
| CEN-53 | Modo "Visualizar": a aba IBS/CBS/IS com **todos** os campos bloqueados, inclusive as lupas e o checkbox de IS | Card (CA-10, RF-17, Task 6) | nada editável na aba | "Visualizar" da 804: 4 abas, 27 campos na aba e nenhum editável, sem lupa nem botão | P22 | CONFORME | CONFORME |

### Exclusão e regressão da tela (CT-07, CT-08, CA-12)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-54 | CT-07: excluir pelo grid a configuração de reforma criada no teste (grava) | Card (CT-07) + catálogo (card 2955 r1) | confirma com "Deseja realmente excluir esta Configuração de Imposto?" e exclui sem erro de FK | "Deseja realmente excluir esta Configuração de Imposto?" → "SIM" → "Configuração de Imposto excluída com sucesso!"; a 804 sai da listagem | P37 | CONFORME | CONFORME |
| CEN-55 | O registro de reforma cai junto, pelo `ON DELETE CASCADE` (`manual`, M4) | Card (CT-07, RN-07) | nenhuma linha órfã na tabela de reforma | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |
| CEN-56 | CT-08: editar uma configuração comum (sem reforma) fora da aba nova e salvar (grava) | Card (CA-12, CT-08) | comportamento idêntico ao de hoje; nenhum registro criado na tabela de reforma | 140 salva sem mudança: "editada com sucesso!", detalhe igual | página | CONFORME | CONFORME |
| CEN-57 | Com a reforma marcada, os obrigatórios antigos da tela continuam exigidos | Catálogo (card 2955 r1, medido) | "CST IPI", "Enquadramento Legal IPI", "CST PIS" e "CST COFINS" seguem obrigatórios | com a reforma marcada, o "Salvar" cobrou "CST COFINS", "CST PIS", "Enquadramento Legal IPI" e "CST IPI" | página | CONFORME | CONFORME |

### Unidade de negócio e anti-IDOR (RF-19, CT-10)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-58 | CT-10: abrir pela URL uma configuração de **outra** unidade de negócio | Card (RF-19, CT-10) | "Recusa, como a tela já faz hoje nas demais abas" | falta usuário restrito a uma unidade | — | NÃO VERIFICADO | NÃO VERIFICADO |
| CEN-59 | CT-10: salvar pela URL uma configuração de outra unidade (grava) | Card (RF-19, CT-10) | recusa, sem gravar | falta usuário restrito a uma unidade | — | NÃO VERIFICADO | NÃO VERIFICADO |

### Tabelas oficiais de CST e cClassTrib (RF-18, RF-25, CA-11) — banco

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-60 | SELECT nº 1: contagem das três tabelas de apoio (`manual`, M1) | Card (CA-11, RF-18) + dev 24/11 e 26/11 | 18 CSTs, 170 `cClassTrib` e 13 créditos presumidos | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |
| CEN-61 | SELECT nº 2 (RN-02): `LEFT(CodigoClassTrib,3) <> CST` (`manual`, M1) | Card (CA-11, RN-02) | volta **vazio** | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |
| CEN-62 | As duas tabelas de IS **deixaram de estar vazias**: a SEFAZ publicou e o dev carregou (`manual`, M1) | dev 24/12 ("a SEFAZ publicou a tabela oficial do IS em 18/12/2026, Informe Técnico 2026.004 … com 5 CSTs e 39 classificações") | `CST_IS` **5** e `ClassTrib_IS` **39** — a premissa da r1 caiu e o RF-25 passa a ser executável (ver CEN-73) | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |
| CEN-63 | A carga roda duas vezes sem duplicar registro e sem mudar os Ids (`manual`, M5) | Card (Task 2, crit. de verificação) + dev 24/11 | contagens iguais depois da segunda execução | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | NÃO VERIFICADO | NÃO VERIFICADO |

### Migração de banco (Task 1) — banco

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-64 | As cinco colunas de IS, com tipo e tamanho (`manual`, M2) | Card (Task 1, D2) | `CSTIS VARCHAR(10)`, `ClassificacaoTributariaIS VARCHAR(10)`, `AliquotaIS DECIMAL(5,2)`, `AdRemIS DECIMAL(15,4)`, `UnidadeTributavelIS VARCHAR(6)` | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |
| CEN-65 | `AdRemIBS` e `AdRemCBS` em `DECIMAL(15,4)` e **nenhum** *check* de teto nas três colunas de ad rem (`manual`, M2) | Card (Task 1, crit. 3 e 4; RN-11) | precisão 15, escala 4, e nenhum `CHECK` citando `AdRem*` com `<= 100` | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |
| CEN-66 | `UnidadeTributavelIBS` e `UnidadeTributavelCBS` existem (`manual`, M2) | Card (Task 1, D3) | as duas presentes | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |
| CEN-67 | `Administracao_CST_IS` e `Administracao_ClassTrib_IS` existem, com a FK de `IdCST` (`manual`, M2) | Card (Task 1, crit. 5) | as duas tabelas e a FK ligando `ClassTrib_IS.IdCST` a `CST_IS.Id` | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |
| CEN-68 | Coluna `TributaIS` (BIT, padrão 0) e o índice único `UQ_FCIRT_IdConfiguracaoImposto` (`manual`, M2) | dev 26/11 (2677) | as duas coisas presentes | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |
| CEN-69 | Regressão da tabela: as demais colunas e *constraints* permanecem como estavam (`manual`, M2) | Card (Task 1, crit. 6) | nenhuma coluna antiga removida ou renomeada; as 3 FKs e os *checks* restantes no lugar | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |
| CEN-70 | O script de migração roda duas vezes seguidas sem erro (`manual`, M6) | Card (Task 1, crit. 1) | termina sem erro e sem alterar a estrutura | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | NÃO VERIFICADO | NÃO VERIFICADO |
| CEN-71 | SELECT nº 4: inconsistência entre a flag e a tabela de reforma (`manual`, M1 e M4) | Card (CA-07, CA-08) | "deve voltar vazio" | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |

### Imposto Seletivo com as tabelas oficiais publicadas (RF-21, RF-22, RF-25) — novo nesta rodada

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-73 | RF-25: carga das tabelas oficiais de IS — contagem e consistência (`manual`, M1) | Card (RF-25) + dev 24/12 | `Administracao_CST_IS` com **5** linhas e `Administracao_ClassTrib_IS` com **39**, cada classificação ligada a um CST existente | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |
| CEN-74 | Todo `cClassTribIS` começa pelos três dígitos do seu CST de IS (`manual`, M1) | Sem fonte — o card escreve a RN-02 só para IBS/CBS; o comentário de 17/11 diz que a tabela de IS é "no mesmo padrão" (hipótese) | a consulta volta **vazia**, como a de IBS/CBS | reteste pontual — fora do foco (banco da r2 não refeito: o PR 788 só acrescentou uma procedure de nota) | — | CONFORME | NÃO VERIFICADO |
| CEN-75 | O modal da lupa do "CST do IS" lista os **5** CSTs, com Código, Descrição e filtro | Card (RF-21, RF-04 como padrão do componente) + dev 24/12 | o modal "Resultado da Pesquisa" abre com os 5 códigos e o campo de filtro reduz a lista | modal do IS com os 5 CSTs, sem filtro nem rodapé — a mesma diferença aceita | P12 | ACEITO (r2 CONF-08) | ACEITO (CONF-08) |
| CEN-76 | O campo do "CST do IS" também aceita o código digitado | dev 24/12 ("Também aceita digitar o código") | digitar o código preenche o campo e dispara a cascata, sem precisar da lupa | "000" + Tab resolve para "000 - Tributação integral" e carrega a classificação | página | CONFORME | CONFORME |
| CEN-77 | CST do IS **000**: a "Classificação Tributária do IS" lista **7** códigos | dev 24/12 (passo 2: "a classificação deve listar 7 códigos") | 7 opções, todas do CST 000 | 7 classificações do 000 | página | CONFORME | CONFORME |
| CEN-78 | Trocar para o CST do IS **200**: a classificação é limpa e passa a listar **15** | dev 24/12 (passo 3) + Card (RF-21, reset ao trocar o CST) | o campo volta a vazio e a lista traz 15 opções do 200 | trocar para 200 volta a "Selecione..." e lista 15 | página | CONFORME | CONFORME |
| CEN-79 | "Salvar" com "Tributa IS" marcado e **sem a classificação do IS** (grava? não) | dev 24/12 (passo 4) + Card (RF-21) | bloqueio com aviso de campo obrigatório; nada gravado | "O preenchimento do campo “Classificação Tributária do IS” é obrigatório.", nada enviado | P13 | CONFORME | CONFORME |
| CEN-80 | Varredura dos 5 CSTs de IS: cada um lista só as suas classificações, somando 39 | Card (RF-21: cascata dependente) + dev 24/12 | a soma das listas dos 5 CSTs é 39, sem código de outro CST em nenhuma | 000 → 7, 200 → 15, 400 → 2, 410 → 11, 550 → 4 = 39, cada uma só do seu CST (nas duas telas) | página | CONFORME | CONFORME |
| CEN-81 | Os três campos de "unidade tributável" (IBS, CBS e IS) viraram lista fechada (r1 FAL-02) | Card (RF-22) + checklist c02a da r1 | os três são `<select>` com `UN`, `KG`, `L`, `M³` e `MWh` | IBS/CBS seguem texto livre e só o IS é select — a mesma diferença aceita | página | ACEITO (r2 CONF-09) | ACEITO (CONF-09) |
| CEN-82 | "Tributa IS" desabilitado no ambiente sem a tabela oficial, com aviso | dev 24/12 ("Se o ambiente não tiver a tabela, o 'Tributa IS' fica desabilitado, com aviso") | o checkbox nasce desabilitado, com o motivo escrito na tela | a homolog tem a tabela oficial; o estado não existe aqui | — | NÃO VERIFICADO | NÃO VERIFICADO |
| CEN-83 | Os **sete** campos de ad rem nascem "0,0000", inclusive ao trocar o tipo de operação monofásica (r1 OBS-02) | dev 24/12 (Observação 05) | os sete em "0,0000", nas quatro opções de tipo monofásico | CST 620, nos quatro tipos monofásicos: os sete ad rem em "0,0000" | página | CONFORME | CONFORME |

### A aba na tela .NET Core (RN-09) — novo nesta rodada

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-84 | .NET Core: checkbox "Nova Reforma Tributária" na aba "INFORMAÇÕES GERAIS", desmarcado | Card (RF-01) | o checkbox aparece junto de "Ativo" e "Gerar Financeiro", desmarcado | checkbox junto de "Ativo" e "Gerar Financeiro", desmarcado no "+ NOVO" | página | CONFORME | CONFORME |
| CEN-85 | .NET Core: marcar exibe a aba "IBS / CBS / IS" e desmarcar oculta, com "ICMS" e "IPI / PIS / COFINS" sempre visíveis | Card (CA-01, CA-02, RF-02) | a aba aparece e some pelo checkbox; as outras três seguem acessíveis nos dois estados | marcar exibe a quarta aba; desmarcar oculta; as outras três seguem | página | CONFORME | CONFORME |
| CEN-86 | .NET Core: topo da aba com CFOP, natureza da operação e unidade de negócio, só leitura | Card (RF-03) | os três exibidos e não editáveis | CFOP, natureza e unidade em `readonly` | P28 | CONFORME | CONFORME |
| CEN-87 | .NET Core: "CST IBS/CBS" com lupa e modal de pesquisa com os **18** CSTs | Card (RF-04, RF-18) | o modal abre com Código, Descrição e filtro, e lista 18 | "SELECIONE O CST IBS/CBS" com filtro e 18 linhas; "reduz" deixa 011 e 200 | P29 | CONFORME | CONFORME |
| CEN-88 | .NET Core: "Classificação Tributária" nasce desabilitada com "Selecione o CST antes" e lista só os do CST escolhido | Card (RF-05, RN-02) | o texto literal no campo desabilitado; escolhido o CST, só os `cClassTrib` dele | "Selecione o CST antes" desabilitado; 000 → 6 do 000 | P28 + página | CONFORME | CONFORME |
| CEN-89 | .NET Core: trocar o CST limpa a classificação já escolhida | Card (CA-03, RF-06) | o campo volta a vazio e a lista troca | 000 → 200 volta a "Selecione..." e lista 56 | página | CONFORME | CONFORME |
| CEN-90 | .NET Core: três linhas (IBS Estadual, IBS Municipal, CBS) com alíquota **digitável** e alíquota efetiva em tempo real | Card (CA-04, RF-07, RF-08) | alíquota 0,10 com 50% de redução exibe 0,05 de alíquota efetiva, sem recarregar a página | 0,10 com 50% → "0,0500%" na digitação | P30 | CONFORME | CONFORME |
| CEN-91 | .NET Core: "carga efetiva total" abaixo das três linhas | Card (RF-09) | a soma das três alíquotas efetivas, recalculada ao digitar | carga 0,9500% com 0,05 + 0,90 | P30 | CONFORME | CONFORME |
| CEN-92 | .NET Core: habilitação condicional por CST — redução (200, 222, 515), diferimento (510, 515), desoneração (400, 410, 550, 830) e monofasia só no 620 | Card (RF-10, RF-11, RF-13, RN-06) + decisão do testador na r1 (CONF-03) | o mesmo comportamento medido na legada, CST a CST | varredura de 15 CSTs igual à legada: redução 200/222/515, diferimento 510/515, desoneração 400/410/550/830, monofásico só no 620 | página | CONFORME | CONFORME |
| CEN-93 | .NET Core: bloco "Crédito Presumido" com código por lupa e "% do crédito", em IBS e CBS | Card (RF-12) | os dois campos nos dois painéis, com a lupa filtrando pelo tributo | "SELECIONE O CRÉDITO PRESUMIDO IBS" com 10 e "… CBS" com 11, os mesmos códigos da legada | página | CONFORME | CONFORME |
| CEN-94 | .NET Core: bloco de IS completo, com o aviso de 2027 literal | Card (CA-14, CA-17, RF-20 a RF-23) | checkbox desmarcado, bloco com CST (lupa), classificação, ad valorem, ad rem, unidade em lista fechada e o aviso "O Imposto Seletivo entra em vigor em 2027. Os campos são cadastrados agora e ainda não são enviados na nota." | bloco completo, aviso literal, unidade em lista fechada | P31 | CONFORME | CONFORME |
| CEN-95 | .NET Core: gravar uma configuração com reforma e reabrir campo a campo (grava) | Card (CA-07, CA-13, CT-01, RF-14) | aviso de sucesso e, reaberto, todos os campos como digitados | 805 "QA 2674 R3 NET" gravada ("SUCESSO — Configuração de imposto cadastrada com sucesso.") e relida campo a campo | P34, P35 | CONFORME | CONFORME |
| CEN-96 | .NET Core: ad rem "1.234,5678" em IBS, CBS e IS, gravado e relido (grava) | Card (CA-16, CT-12, RN-11) | os três voltam íntegros, sem truncar em 100 nem perder casas | ad rem do IS "1234,5678" relido; IBS/CBS pelo CONF-10 | P35 | CONFORME | CONFORME |
| CEN-97 | .NET Core: obrigatórios da aba barram o "Salvar" (grava? não) | Card (CT-06, RF-04, RF-05) | bloqueio com aviso de campo obrigatório, no padrão da tela nova; nada gravado | faixa "ATENÇÃO" com "O preenchimento do campo “CST IBS/CBS” é obrigatório." e "… “Classificação Tributária” é obrigatório." juntos; nada enviado | P32 | CONFORME | CONFORME |
| CEN-98 | .NET Core: a linha do grid de uma configuração com reforma expande com "Código Situação Tributária" e "Classificação Tributária" | Card (CA-09, RF-16) + Testador | as duas colunas **junto com** ICMS/IPI/PIS/COFINS; as demais linhas seguem como antes | a 797 expande com as duas tabelas juntas — **r2 FAL-05 corrigida** | P25 | FALHA (r2 FAL-05) | CONFORME |
| CEN-99 | .NET Core: modo "Visualizar" abre a aba com **todos** os campos bloqueados | Card (CA-10, RF-17) | nada editável na aba, inclusive lupas e o checkbox de IS | "Visualizar" da 797: 32 campos na aba, nenhum editável, só "FECHAR" | P26, P27 | CONFORME | CONFORME |
| CEN-100 | .NET Core: desmarcar "Nova Reforma Tributária" e salvar (grava) | Card (CA-08, CT-05) + decisão do testador na r1 (CONF-06) | salva, a aba some e a flag vai a 0; o registro de reforma é mantido, como aceito na r1 | desmarcar e salvar: "atualizada com sucesso.", a 805 expande só com ICMS/IPI/PIS/COFINS e, remarcada, traz CST 200, 1,23 e IS — a mesma diferença aceita | página | ACEITO (r2 CONF-06) | ACEITO (CONF-06) |
| CEN-101 | .NET Core: configuração **sem** reforma continua salvando como antes (grava) | Card (CA-12, CT-08) | comportamento idêntico ao de hoje; nenhum registro criado na tabela de reforma | 140 salva sem mudança: "atualizada com sucesso." | página | CONFORME | CONFORME |
| CEN-102 | .NET Core: excluir a configuração de reforma criada no teste (grava) | Card (CT-07, RN-07) | confirmação, exclusão sem erro de FK e a linha de reforma cai pelo cascade | "Deseja realmente excluir esta configuração de imposto?" → "EXCLUIR" → "… excluída com sucesso."; a 805 sai da listagem | P36 | CONFORME | CONFORME |
| CEN-103 | .NET Core: transversal das telas novas na tela de Configuração de Impostos | Padrão (decisões do time: filtros sempre visíveis, "Total: N registro(s)", paginação, moeda numa linha, sair sem salvar) | a tela segue os padrões já decididos para as telas novas | filtros visíveis, "Total: 2 registro(s)", avisos "SUCESSO / ATENÇÃO", "CANCELAR" fecha direto | P25 | CONFORME | CONFORME |

### Regressão fiscal (CT-09, CT-13, RN-08, RN-10) — ampliada pelo cálculo da nota entregue em 24/12

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-72 | Emitir e transmitir uma NF-e com o CFOP da configuração de reforma, com IS cadastrado (`manual`, M7 — transmite à SEFAZ) | Card (CT-13, RN-10) + dev 24/12 ("O Imposto Seletivo continua sendo só cadastro: ainda não vai para o XML nem para o DANFE") | XML **sem** o grupo de IS | bate. O XML da NF-e 22.181 **não tem grupo de Imposto Seletivo**: nenhum `IS` no imposto dos itens e nenhum `ISTot`. No DANFE, "VALOR DO IMPOSTO SELETIVO" sai em branco. A 309 tinha o IS cadastrado desde a r2 (3,50%, ad rem 1234,5678, KG) e não foi editada pelo agente nesta rodada; o print do M2.1 não veio | P39 e `anexos-testador/M2.2-xml-envio-nf22181-cfop5101-marcado.xml` (testador, M2.2) | CONFORME | CONFORME |
| CEN-117 | O **DANFE** da nota do CEN-104 (FRAN PLUS, CFOP marcado) mostra o IBS/CBS do XML sem somar ao total (`manual`, M2). **Reapontado em 31/12 da nota do Regime Normal para a do Simples, pelo PR 794** | PR 794 (plano, seção 2, "Regra definida com o Matheus em 31/12/2026") + testador 31/12 ("Houve um ajuste de regra pq o desenvolvedor tinha feito errado"): "leiaute novo com os preços do XML" + dev 31/12 (card 2072, id 3424963): "Até lá, aparece nos quadros e o total não muda" | quadros de IBS/CBS com as alíquotas e os valores do XML (R$ 0,10 e R$ 0,90) e "VALOR TOTAL DA NOTA" R$ 100,00. Leiaute (canhoto, fatura, rótulos) é do card 2072 — fora | bate. DANFE da NF-e 22.181 no leiaute novo: quadro "TOTAL DO IBS / CBS / IS" com "VALOR DA CBS" **0,72**, "VALOR DO IBS UF" **0,08** e "VALOR DO IBS MUNICÍPIO" 0,00, iguais ao XML; nos itens, as colunas de bases, alíquotas (CBS 0,90%, IBS UF 0,10%, IBS MUN 0,00%) e valores; "VALOR TOTAL DA NOTA" **79,64** = "VALOR TOTAL DOS PRODUTOS" 79,64 — o imposto aparece nos quadros e o total não muda | P39 e `anexos-testador/M2.2-danfe-nf22181-cfop5101-marcado.pdf` (testador, M2.2) | CONFORME | CONFORME |
| CEN-118 | O **contas a receber** da nota do CEN-104 (FRAN PLUS, CFOP marcado) (`manual`, M2). **Reapontado em 31/12 para a nota do Simples, pelo PR 794** | PR 794 (plano, seção 2, "Regra definida com o Matheus em 31/12/2026") + testador 31/12 ("Houve um ajuste de regra pq o desenvolvedor tinha feito errado"): "Soma ao total (`vNFTot`), à fatura e ao contas a receber" só a partir de 01/03/2027 | título (ou soma das parcelas) e duplicata de R$ 100,00, **sem** o IBS/CBS | bate. No Contas a Receber, o título **22181/A** (FRANPLUS, cliente 12846 FRANCA PLUS COMERCIO DE COSMETICOS LTDA, emissão 31/12/2026, vencimento 10/01/2027) é de **79,64**, situação PENDENTES — igual à duplicata 001 do DANFE e ao `vPag` do XML, sem o IBS (0,08) e a CBS (0,72) | P40 e P39 (testador, M2.2) | CONFORME | CONFORME |
| CEN-119 | Nota que já tem contas a receber (Venda do tipo Nota Fiscal ou OS), com CFOP marcado: a transmissão é bloqueada com aviso (`manual`) | dev 29/12 + dev 30/12 (id 3424283: "fazer uma Venda do tipo Nota Fiscal com CFOP marcado e depois transmitir") × plano do PR 788 ("A partir de 01/03/2027, nota marcada dessas telas é bloqueada na transmissão") | **reavaliado em 31/12, antes de executar:** pela regra nova a trava só existe a partir de 01/03/2027 — em 2026 a nota da Venda transmite normalmente, sem somar o IBS/CBS. Só se mede com a data antecipada pelo dev | só com a data antecipada pelo dev (regra de 31/12) | — | NÃO VERIFICADO | NÃO VERIFICADO |
| CEN-104 | NF-e em **2026** da **FRAN PLUS (Simples Nacional)**, CFOP **5101 marcado** (configuração 309), um produto de R$ 100,00 sem outros valores (`manual`, M2 — transmite à SEFAZ). **Esperado reescrito de novo em 31/12, antes de executar, pelo PR 794** | PR 794 (plano, seção 2, "Regra definida com o Matheus em 31/12/2026") + testador 31/12 ("Houve um ajuste de regra pq o desenvolvedor tinha feito errado"): Simples com CFOP marcado, até 28/02/2027 — "Alíquotas do cadastro no XML, sem somar; leiaute novo com os preços do XML". Substitui o dev 31/12 12:55 ("Simples e MEI: a nota sai sem IBS/CBS") | nota autorizada; no XML, o grupo `IBSCBS` do item com CST 000, `cClassTrib` 000001 e as alíquotas do cadastro (IBS UF 0,10% → R$ 0,10; IBS Mun 0,00%; CBS 0,90% → R$ 0,90) e o `IBSCBSTot`; `vNF` **R$ 100,00** — o IBS/CBS **não** soma | bate. NF-e **22.181** (FRAN PLUS, `CRT` 1, CFOP 5101 da 309, `dhEmi` 2026-12-31 15:28, `finNFe` 1), autorizada (protocolo 135260012022295). O testador usou três produtos em vez de um de R$ 100,00 (29,19 + 31,80 + 18,65 = R$ 79,64) — o esperado se aplica igual: alíquotas do cadastro em cada item e total = produtos. Os três itens trazem o grupo `IBSCBS` com `CST` 000, `cClassTrib` 000001, `pIBSUF` 0.1000, `pIBSMun` 0.0000 e `pCBS` 0.9000; valores conferidos item a item (29,19 → IBS UF 0,03 e CBS 0,26; 31,80 → 0,03 e 0,29; 18,65 → 0,02 e 0,17). O `IBSCBSTot` fecha em base 79.64, `vIBSUF` **0.08**, `vIBSMun` 0.00 e `vCBS` **0.72**. **Não há `vNFTot`** (na r2, com a soma, ele vinha 101.00); `vNF` **79.64** e `vPag` 79.64 — o IBS/CBS não somou | P39 e `anexos-testador/M2.2-xml-envio-nf22181-cfop5101-marcado.xml` (testador, M2.2) | CONFORME | CONFORME |
| CEN-105 | NF-e em **2026** da FRAN PLUS (Simples) com CFOP **não marcado** (a segunda 5101, "VENDA DE PRODUÇÃO P/ NÃO CONTRIBUINTE") (`manual`, M2). **Esperado reescrito de novo em 31/12, antes de executar, pelo PR 794** | PR 794 (plano, seção 2, "Regra definida com o Matheus em 31/12/2026") + testador 31/12 ("Houve um ajuste de regra pq o desenvolvedor tinha feito errado"): CFOP não marcado — "Sem IBS/CBS, leiaute atual" | nota autorizada; XML **sem** o grupo `IBSCBS` e sem `IBSCBSTot` (nem o informativo de 0,10%/0,90%); total R$ 100,00; DANFE no leiaute atual | bate. O testador usou outra massa, como na r2: em vez da segunda configuração 5101, **desmarcou "Nova Reforma Tributária" na própria 309** ("Apenas tirei a marcação do campo Nova Reforma Tributária") — a condição do cenário é a mesma (CFOP não marcado na emissão), com o controle de ser a mesma configuração e o mesmo cliente da NF-e 22.181. NF-e **22.182** (FRAN PLUS, `CRT` 1, CFOP 5101, `dhEmi` 2026-12-31 15:38), autorizada (protocolo 135260012022414), três produtos (6,95 + 15,90 + 18,65 = R$ 41,50). No XML, **nenhum** `IBSCBS` nos itens, nem `IBSCBSTot`, `vNFTot`, `infAdFisco` ou grupo de IS — e também nenhum `pIBSUF`/`pCBS`: o informativo de 0,10%/0,90% não aparece. `vNF` **41.50** = `vProd`, `vPag` 41.50. O DANFE sai no **leiaute atual** (sem o quadro de IBS/CBS/IS, com a linha "FATURA Número … Valor Orig. 41,50" e o canhoto no rodapé), "TOTAL DA NOTA" e duplicata 001 **41,50**. O esperado dizia R$ 100,00 porque supunha um produto de R$ 100,00; o que ele mede é total = produtos | P41 e `anexos-testador/M2.3-xml-envio-nf22182-cfop5101-sem-reforma.xml` (testador, M2.3) | CONFORME | CONFORME |
| CEN-106 | O CST **620** não sai no grupo comum do IBS/CBS, em qualquer data (`manual`, M7) | dev 24/12 ("O CST 620 deixou de sair no grupo comum do IBS/CBS, em qualquer data. O grupo monofásico ainda não é gerado") | o XML não traz o grupo comum de IBS/CBS para o item com CST 620, e também não traz o monofásico | só a partir de 01/03/2027 ou com a data antecipada pelo dev | — | NÃO VERIFICADO | NÃO VERIFICADO |
| CEN-107 | A base de cálculo passou a considerar frete, seguro, outras despesas e desconto, e a retirar ICMS, PIS e COFINS (`manual`, M7) | dev 24/12 — que escreve "Essa regra ainda depende de confirmação do fiscal" (sem fonte fechada) | a base do IBS/CBS no XML reflete a fórmula nova (hipótese — sem o aval do fiscal, divergência é pergunta) | só a partir de 01/03/2027 ou com a data antecipada pelo dev; e depende do fiscal | — | NÃO VERIFICADO | NÃO VERIFICADO |
| CEN-121 | NF-e em **2026** de emitente do **Regime Normal**, CFOP **marcado** com IBS UF 0,10, IBS Mun 0,00 e CBS 0,90 no cadastro, um produto de R$ 100,00 sem outros valores (`manual`, M1 — transmite à SEFAZ) | PR 794 (plano, seção 2, "Regra definida com o Matheus em 31/12/2026") + testador 31/12 ("Houve um ajuste de regra pq o desenvolvedor tinha feito errado"): Regime Normal com CFOP marcado, até 28/02/2027 — "Alíquotas do cadastro no XML, sem somar" | nota autorizada; no XML, o grupo `IBSCBS` com o CST, a `cClassTrib` e as alíquotas do cadastro (IBS UF R$ 0,10, CBS R$ 0,90); `vNF` R$ 100,00 e duplicata/`vPag` R$ 100,00 — o IBS/CBS **não** soma | sem emitente do Regime Normal configurado na homolog — a unidade ainda não tem as informações fiscais (testador, 31/12) | — | — | NÃO VERIFICADO |
| CEN-122 | NF-e em **2026** do mesmo emitente do Regime Normal com CFOP **não marcado** (`manual`, M1). **Esperado reescrito em 31/12, antes de executar, pelo PR 794** | PR 794 (plano, seção 2, "Regra definida com o Matheus em 31/12/2026") + testador 31/12 ("Houve um ajuste de regra pq o desenvolvedor tinha feito errado"): "o informativo de 0,10%/0,90% deixou de existir" + seção 2: CFOP não marcado — "Sem IBS/CBS, leiaute atual". O plano avisa: "Regime Normal sem o grupo IBS/CBS: rejeição 1115 … já ativa na SEFAZ de homologação" | XML **sem** o grupo `IBSCBS`, total R$ 100,00, DANFE no leiaute atual — ou rejeição 1115 da SEFAZ de homologação, que o plano já assume como limite conhecido (não é falha deste card) | sem emitente do Regime Normal configurado na homolog — a unidade ainda não tem as informações fiscais (testador, 31/12) | — | — | NÃO VERIFICADO |
| CEN-123 | Nota **mista** do Regime Normal: um item com CFOP marcado e outro não (`manual`, M1) | PR 794 (plano, seção 2, "Regra definida com o Matheus em 31/12/2026") + testador 31/12 ("Houve um ajuste de regra pq o desenvolvedor tinha feito errado"): "Nota com os dois tipos de CFOP: um item marcado basta para o leiaute novo, e só os marcados somam" + dev 31/12 (card 2072, id 3424963) ("com os dois tipos de item") | o item marcado leva o `IBSCBS` com as alíquotas do cadastro, o outro sai **sem** o grupo (ou rejeição 1115, limite conhecido do plano); total = soma dos produtos (nada soma em 2026); DANFE no leiaute novo | sem emitente do Regime Normal configurado na homolog — a unidade ainda não tem as informações fiscais (testador, 31/12) | — | — | NÃO VERIFICADO |
| CEN-124 | Nota **agrupada** do Regime Normal com CFOP marcado (`manual`, M1) | plano do PR 788 ("Agrupamento de itens: copiava os itens sem a configuração de imposto, e o IBS/CBS da nota agrupada se perdia. Corrigido") + dev 31/12 (card 2072, id 3424963) ("nota agrupada") | o XML da nota agrupada traz o `IBSCBS` do item como na nota não agrupada | sem emitente do Regime Normal configurado na homolog — a unidade ainda não tem as informações fiscais (testador, 31/12) | — | — | NÃO VERIFICADO |
| CEN-125 | A partir de 01/03/2027 o IBS/CBS **soma** ao total, à fatura e ao contas a receber — com a data antecipada pelo dev na homolog (`manual`) | dev 31/12 (card 2072, id 3424963): "Quando terminar, me avise que eu antecipo a data na homologação para você conferir o imposto somado ao total e ao contas a receber" | com a data antecipada, a nota do CEN-121 sai com total, duplicata e título = produtos + IBS + CBS | aguarda o dev antecipar a data na homolog, depois das notas de M1 | — | — | NÃO VERIFICADO |
| CEN-132 | NF-e em 2026 de emitente **MEI** (CRT 4) com CFOP **marcado** (`manual`) — **novo, pelo PR 794** | PR 794 (plano, seção 2, "Regra definida com o Matheus em 31/12/2026") + testador 31/12 ("Houve um ajuste de regra pq o desenvolvedor tinha feito errado"): MEI — "Sem IBS/CBS, leiaute atual; a marcação é ignorada" | XML sem o grupo `IBSCBS`, total R$ 100,00, DANFE no leiaute atual | não executado nesta rodada: o testador respondeu "MEI tem cliente, porém REGIME normal não tem ainda" e decidiu encerrar a r3 sem as notas que faltam (31/12) — fica para a próxima rodada, junto com o Regime Normal | — | — | NÃO VERIFICADO |
| CEN-133 | Transmitir uma NF-e com CFOP **marcado** cuja configuração está **inativa** (`manual`, M2.4 — grava na configuração) — **novo, pelo PR 794** | PR 794 (plano, seção 2): "CFOP marcado com o cadastro inativo ou sem CST bloqueia a transmissão, com a lista dos CFOPs" | a transmissão é barrada com aviso que cita o CFOP 5101; a nota não vai à SEFAZ | M2.4 (opcional) não executado: o testador decidiu encerrar a r3 (31/12) | — | — | NÃO VERIFICADO |
| CEN-134 | `infAdFisco` da nota do CEN-104 (`manual`, M2) — **novo, pelo PR 794** | PR 794 (plano, seção 3): "`infAdFisco` com o aviso de valores comerciais, só na NF-e com imposto cobrado" | em 2026 (imposto não cobrado) o XML **não** traz o aviso de valores comerciais em `infAdFisco` | bate. O XML da NF-e 22.181 **não tem** `infAdFisco`; o `infCpl` traz só o texto do Simples e o total aproximado de tributos do IBPT, sem aviso de valores comerciais | P39 e `anexos-testador/M2.2-xml-envio-nf22181-cfop5101-marcado.xml` (testador, M2.2) | — | CONFORME |

### Bloqueio de CSTs na tela (entrega de 29/12) — novo nesta rodada

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-109 | Legada: "Salvar" o 797 com o CST **620** (grava? não — deve barrar) | dev 29/12 | aviso na tela e nada gravado; reaberto, o 797 segue com o CST 200 | legada, 804 com 620: "O CST 620 ainda não pode ser usado: o sistema não gera a nota fiscal com ele. Escolha outro CST.", nada enviado | P23 | CONFORME | CONFORME |
| CEN-110 | Legada: a mesma trava nos CSTs **515, 800, 810 e 811**, um por vez (grava? não) | dev 29/12 | os quatro barram com aviso; nada gravado | 515, 800, 810 e 811: o mesmo aviso, cada um com o seu número; nada enviado | página | CONFORME | CONFORME |
| CEN-111 | .NET Core: "SALVAR" com o CST **620** (grava? não) | dev 29/12 ("no legado e no .NET Core") | faixa "ATENÇÃO" com o aviso e nada gravado | .NET Core, 620: faixa "ATENÇÃO" com o mesmo texto; nada enviado | P33 | CONFORME | CONFORME |
| CEN-112 | .NET Core: a mesma trava nos CSTs **515, 800, 810 e 811** (grava? não) | dev 29/12 | os quatro barram com aviso; nada gravado | 515, 800, 810 e 811 iguais; nada enviado | página | CONFORME | CONFORME |
| CEN-113 | Os vizinhos da lista continuam salvando: **510** (vizinho do 515) e **830** (vizinho do 800/810/811) no 797, na legada, e depois volta ao 200 (grava) | Modelo (cadastro: a regra nova não pode barrar o que não está nela) + dev 29/12 (a lista é fechada em cinco) | os três salvam com "Configuração de Imposto editada com sucesso!" e, reaberto, o CST é o salvo | 804 salva com 510 e com 830 ("editada com sucesso!"), relida com o CST salvo; depois volta ao 200 | página | CONFORME | CONFORME |
| CEN-114 | Trocar de um CST barrado para um permitido destrava o "Salvar", sem recarregar a tela (grava) | Modelo (cadastro: a tela não pode deixar o usuário num estado de que ele não consegue sair salvando) | escolhido o 620 e barrado, trocar para o 000 e salvar grava normalmente | barrado no 811, trocado para 000: salva e relê 000, sem recarregar | página | CONFORME | CONFORME |
| CEN-115 | .NET Core: cadastro novo com reforma e CST permitido grava e relê inteiro — refaz o CEN-95, que tinha gravado com o 620 (grava; o registro "QA 2674 R2 NET2" é excluído no fim) | Card (CA-07, CA-13, CT-01) | "SUCESSO — Configuração de imposto cadastrada com sucesso." e, reaberto, todos os campos como digitados | 805 com 200/200001 gravada e relida inteira | P34, P35 | CONFORME | CONFORME |
| CEN-116 | O que o bloqueio faz com o que o card manda cadastrar no 620 e no 515: monofasia (RF-13, CA-06, CT-04) e os ad rem de IBS e CBS acima de R$ 100,00 (CA-16, CT-12), que **só aparecem com o 620** | Card (RF-13, CA-06, CT-04, CA-16, CT-12) × dev 29/12 | **hipótese**: a tela ainda abre os campos ao escolher o 620, mas não há como gravá-los — o card e o dev se contradizem, e o desfecho é pergunta (CONF), não falha | 620 continua aceito na escolha, abre o monofásico e barra no "Salvar" — a mesma diferença aceita | P08, P23, P33 | ACEITO (r2 CONF-10) | ACEITO (CONF-10) |
| CEN-120 | Remedir no build de 29/12 os dois achados abertos da r2: r2 FAL-04 (legada, CST apagado grava o antigo) e r2 FAL-05 (o detalhe do grid sem ICMS/IPI/PIS/COFINS) | Reteste (a entrega pode ter mexido no vizinho) | os dois continuam como foram registrados — o dev não os conhecia | as duas falhas da r2 corrigidas no build de 31/12 (CEN-50, CEN-98, CEN-108) | P17, P20, P25 | FALHA (r2 FAL-05) | CONFORME |

### Ajustes da r2 e vizinhos (PR 783, entrega de 30/12) — novo nesta rodada

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-126 | Legada, **"+ NOVO"**: apagar o "CST" do IBS/CBS e salvar (grava? não — deve barrar) — a r2 FAL-04 só foi medida no "Editar" | dev 30/12 (id 3424283: "Vale para Novo e Editar") | a Classificação é limpa e o "Salvar" barra com "Informe o CST do IBS/CBS."; nada gravado | legada, "NOVO": apagar o CST limpa a Classificação; "Salvar" barra com "Informe o CST do IBS/CBS." | P05 | — | CONFORME |
| CEN-127 | Legada: passar pelo campo "CST" (entrar e sair com Tab) **sem alterar** não limpa a "Classificação Tributária" | dev 30/12 ("Passar pelo campo CST sem alterar não limpa mais a Classificação Tributária") + Modelo (cadastro: a tela não perde o que o usuário não mexeu) | a Classificação continua a mesma | entrar e sair do CST com Tab (duas vezes, no "NOVO" e no "Editar"): a Classificação segue "000001"/"200001" | P04 | — | CONFORME |
| CEN-128 | Legada: apagar o código do **crédito presumido** de IBS e de CBS e salvar grava vazio (grava) | dev 30/12 ("apagar o código e salvar deve gravar vazio") | "Configuração de Imposto editada com sucesso!" e, reaberto, os dois códigos vazios | apagar os dois códigos e salvar: "editada com sucesso!"; reaberta, os campos mostram "0" — o mesmo que a 797, que nunca teve crédito. Os percentuais 10,00 e 20,00 ficaram gravados (OBS-04) | P21 | — | CONFORME |
| CEN-129 | Legada: editar uma configuração com crédito presumido e salvar **sem mexer** nele mantém o código (grava) | dev 30/12 ("salvar sem mexer nele deve manter o código") | reaberto, os dois códigos como estavam | salvar sem mexer: reaberta, os dois códigos "1" e os percentuais 10,00 / 20,00 | P19 | — | CONFORME |
| CEN-130 | .NET Core: a descrição do **CFOP** do cabeçalho da aba aparece inteira, abaixo do campo, também no "Visualizar" (r2 OBS-01) | dev 30/12 ("a descrição do CFOP … aparece[m] inteira[s] abaixo do campo, também no Visualizar") | em 1920×1080, o texto inteiro do CFOP legível, sem corte, em "Editar" e em "Visualizar" | "Venda de produção do estabelecimento quando o produto esteja sujeito ao regime de substituição tributária" inteira abaixo do campo, no "Editar" e no "Visualizar" — r2 OBS-01 resolvida | P26, P35 | OBS (r2 OBS-01) | CONFORME |
| CEN-131 | .NET Core: a **Classificação Tributária** escolhida (IBS/CBS e IS) aparece inteira abaixo do campo, também no "Visualizar" (r2 RESP-01) | dev 30/12 (idem) | em 1920×1080, o texto inteiro das duas classificações abaixo dos campos; tablet e celular reconferidos na `qa-responsividade` | "200001 - Serviços de transporte … zonas de processamento de exportação" (151 caracteres) inteira abaixo do select; a do IS também ("000001 - Primeiro fornecimento de bem") — r2 RESP-01 a reconferir na responsividade | P26, P27 | RESP (r2 RESP-01) | CONFORME |

## Evidências

<!-- Um bloco por estado ou ação, com os prints dele. Prints: PNN-homolog-<estado>.png; o padrão a seguir (outra tela
nova que já o segue), PNN-padrao-<estado>.png. O print da triagem (TNN-legado-…) é citado na triagem.md. Modelo:

### P04 — <estado ou ação: ex. salvar sem vendedor>

| Homolog |
|---|
| ![P04 homolog](prints/P04-homolog-salvar-sem-vendedor.png) |
-->

Prints desta rodada (todos do agente, pelo Playwright, em 1920×1080):

- ![P01 — homolog legado novo reforma desmarcada](prints/P01-homolog-legado-novo-reforma-desmarcada.png)
- ![P02 — homolog legado aba ibscbs novo](prints/P02-homolog-legado-aba-ibscbs-novo.png)
- ![P03 — homolog legado modal cst ibscbs](prints/P03-homolog-legado-modal-cst-ibscbs.png)
- ![P04 — homolog legado tab no cst mantem classificacao](prints/P04-homolog-legado-tab-no-cst-mantem-classificacao.png)
- ![P05 — homolog legado novo cst apagado barrou](prints/P05-homolog-legado-novo-cst-apagado-barrou.png)
- ![P06 — homolog legado cst 220 sem classificacao](prints/P06-homolog-legado-cst-220-sem-classificacao.png)
- ![P07 — homolog legado sem classificacao barrou](prints/P07-homolog-legado-sem-classificacao-barrou.png)
- ![P08 — homolog legado cst620 monofasico](prints/P08-homolog-legado-cst620-monofasico.png)
- ![P09 — homolog legado calculo reducao](prints/P09-homolog-legado-calculo-reducao.png)
- ![P10 — homolog legado calculo diferimento 515](prints/P10-homolog-legado-calculo-diferimento-515.png)
- ![P11 — homolog legado bloco is](prints/P11-homolog-legado-bloco-is.png)
- ![P12 — homolog legado modal cst is](prints/P12-homolog-legado-modal-cst-is.png)
- ![P13 — homolog legado is sem classificacao barrou](prints/P13-homolog-legado-is-sem-classificacao-barrou.png)
- ![P14 — homolog legado lupa credito presumido ibs](prints/P14-homolog-legado-lupa-credito-presumido-ibs.png)
- ![P15 — homolog legado qa2674r3 preenchido](prints/P15-homolog-legado-qa2674r3-preenchido.png)
- ![P16 — homolog legado qa2674r3 salvou](prints/P16-homolog-legado-qa2674r3-salvou.png)
- ![P17 — homolog legado grid detalhe duas tabelas](prints/P17-homolog-legado-grid-detalhe-duas-tabelas.png)
- ![P18 — homolog legado qa2674r3 reaberto](prints/P18-homolog-legado-qa2674r3-reaberto.png)
- ![P19 — homolog legado credito mantido apos salvar](prints/P19-homolog-legado-credito-mantido-apos-salvar.png)
- ![P20 — homolog legado editar cst apagado barrou](prints/P20-homolog-legado-editar-cst-apagado-barrou.png)
- ![P21 — homolog legado credito apagado gravou vazio](prints/P21-homolog-legado-credito-apagado-gravou-vazio.png)
- ![P22 — homolog legado visualizar bloqueado](prints/P22-homolog-legado-visualizar-bloqueado.png)
- ![P23 — homolog legado cst620 bloqueado](prints/P23-homolog-legado-cst620-bloqueado.png)
- ![P24 — homolog legado reforma remarcada](prints/P24-homolog-legado-reforma-remarcada.png)
- ![P25 — homolog netcore grid detalhe duas tabelas](prints/P25-homolog-netcore-grid-detalhe-duas-tabelas.png)
- ![P26 — homolog netcore visualizar cfop e classificacao](prints/P26-homolog-netcore-visualizar-cfop-e-classificacao.png)
- ![P27 — homolog netcore visualizar bloco is](prints/P27-homolog-netcore-visualizar-bloco-is.png)
- ![P28 — homolog netcore aba ibscbs novo](prints/P28-homolog-netcore-aba-ibscbs-novo.png)
- ![P29 — homolog netcore modal cst](prints/P29-homolog-netcore-modal-cst.png)
- ![P30 — homolog netcore calculo](prints/P30-homolog-netcore-calculo.png)
- ![P31 — homolog netcore bloco is](prints/P31-homolog-netcore-bloco-is.png)
- ![P32 — homolog netcore obrigatorios](prints/P32-homolog-netcore-obrigatorios.png)
- ![P33 — homolog netcore cst620 bloqueado](prints/P33-homolog-netcore-cst620-bloqueado.png)
- ![P34 — homolog netcore qa2674r3net salvou](prints/P34-homolog-netcore-qa2674r3net-salvou.png)
- ![P35 — homolog netcore qa2674r3net reaberto](prints/P35-homolog-netcore-qa2674r3net-reaberto.png)
- ![P36 — homolog netcore excluir confirmacao](prints/P36-homolog-netcore-excluir-confirmacao.png)
- ![P37 — homolog legado excluir confirmacao](prints/P37-homolog-legado-excluir-confirmacao.png)
- ![P38 — homolog netcore cst200 reducao 50 relida](prints/P38-homolog-netcore-cst200-reducao-50-relida.png)
- ![P39 — homolog danfe nf22181 simples cfop marcado](prints/P39-homolog-danfe-nf22181-simples-cfop-marcado.png)
- ![P40 — homolog contas receber titulo 22181](prints/P40-homolog-contas-receber-titulo-22181.png)
- ![P41 — homolog danfe nf22182 simples sem reforma](prints/P41-homolog-danfe-nf22182-simples-sem-reforma.png)

## Histórico

- 2026-12-31 — validação aberta por matheus-nascimento.
- 2026-12-31 — `git fetch` aqui e no qa-gcpro: as duas `main` em dia com o remoto.
- 2026-12-31 — card 2674 relido (só leitura): texto sem mudança desde a r2. Entregas novas: PR **783** ("ajustes
  da rodada 2", merge na `homolog` em 31/12 01:23 — detalhe da linha com as duas tabelas, CST e crédito presumido
  apagados, CFOP e Classificação inteiros abaixo do campo) e PR **788** ("novo cálculo de imposto ibscbs", merge em
  31/12 02:14). Comentário do dev no 2674 (id 3424283, 30/12) e no **2072** (id 3424963, 31/12 12:55), este com a
  regra nova do cálculo — confirmada pelo testador ("Fizemos alguma atualização na regra"; "ele comentou no card
  2072 … que é em conjunto com esse do IBS/CBS/IS").
- 2026-12-31 — esperados reescritos **antes de executar**, pela regra de 31/12: CEN-104 (Simples com CFOP marcado
  passa a sair **sem** IBS/CBS — na r2 deu R$ 101,00, pela regra de 29/12), CEN-105, CEN-117, CEN-118 (o IBS/CBS não
  soma ao total nem ao contas a receber antes de 01/03/2027) e CEN-119 (a trava de contas a receber só existe a
  partir de 01/03/2027). Cenários novos: CEN-121 a CEN-125 (nota do Regime Normal, não marcada, mista, agrupada e a
  soma com a data antecipada) e CEN-126 a CEN-131 (ajustes do PR 783 e vizinhos). O leiaute do DANFE é do card 2072
  e fica fora.
- 2026-12-31 — respostas do dev às observações da r2: **OBS-03** — "o campo fica em branco de propósito nesta fase
  … Nada a fazer neste card" (fechada); **OBS-02** — caminho indicado ("Venda do tipo Nota Fiscal com CFOP marcado e
  depois transmitir"), mas a regra de 31/12 adia a trava para 01/03/2027 (CEN-119). O dev também pede ao testador
  que atualize o texto do card (RF-10, RF-13, CA-06, CT-04, CA-16 e CT-12) — escrita em campo do card, que não é do
  QA.
- 2026-12-31 — Playwright: homolog .NET Core (admin1, 1920×1080), login e "Configurações de Impostos" → "BUSCAR".
  Só leitura. A 797 ("QA 2674 R2", CFOP 5401, LOJA) **não está mais na base** (busca pelo CFOP 5401 vazia nas três
  unidades do usuário) — **corrigido às 13:26**: a busca tinha rodado só na unidade 1; na unidade 2 (L A MASO ME, a
  "LOJA" da sessão) a 797 está lá. A FRAN PLUS não está entre as unidades do `admin1` na .NET Core. Uma varredura que
  expandia as linhas da grid foi interrompida pelo testador no meio — só cliques de expandir e de paginação, nada
  gravado.
- 2026-12-31 — decisões do testador: **OK para os testes que gravam** (criar e editar "QA 2674 R3" na legada e
  "QA 2674 R3 NET" na .NET Core, excluídas no fim; salvar a 140 sem mudar nada) e **escopo "telas inteiras"** — todos
  os cenários de tela reconferidos nas duas telas; os de banco da r2 (CEN-55, CEN-60 a CEN-71, CEN-73, CEN-74) não
  são refeitos ("reteste pontual — fora do foco": o PR 788 só acrescentou uma procedure de nota). Passo a passo M1
  (Regime Normal) e M2 (Simples) enviados.
- 2026-12-31 13:08–13:58 — Playwright, **legada** (`homologlegado`, admin1, LOJA, 1920×1080): todos os cenários de
  tela da legada. **Gravou:** criou a **804** ("QA 2674 R3", CFOP 5401, LOJA) com reforma, CST 200/200001, alíquotas
  1,23 / 4,56 / 7,89, crédito presumido 1/10,00 e 1/20,00 e IS 000/000001, 3,50, 1234,5678, KG; editou-a várias vezes
  (crédito mantido, crédito apagado, CSTs 000, 510, 830 e 200, IS e reforma desmarcados); salvou a **140** sem mudar
  nada; **excluiu a 804** no fim (CEN-54). Os "Salvar" que deviam barrar rodaram com o envio bloqueado (nenhum pedido
  ao servidor, fora a telemetria do Application Insights).
- 2026-12-31 13:25–14:05 — Playwright, **.NET Core** (admin1, LOJA/L A MASO ME, 1920×1080). **Gravou:** criou a
  **805** ("QA 2674 R3 NET", CFOP 5401) com o mesmo conteúdo, desmarcou a reforma e **excluiu a 805** (CEN-102);
  salvou a **140** sem mudar; regravou a **797** com os mesmos 50,00 de redução (CEN-40). Nada mais alterado.
- 2026-12-31 — **r2 FAL-04 e r2 FAL-05 corrigidas** nas duas telas; r2 OBS-01 resolvida; RESP-01 resolvida em
  1920×1080 (tablet e celular ficam para a responsividade).
- 2026-12-31 — OBS-04 (percentual do crédito presumido fica gravado quando o código é apagado): **confirmada como OBS**
  pelo testador.
- 2026-12-31 — M1 (Regime Normal) **não executável agora**: "Ainda não configuramos as informações fiscais dela. Não é
  possível testar agora" (testador). CEN-117, CEN-118 e CEN-121 a CEN-124 ficam NÃO VERIFICADO com esse motivo; o
  CEN-72 (XML sem IS) passa a depender só do M2.
- 2026-12-31 — a **797** ("QA 2674 R2", da r2) continua na base: o encerramento da r2 a deixou para o testador
  excluir. Serviu de massa nesta rodada (detalhe da grid e CEN-40).
- 2026-12-31 — **regra corrigida pelo PR 794** ("Hml/danfe simples crystal", merge na `homolog` 18:07 UTC, cards 2072 e
  2674; muda `CalculoIbsCbs` no legado e no .NET Core). Testador: "Houve um ajuste de regra pq o desenvolvedor tinha
  feito errado". Plano, seção 2: Simples e Regime Normal com CFOP marcado levam o IBS/CBS no XML **sem somar** até
  28/02/2027; CFOP não marcado sai **sem** IBS/CBS (o informativo de 0,10%/0,90% deixou de existir); MEI ignora a
  marcação. Esperados reescritos **antes de executar**: CEN-104 (Simples marcado volta a ter o `IBSCBS`, com total
  R$ 100,00), CEN-105, CEN-121, CEN-122 e CEN-123; CEN-117 e CEN-118 passam a medir a nota da FRAN PLUS (CEN-104), já
  que o Simples agora leva o imposto. Novos: CEN-132 (MEI), CEN-133 (CFOP marcado com cadastro inativo barra a
  transmissão) e CEN-134 (`infAdFisco` sem aviso em 2026). O passo a passo M2 enviado antes do PR 794 trazia o
  esperado antigo (Simples sem IBS/CBS) e foi reenviado corrigido, sem nota emitida pelo anterior.
- 2026-12-31 — M2.2 devolvido pelo testador ("Teste M2"): XML de envio e DANFE da NF-e **22.181** (FRAN PLUS, CFOP 5101
  da 309, 15:28), guardados em `anexos-testador/`; o DANFE virou o P39. A nota já sai pela regra do PR 794 (o
  build estava publicado): `IBSCBS` nos itens, sem `vNFTot`, total = produtos. CEN-104, CEN-117, CEN-134 e CEN-72
  CONFORME; CEN-118 aguarda o print do título no Contas a Receber. M2.3 (CFOP não marcado) ainda não veio. O XML
  não traz o grupo `cobr` (a duplicata aparece no DANFE): fora do escopo deste card, não registrado.
- 2026-12-31 — print do título no Contas a Receber da NF-e 22.181 (P40): 22181/A de 79,64, sem o IBS/CBS. CEN-118
  CONFORME.
- 2026-12-31 — M2.3 devolvido pelo testador: NF-e **22.182** (15:38), emitida depois de desmarcar "Nova Reforma
  Tributária" na 309. XML sem IBS/CBS e sem o informativo, total = produtos, DANFE no leiaute atual (P41). CEN-105
  CONFORME. A **309 ficou com a reforma desmarcada** — estado a combinar com o testador no encerramento (antes da r2
  ela estava marcada).
- 2026-12-31 — decisões do testador para o encerramento: **encerrar agora** (sem o Regime Normal, o MEI, o M2.4 e a
  data antecipada → INCONCLUSIVO); a **797** fica como massa; a **309** fica com "Nova Reforma Tributária"
  **desmarcada** (estado da produção); MEI: "MEI tem cliente, porém REGIME normal não tem ainda" — CEN-132 fica para a
  próxima rodada.
- 2026-12-31 — responsividade (reteste, tela .NET Core): NÃO CONFORME — RESP-02 (BAIXA, valores da tabela de
  alíquotas cortados pelo "%" no celular), decisão do testador; r2 RESP-01 corrigido também em 768 e 390.
- 2026-12-31 — encerrada: **INCONCLUSIVO** (0 falhas; 105 de 134 cenários verificados), com a responsividade NÃO
  CONFORME — o card volta ao dev pela RESP-02.
- 2026-12-31 — artefatos: `relatorio-dev.md` (com "O que foi corrigido": os 8 pontos do checklist da r2 resolvidos —
  os dois "(conferir)"/"não verificado" do rascunho revistos à mão para ☑, pelo que se mediu e pela resposta do dev),
  `anexos-dev/` (3 prints), `checklist-dev.json`, `pagina-dev.html`, `comentario-card.md` e
  `card-2674-20261231-R3.pdf`. A página não foi publicada no Artifact, como na r2.
- 2026-12-31 — **comentário de resultado publicado no card: id 3425306** (REPROVADO — pela responsividade; a
  funcionalidade saiu INCONCLUSIVO).
- 2026-12-31 — `atrito:` o passo a passo M2 foi ao testador com o esperado do comentário do dev de 12:55 (card
  2072: "Simples e MEI: a nota sai sem IBS/CBS"), e o PR 794, vinculado aos cards 2072 e 2674, entrou na homolog
  quase ao mesmo tempo invertendo essa regra. Foi o testador quem avisou ("Houve um ajuste de regra"); a releitura dos
  PRs vinculados achou o plano novo e o M2 foi reenviado antes de qualquer nota. Nada na skill manda reler os PRs e
  comentários vinculados antes de mandar um passo a passo que grava ou transmite (RECORRENTE do CAND-010).
- 2026-12-31 — com o OK do testador, a ocorrência do atrito do M2 foi somada ao **CAND-010** em `evolucao/candidatos.md` (estendido aos PRs vinculados e ao momento antes do passo a passo).
