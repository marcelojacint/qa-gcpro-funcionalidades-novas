# Funcionalidade nova — card 3045 · aba Esquadrias na Etapa

| Campo | Valor |
|---|---|
| Card | 3045 |
| Funcionalidade | aba Esquadrias na Etapa |
| Tela | PCP > Produção > Etapa |
| Correlação com a legado | NOVA |
| Testador | Matheus Nascimento |
| Data | 2026-12-27 |
| Rodada | r2 (anterior: `validacoes/3045-aba-esquadrias-na-etapa/r1-2026-12-24-matheus-nascimento`) |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | NÃO CONFORME |

## Resumo

**Resultado:** NÃO CONFORME — a correção da r1 FAL-01 está boa e nada quebrou em volta, mas a r1 FAL-02 segue
aberta: o dev não mexeu no código e a explicação que ele propõe não se sustenta na janela de horário do travamento.

**Contagem:** 1 falha (ALTA: 0 · MÉDIA: 1 · BAIXA: 0) · 0 itens a confirmar pendentes · 60 de 63 cenários verificados

- FAL-02 (MÉDIA) — o "Salvar" da aba pode não responder, deixando o usuário sem saber se gravou
- Corrigidas da rodada anterior: r1 FAL-01
- Não verificados: CEN-50 (a trava de exclusão por passo de execução não é alcançável pela tela — o combo de etapa
  do passo só oferece as etapas já vinculadas à referência, e a trava da referência dispara antes), CEN-52 (consulta
  ao banco: na homolog quem roda é o testador) e CEN-53 (não há duas unidades no mesmo grupo econômico com o
  segmento ESQUADRIAS na base)
- Responsividade: CONFORME — 0 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 ajuste(s) visual(is) · 18 de 18 itens verificados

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

### FAL-02 — um salvamento da aba ficou sem resposta, com o botão travado (persiste da r1)

- **Severidade:** MÉDIA
- **Cenário:** CEN-61
- **Fonte do esperado:** Modelo (regra universal: sem erro do sistema, o usuário não fica sem saber se gravou) —
  mantida como falha por decisão do testador em 2026-12-27, depois do retorno do dev.
- **Onde:** PCP > Produção > Etapa → "Editar" → aba "Esquadrias" → "Salvar"
- **Como reproduzir:** **não reproduzida nesta rodada.** Vista uma vez na r1, na primeira gravação da aba da etapa
  "QA ETAPA 3045 A" (ordem 2, peso 36,00, "Marcada na obra" marcada; a soma ficou em 136%), logo depois de criar a
  etapa sem tocar na aba. Nesta rodada foram **20 gravações** na mesma tela — criação, edição, duplo clique,
  vínculos de banho e complemento e três exclusões —, todas com resposta; a mais lenta levou 3,7 s.
- **Esperado:** o "Salvar" responde: ou o toast de sucesso, ou uma mensagem de erro. O usuário nunca fica sem saber
  se gravou.
- **Homolog (observado):** na r1, o `POST /PCP/Etapa/Atualizar` ficou **pendente por mais de 40 segundos**, sem
  status, com o botão " Salvar" `disabled`, o spinner rodando e a janela aberta, sem nenhuma mensagem; os três
  valores **tinham sido gravados**. O dev respondeu (comentário 3419072, 2026-12-26) que não reproduziu, que **não
  mexeu no código** e que a causa mais provável seria uma publicação da homolog no meio do salvamento, citando a
  das 10:20 às 10:31 do dia 24/12. **A janela do travamento não bate com essa publicação:** os prints da r1 datam o
  último registro antes dele às 09:49:30 e o primeiro depois às 10:22:50, e a investigação que veio logo em seguida
  (os testes com soma em 100%, 60%, 110% e 135%) ocupou o intervalo — o travamento foi perto do início dessa faixa,
  antes das 10:20. Não é prova de que a publicação não foi a causa, mas é o contrário do que se esperaria se fosse.
- **Outras ocorrências:** nenhuma — uma ocorrência na r1, nenhuma em 20 gravações na r2.
- **Para considerar corrigido:** o dev confere no log do servidor o que aconteceu com aquele `Atualizar` na faixa de
  09:49 a 10:22 de 24/12 e diz o que o segurou; **e** a tela passa a tratar a requisição que não volta, reabilitando
  o "Salvar" e mostrando uma mensagem, em vez de ficar parada sem nada.
- **Atenção:** não há print do momento — o painel de rede do navegador só retém as requisições a partir de um ponto,
  e a do travamento já não estava lá quando foi procurada. O relato é a leitura feita na hora, na r1.
- **Sugestão ao dev:** o salvamento travado foi o **primeiro** `INSERT` do registro complementar de esquadria dessa
  etapa; vale olhar se esse caminho difere do `UPDATE` que roda nas vezes seguintes. O tratamento de requisição sem
  retorno na tela resolve o sintoma mesmo que a causa tenha sido a publicação.

| Esperado | Homolog |
|---|---|
| Modelo: o "Salvar" sempre responde — toast de sucesso ou mensagem de erro | ![P05 homolog — a aba "Esquadrias" relida depois de gravar; não há print do travamento, que não se reproduziu nesta rodada](prints/P05-homolog-aba-relida-qa-b.png) |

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
Nada a confirmar.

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

## Rodada anterior

Reteste de [`r1-2026-12-24-matheus-nascimento`](../r1-2026-12-24-matheus-nascimento/relatorio.md). Cada falha de lá é conferida nesta rodada.

<!-- Situação de FAL: CORRIGIDA · PERSISTE (FAL-NN) · PARCIAL (FAL-NN) ·
     ACEITA (CONF-NN) · PADRONIZAÇÃO (PAD-NN) · NÃO VERIFICADA. O que persiste mantém o número.
     A confirmar que ficou pendente: REAPRESENTADA (CONF-NN), com o mesmo número.
     Evidência: os prints desta rodada que provam (P01, P03). Comentário curto depois de " — ". -->

| Item anterior | Situação nesta rodada | Evidência |
|---|---|---|
| r1 FAL-01 — a soma fora de 100% não avisa quando a etapa salva fica sem peso (MÉDIA) | CORRIGIDA | P03 — a etapa sem ordem e sem peso avisou com a soma em 60% e em 110%; com a soma em 100% o aviso continua não saindo |
| r1 FAL-02 — um salvamento da aba ficou sem resposta, com o botão travado (MÉDIA) | PERSISTE (FAL-02) | — não reproduzida em 20 gravações, mas o dev não mexeu no código e a publicação que ele aponta não bate com a janela do travamento |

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
| CEN-01 | Barra de abas na janela de Etapa, com "Esquadrias" em último, na unidade do segmento ESQUADRIAS | Card (CV-2) | janela "Editar Etapa" com a barra de abas "Dados" \| "Esquadrias", "Esquadrias" por último | janela "EDITAR ETAPA" com a barra "DADOS" \| "ESQUADRIAS", "ESQUADRIAS" por último | P01 | CONFORME | CONFORME |

### A aba e o conteúdo do bloco

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-02 | Os três campos de RF-05 na aba "Esquadrias" | Card (RF-05) | "Ordem no acompanhamento", "Peso no acompanhamento (%)" e a caixa "Marcada na obra" | os três presentes: `esq-ordem`, `esq-peso` e `esq-marcada-obra`, com os rótulos literais | P01 + página | CONFORME | CONFORME |
| CEN-03 | Texto de abertura do bloco, verbatim | Card (CV-8) | "Preencha quando esta etapa tiver de aparecer no painel de andamento da gerência. Etapa sem peso não entra no painel." | "Preencha quando esta etapa tiver de aparecer no painel de andamento da gerência. Etapa sem peso não entra no painel." | P01 | CONFORME | CONFORME |
| CEN-04 | Os dois ícones de ajuda, à direita do rótulo, com o `title` verbatim | Card (CV-8) | `<i class="fas fa-circle-info">` com `uk-tooltip` à direita dos rótulos "Peso no acompanhamento (%)" e "Marcada na obra", com os dois textos do card no `title` | dois `i.fas.fa-circle-info`, à direita dos rótulos "Peso no acompanhamento (%)" e "Marcada na obra", com os dois textos do card no `title` | P01 + página | CONFORME | CONFORME |
| CEN-05 | Nenhum ícone de ajuda em "Ordem no acompanhamento" nem nos campos da aba "Dados" | Card (CV-8: "Dois campos do bloco levam ícone de ajuda") | só os dois ícones acima em toda a janela | só esses dois ícones em toda a janela; "Ordem no acompanhamento" não tem | P01 + página | CONFORME | CONFORME |
| CEN-06 | A frase cinza abaixo da caixa troca com o estado de "Marcada na obra" | Card ("a frase cinza abaixo da caixa, que troca com o estado, continua onde está") | marcada: fala da tela de Acompanhamento; desmarcada: fala da Baixa da Ficha de Produção | marcada: "Vai ser marcada à mão na tela de Acompanhamento."; desmarcada: "Vai ser marcada pela Baixa da Ficha de Produção." | P01 + página | CONFORME | CONFORME |
| CEN-07 | A aba "Esquadrias" também no "+ Novo" | Card (CT-24: "abrir cadastro e edição de etapa") | janela "Adicionar Etapa" com a mesma barra de abas e a aba "Esquadrias" em último | janela "ADICIONAR ETAPA" com a mesma barra e a aba "ESQUADRIAS" por último, com os três campos vazios | página | CONFORME | CONFORME |
| CEN-08 | O ícone não muda a altura do campo nem desalinha o rótulo, em 1920×1080 | Card ("não pode mudar a altura do campo nem desalinhar o rótulo") | rótulo e campo alinhados com os da coluna ao lado, sem texto quebrado no meio da palavra | rótulos na mesma linha (y=523) e campos na mesma linha (y=544), com a mesma altura (30 px); nenhum texto quebrado | P01 + página | CONFORME | CONFORME |

### Gravar, reler e campos opcionais

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-09 | Preencher ordem, peso e marcar a caixa; "Salvar"; reabrir (grava) | Card (CT-23) | aviso de sucesso e, ao reabrir, os três valores relidos iguais aos digitados | ordem 5, peso 4,00 e a caixa marcada gravaram e foram relidos iguais ao digitado | página | CONFORME | CONFORME |
| CEN-10 | A caixa desmarcada grava e relê como desmarcada (grava) | Card (CT-23, par espelho) | ao reabrir, "Marcada na obra" continua desmarcada | desmarcada, gravou e releu desmarcada, com ordem 5 e peso 4,00 intactos | página | CONFORME | CONFORME |
| CEN-11 | Apagar ordem e peso de uma etapa preenchida e salvar (grava) | Modelo (cadastro C10) | grava vazio e relê vazio, sem mensagem de obrigatório | apagados os dois, gravou e releu vazio, sem nenhuma mensagem de obrigatório — e o aviso da soma (96%) saiu | P05 + página | CONFORME | CONFORME |
| CEN-12 | Cadastrar etapa nova sem tocar na aba "Esquadrias" (grava) | Card (CV-5, RN-05) | grava normalmente, sem mensagem de obrigatório da aba | a "QA ETAPA 3045 R2" foi criada sem a aba ser aberta: "A etapa foi cadastrada com sucesso.", sem mensagem de obrigatório | página | CONFORME | CONFORME |
| CEN-13 | Editar etapa e salvar sem tocar na aba (grava) | Card (CV-5) | grava e os valores da aba continuam os de antes | editada a descrição da "QA ETAPA 3045 B" pela aba "Dados", sem abrir a "Esquadrias": gravou e ordem 3, peso vazio e a marcação continuaram iguais | P05 + página | CONFORME | CONFORME |
| CEN-14 | Editar, mudar um campo da aba e sair pelo "Fechar" / "×" | Modelo (cadastro C13) + Padrão (sair sem salvar) | sai sem perguntar e nada é gravado | o "FECHAR" sai sem perguntar; reabrindo, a CORTE continua com ordem 1 e peso 100,00 — o que foi digitado não gravou | página | CONFORME | CONFORME |
| CEN-15 | Duplo clique em " Salvar" (grava) | Modelo (transversal T13) | grava uma vez só, sem criar etapa duplicada | duplo clique em "SALVAR": um único `POST /PCP/Etapa/Inserir` e uma única linha nova na grid (de 4 para 5 registros) | página | CONFORME | CONFORME |
| CEN-16 | Ordem e peso na grid de Etapa | Card (`_Grid.cshtml`, "só se as colunas forem exibidas") | ou as colunas não aparecem, ou aparecem só dentro do segmento | a grid continua com ETAPA, POSTO, CUSTO, DESCRIÇÃO, SITUAÇÃO e AÇÕES — nenhuma coluna de ordem ou peso | P02 | CONFORME | CONFORME |
| CEN-62 | Coluna "Custo" da grid de Etapa numa linha só | Dev (comentário 3415878: "A coluna Custo do grid quebrava \"R$\" e o valor em duas linhas. Agora fica numa linha só.") + Padrão (decisão do time: moeda numa linha) | "R$ 150,00" inteiro na mesma linha, em todas as linhas da grid | "R$ 0,00", "R$ 150,00", "R$ 200,00" e "R$ 300,00", cada um numa linha só (nenhuma célula com quebra) | P02 | CONFORME | CONFORME |
| CEN-61 | A tela responde o "Salvar" da aba (grava) | Modelo (sem erro do sistema; o usuário sabe se gravou) | toast de sucesso ou mensagem de erro, sempre | não se reproduziu: as 20 gravações desta rodada responderam, a mais lenta em 3,7 s. Mas o dev não mexeu no código (comentário 3419072) e a causa que ele propõe — publicação da homolog — não bate com a janela do travamento (entre 09:49 e 10:22 de 24/12, pelos prints da r1; a publicação que ele cita foi 10:20–10:31). Segue aberta por decisão do testador em 2026-12-27 | página | FALHA (r1 FAL-02) | FALHA (FAL-02) |

### Formato dos campos novos

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-17 | Digitar tecla por tecla em "Ordem no acompanhamento" e em "Peso no acompanhamento (%)" | Padrão ("Campo se digita tecla por tecla") | a máscara age ao digitar; o peso com duas casas, como o padrão decimal da casa | o peso formata ao digitar ("225" → "2,25"; "10000" → "100,00"); a ordem aceita só dígitos | página | CONFORME | CONFORME |
| CEN-18 | Letras e o sinal "-" nos dois campos | Modelo (cadastro C04) | não entram no campo | "ab-7c9" → "79" na ordem; "abc" → "" e "-50" → "50" no peso; o "-" não entra em nenhum dos dois | página | CONFORME | CONFORME |
| CEN-19 | "Ordem" no limite de 3 caracteres e "Peso" no de 6 | Modelo (cadastro C05) | aceita o máximo; o excedente não entra | "12345" → "123" na ordem (`maxlength=3`); "9999999" → "999,99" no peso (`maxlength=6`) | página | CONFORME | CONFORME |
| CEN-20 | Peso "0" e peso "100" | Modelo (cálculo K05) | aceita os dois limites | "0" fica "0" e "10000" fica "100,00" — os dois aceitos | página | CONFORME | CONFORME |

### Soma dos pesos

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-21 | Pesos das etapas somando 96% e "Salvar" (grava) | Card (CT-26, RN-07, CV-4) | aviso informando a soma e a diferença, e o salvamento acontece | medidor em "Soma dos pesos: 96% (faltam 4%)"; ao salvar, "A etapa foi editada com sucesso." e "A soma dos pesos está em 96%. O painel só mostra o percentual certo com a soma em 100%." | P05 + página | CONFORME | CONFORME |
| CEN-22 | Pesos somando exatamente 100% (grava) | Card (RN-07, par espelho) | sem aviso de divergência; salva | com a soma em exatamente 100%, sai só "A etapa foi editada com sucesso." — nenhum aviso, nos dois casos medidos (etapa com peso e etapa sem peso). É o controle negativo da correção da r1 FAL-01: o aviso não virou "sempre" | página | CONFORME | CONFORME |
| CEN-23 | Pesos somando acima de 100% (ex.: 110%) e "Salvar" (grava) | Card (RN-07: "diferente disso, avisa e deixa salvar") | aviso da soma e da diferença, e o salvamento acontece | com a soma em 110%, sai o sucesso e "A soma dos pesos está em 110%. O painel só mostra o percentual certo com a soma em 100%."; o salvamento acontece | P03 + página | CONFORME | CONFORME |
| CEN-24 | Etapa sem peso preenchido não entra na soma | Card (RN-08: "Etapa sem peso de acompanhamento não participa do painel de andamento") | a soma mostrada ignora a etapa sem peso | com o peso apagado, o medidor foi para "Soma dos pesos: 0% (faltam 100%)" — a etapa sem peso não entra na conta | página | CONFORME | CONFORME |
| CEN-60 | Salvar uma etapa **sem peso** com a soma das outras fora de 100% (grava) | Card (RN-07, CV-4) + Testador (2026-12-24: avisar sempre) | aviso da soma, junto do toast de sucesso | **corrigido.** Com ordem e peso vazios e a soma das outras em 60%, e depois em 110%, saiu o sucesso junto de "A soma dos pesos está em NN%. O painel só mostra o percentual certo com a soma em 100%." O gatilho deixou de ser o peso da própria etapa | P03 | FALHA (r1 FAL-01) | CONFORME |

### Regra de exibição pelo segmento da unidade

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-25 | Unidade fora do segmento: abrir "Editar" de uma etapa | Card (RN-01, RN-02, CT-24) | janela sem barra de abas e sem nenhum elemento `esq-` no HTML — a aba não é renderizada | segmento da unidade 149 trocado para "GERAL" ("Atualizado com sucesso."); ao reabrir "Editar" da CORTE, a janela veio sem barra de abas e sem nenhum elemento `esq-` no HTML (`htmlTemEsq: false`) — a aba nem é renderizada | página | CONFORME | CONFORME |
| CEN-26 | Unidade fora do segmento: grid, filtros, colunas e mensagens da tela de Etapa | Card (RN-02: "idênticas às de hoje") | nenhuma coluna, filtro ou mensagem nova em relação à unidade sem segmento | colunas, filtros e "Total: 4 registro(s)" idênticos aos de dentro do segmento; nenhuma coluna, filtro ou mensagem nova | página | CONFORME | CONFORME |
| CEN-27 | Trocar o segmento da unidade e reabrir a tela, sem relogar | Card (RN-01) | a janela passa a ter (ou a não ter) a aba já na reabertura | devolvido o segmento "ESQUADRIAS", a reabertura de "Editar" na mesma sessão já trouxe a barra com as abas ["DADOS","ESQUADRIAS"] — sem relogar e sem F5 | P07 (agente) | CONFORME | CONFORME |
| CEN-28 | Unidade fora do segmento: "+ Novo" | Card (CT-24: "cadastro e edição") | janela "Adicionar Etapa" sem barra de abas e sem campo novo | janela "ADICIONAR ETAPA" sem barra de abas e sem campo novo | P06 (agente) | CONFORME | CONFORME |
| CEN-63 | Fora do segmento, salvar uma etapa com a soma dos pesos fora de 100% (grava) | Card (RN-02: a tela fora do segmento é "idêntica à de hoje") + Dev (comentário 3419072: "fora do segmento, sem aba e sem aviso") | sai só "A etapa foi editada com sucesso." — nenhum aviso de soma | com a soma do grupo em 96%, salvar a "QA ETAPA 3045 C" fora do segmento saiu só "A etapa foi editada com sucesso." — nenhum aviso de soma vazou para fora do segmento | página | — | CONFORME |

### O dado sobrevive à saída do segmento

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-29 | Tirar o segmento da unidade, abrir a etapa e salvar sem mexer em nada; devolver o segmento e reabrir (grava) | Card (CT-25, RN-03) | ordem, peso e marcação permanecem os de antes | a "QA ETAPA 3045 A" (ordem 2, peso 36,00, marcada) foi reaberta depois do ciclo tirar/devolver o segmento com exatamente os mesmos valores | P07 (agente) | CONFORME | CONFORME |

### Os combos de etapa das telas vizinhas (CT-27)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-30 | Combo de etapa em Etapa Banho | Card (CT-27, RN-08) | a etapa de acompanhamento aparece como qualquer outra, e a tela se comporta como antes | a lista de etapas do banho "QA BANHO 3043" traz as quatro do grupo, a "QA ETAPA 3045 A" (com peso e marcada) entre elas | página | CONFORME | CONFORME |
| CEN-31 | Combo de etapa em Etapa Complemento | Card (CT-27, RN-08) | idem | a lista de etapas do complemento "RETOQUE" traz as mesmas quatro, sem distinção | página | CONFORME | CONFORME |
| CEN-32 | Combo de etapa em Serviço | Card (CT-27, RN-08) | idem | o combo `form-etapa` do "ADICIONAR SERVIÇO" traz "Selecione" e as quatro etapas do grupo | página | CONFORME | CONFORME |
| CEN-33 | Combo de etapa em Referência (aba Etapas) | Card (CT-27, RN-08) | idem | aba "ETAPAS DA REFERÊNCIA" da referência 46291: `form-etapas` com 175 opções, as três etapas QA listadas como quaisquer outras — o combo não mudou. Lista etapas de toda a base (quatro "CORTE"): ocorrência do AC-01, não é deste card | página | CONFORME | CONFORME |
| CEN-34 | Combo de etapa em Acompanhamento de Produção | Card (CT-27, RN-08) | idem | o filtro `filtro-etapa` traz as quatro etapas do grupo | página | CONFORME | CONFORME |
| CEN-35 | Combo de etapa em Relatório de Ocorrência | Card (CT-27, RN-08) | idem | o filtro `filtro-etapa` traz as quatro etapas do grupo | página | CONFORME | CONFORME |
| CEN-36 | Combo de etapa em Produto de Terceiro (combo do formulário) | Card (CT-27, RN-08) | idem | o combo `form-etapa` traz as três QA como qualquer outra; as 176 opções de toda a base são o AC-01, anterior à entrega | página | CONFORME | CONFORME |
| CEN-37 | Combo de etapa em Relatório de Ficha Técnica | Card (CT-27, RN-08) | idem | o filtro `ddlEtapa` traz as três QA como qualquer outra; as 176 opções e os quatro "CORTE" são o AC-01, anterior à entrega | página | CONFORME | CONFORME |
| CEN-38 | Combo "Etapa Final" em Parâmetros da Unidade de Negócio (aba PCP) | Card (CT-27, RN-08) | idem | o combo `pcp-etapa` da aba PCP traz "-- Selecione --" e só as quatro etapas do grupo | página | CONFORME | CONFORME |

### A gravação de vínculo continua passando (CT-28)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-39 | Em Etapa Banho, vincular uma etapa a um banho e salvar (grava) | Card (CT-28) | grava normalmente — a allowlist do anti-tamper não foi estreitada | marcada a "QA ETAPA 3045 C" no banho "QA BANHO 3043": "As etapas do banho foram salvas com sucesso." e, reabrindo, o vínculo estava lá (desfeito depois) | página | CONFORME | CONFORME |
| CEN-40 | Em Etapa Complemento, vincular uma etapa a um complemento e salvar (grava) | Card (CT-28) | grava normalmente | marcada a "QA ETAPA 3045 C" no complemento "RETOQUE": "As etapas do complemento foram salvas com sucesso." e releu marcada (desfeito depois) | página | CONFORME | CONFORME |

### Não regressão do cadastro de Etapa (CT-29)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-41 | "Salvar" com "Nome da Etapa" vazio | Card (CT-29, RN-06: "as mesmas mensagens de antes") | barra, com a mensagem de obrigatório da tela | aviso "O preenchimento do campo “Nome da Etapa” é obrigatório." e nada chegou ao servidor (envio bloqueado, nenhum pedido barrado) | página | CONFORME | CONFORME |
| CEN-42 | "Nome da Etapa" acima de 50 caracteres | Card (CT-29) | o excedente não entra, ou é avisado | `maxlength=50`: as 60 letras digitadas entraram como 50 | página | CONFORME | CONFORME |
| CEN-43 | "Salvar" com "Posto" em "Selecione" | Card (CT-29) | barra, com a mensagem de obrigatório do posto | aviso "O preenchimento do campo “Posto” é obrigatório.", sem envio | página | CONFORME | CONFORME |
| CEN-44 | Posto de outro grupo econômico | Card (CT-29) | a lista de "Posto" só traz os postos do grupo da unidade | o combo "Posto" traz só "Selecione" e "CORTE" — coerente com o grupo ter um posto só. O teste não discrimina: com um único posto na base, ele passa com filtro ou sem (mesmo limite da r1, registrado como CAND-011) | página | CONFORME | CONFORME |
| CEN-45 | Nome de etapa duplicado (grava) | Card (CT-29) | barra, com a mensagem de nome já cadastrado | "Já existe uma etapa cadastrado com a descrição informada, verifique." (o `POST /PCP/Etapa/Inserir` responde 400); a grid continuou com 5 registros | página | CONFORME | CONFORME |
| CEN-46 | "Salvar" com "Custo" vazio (o campo tem "*" na tela) | Modelo (cadastro C02) | barra, com a mensagem de obrigatório — ou grava, se a tela já era assim antes da entrega | aviso "O preenchimento do campo “Custo” é obrigatório.", sem envio | página | CONFORME | CONFORME |

### As quatro travas de exclusão de etapa (CV-6)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-47 | Excluir etapa vinculada a banho (grava) | Card (CV-6, CT-29) | barra, com a mesma mensagem de antes | confirmação "Deseja realmente excluir esta etapa?" com "CANCELAR" e "EXCLUIR"; confirmada, sai "Existe um banho vinculado à esta etapa, verifique." e a etapa continua na grid | página | CONFORME | CONFORME |
| CEN-48 | Excluir etapa vinculada a complemento (grava) | Card (CV-6, CT-29) | barra, com a mesma mensagem de antes | mesma confirmação; confirmada, sai "Existe um complemento vinculado à esta etapa, verifique." e a etapa continua na grid | P04 | CONFORME | CONFORME |
| CEN-49 | Excluir etapa vinculada a referência (grava) | Card (CV-6, CT-29) | barra, com a mesma mensagem de antes | com a "QA ETAPA 3045 C" vinculada à referência 46291, a confirmação "Deseja realmente excluir esta etapa?" → "EXCLUIR" devolveu a barra vermelha "Existe uma referência vinculado à esta etapa, verifique." e a etapa continuou na grid ("Total: 4 registro(s)") | P08 (agente) | CONFORME | CONFORME |
| CEN-50 | Excluir etapa vinculada a passo de execução (grava) | Card (CV-6, CT-29) | barra, com a mesma mensagem de antes | não é alcançável pela tela: o combo de etapa do passo de execução (`pe-etapa`) só oferece as etapas já vinculadas à referência, de modo que toda etapa com passo de execução tem também referência e a trava do CEN-49 dispara antes. Para medir esta trava sozinha seria preciso um estado que a tela não produz |  | CONFORME | NÃO VERIFICADO |
| CEN-51 | Excluir etapa de teste sem vínculo (grava) | Padrão (confirmação de ação destrutiva) + Modelo (cadastro C15) | confirmação antes e, confirmada, a etapa some da grid | confirmação antes; confirmada, "A etapa foi excluída com sucesso." e a "QA ETAPA 3045 R2" sumiu da grid (de 5 para 4 registros) | página | CONFORME | CONFORME |

### Banco e registro no card

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-52 | A tabela `Producao_EtapaEsquadrias`: colunas anuláveis, sem trigger, FK em cascata e script idempotente | Card (CV-1, lido contra a entrega) + Dev (comentário 3419072) | a tabela existe; "Ordem" e "Peso" aceitam NULL e "Marcada na obra" não; nenhum trigger na tabela; a FK para a etapa com exclusão em cascata; e rodar `20261223_EtapaAcompanhamentoEsquadrias.sql` duas vezes não quebra | aguarda o passo a passo M4 — na homolog quem roda consulta no banco é o testador. O Esperado foi reescrito contra a tabela `Producao_EtapaEsquadrias`, que o dev entregou no lugar das três colunas em `Producao_Etapa` do CV-1 |  | NÃO VERIFICADO | NÃO VERIFICADO |
| CEN-53 | A mesma etapa vista de outra unidade do mesmo grupo econômico | Card (item 6: "duas unidades do mesmo grupo compartilham as mesmas etapas") | os três valores são os mesmos nas duas unidades do grupo | não há duas unidades no mesmo grupo econômico para comparar: na tela de Unidade de Negócio, o `admin44` vê "Total: 1 registro(s)" (só a REPUBLICA) e o `admin1` fica em outro grupo (MN VARIEDADES, 4 unidades sem o segmento ESQUADRIAS). Medido o lado oposto: a grid de Etapa vista do grupo MN VARIEDADES traz 147 etapas e nenhuma "QA ETAPA 3045" — a listagem respeita o grupo econômico |  | CONFORME | NÃO VERIFICADO |
| CEN-54 | Registro no card de que os três campos são por grupo econômico, não por unidade | Card (CV-7) | comentário ou texto no card dizendo isso | o comentário de entrega do dev no card (id 3415878) registra: "Como a Etapa não tem unidade (o cliente vem pelo Posto), os três campos valem por grupo econômico" | card 3045, comentário 3415878 | CONFORME | CONFORME |

### Padrões das telas novas

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-55 | Abrir a tela pelo menu, sem mexer | Modelo (transversal T01) | abre sem erro, com o título "Etapa" e o caminho "PCP > Produção > Etapa" | abre sem erro, com o título "Etapa" e o caminho "PCP > Produção > Etapa" | P02 | CONFORME | CONFORME |
| CEN-56 | "Buscar" sem nenhum filtro preenchido | Padrão (T24 do repertório do qa-gcpro) | traz o resultado sem erro e sem demora anormal | trouxe as 4 etapas em 1,5 s, sem erro | P02 | CONFORME | CONFORME |
| CEN-57 | Depois de buscar: contador e filtros | Padrão ("Filtros sempre visíveis e Total: N registro(s)") | "Total: N registro(s)" abaixo da grid e os filtros visíveis acima do resultado | "Total: 4 registro(s)" abaixo da grid e os filtros Nome, Posto e Situação visíveis acima do resultado | P02 | CONFORME | CONFORME |
| CEN-58 | Mensagem de sucesso ao salvar | Modelo (transversal T10) | aviso da tela nova, com texto que diz o que aconteceu | toast da tela nova dizendo o que aconteceu: "A etapa foi cadastrada com sucesso.", "A etapa foi editada com sucesso." e "A etapa foi excluída com sucesso." | P03 | CONFORME | CONFORME |
| CEN-59 | F5 no meio do formulário preenchido | Modelo (transversal T14) | nada gravado pela metade; a tela reabre coerente | depois do F5 a janela some, nada foi gravado e a tela reabre coerente | página | CONFORME | CONFORME |

## Evidências

### P01 — a aba "Esquadrias" da etapa "CORTE", aberta no "Editar"

| Homolog |
|---|
| ![P01 homolog — a janela "EDITAR ETAPA" com a barra "DADOS \| ESQUADRIAS", os três campos, os dois ícones de ajuda e o medidor "Soma dos pesos: 100%" em verde](prints/P01-homolog-aba-esquadrias-corte.png) |

### P02 — a grid de Etapa depois do "BUSCAR"

| Homolog |
|---|
| ![P02 homolog — as colunas ETAPA, POSTO, CUSTO, DESCRIÇÃO, SITUAÇÃO e AÇÕES, com cada valor de custo numa linha só, os filtros visíveis e "Total: 4 registro(s)"](prints/P02-homolog-grid-etapa-custo-numa-linha.png) |

### P03 — o aviso da soma ao salvar uma etapa sem peso (a r1 FAL-01, corrigida)

| Homolog |
|---|
| ![P03 homolog — salvando a "QA ETAPA 3045 C" sem ordem e sem peso, com a soma das outras em 110%: saem os dois avisos, "A etapa foi editada com sucesso." e "A soma dos pesos está em 110%. O painel só mostra o percentual certo com a soma em 100%."](prints/P03-homolog-aviso-soma-110-etapa-sem-peso.png) |

### P04 — a trava de exclusão por complemento

| Homolog |
|---|
| ![P04 homolog — confirmada a exclusão da "QA ETAPA 3045 B", sai "Existe um complemento vinculado à esta etapa, verifique." e a etapa continua na grid, com "Total: 4 registro(s)"](prints/P04-homolog-trava-exclusao-complemento.png) |

### P05 — a aba relida depois de gravar

| Homolog |
|---|
| ![P05 homolog — a "QA ETAPA 3045 B" reaberta: ordem 3, peso vazio, "Marcada na obra" marcada com a frase da tela de Acompanhamento, e o medidor "Soma dos pesos: 96% (faltam 4%)" em vermelho](prints/P05-homolog-aba-relida-qa-b.png) |

### P06 — fora do segmento: "ADICIONAR ETAPA" sem a barra de abas

| Homolog |
|---|
| ![P06 homolog — com a unidade no segmento "GERAL", a janela "ADICIONAR ETAPA" abre sem barra de abas e sem nenhum campo novo](prints/P06-homolog-fora-do-segmento-novo-sem-abas.png) |

### P07 — a aba de volta assim que o segmento é devolvido

| Homolog |
|---|
| ![P07 homolog — devolvido o segmento "ESQUADRIAS", a "QA ETAPA 3045 A" reabre com a barra "DADOS \| ESQUADRIAS" e os mesmos valores de antes: ordem 2, peso 36,00 e "Marcada na obra" marcada](prints/P07-homolog-aba-volta-apos-segmento.png) |

### P08 — a trava de exclusão por referência

| Homolog |
|---|
| ![P08 homolog — confirmada a exclusão da "QA ETAPA 3045 C", vinculada à referência 46291, sai "Existe uma referência vinculado à esta etapa, verifique." e a etapa continua na grid, com "Total: 4 registro(s)"](prints/P08-homolog-trava-exclusao-referencia.png) |

## Histórico

- 2026-12-27 — rodada r2 aberta por Matheus Nascimento, como reteste da r1 (NÃO CONFORME, 2 falhas MÉDIA). `git fetch`
  aqui e no qa-gcpro: as duas `main` em dia com o remoto.
- 2026-12-27 — card relido antes de montar os cenários (aprendizado CAND-010 da r1): o 3045 está em "Resolved",
  rev 17, sem mudança de critérios desde a r1 — a última alteração é o próprio comentário do dev. A triagem copiada
  da r1 continua valendo, NOVA, sem parte nova.
- 2026-12-27 — comentário de ajuste do dev lido (id 3419072, Rodrigo Diniz, 2026-12-26 22:09): a r1 FAL-01 foi
  corrigida tirando da tela a condição que pulava o aviso quando a etapa salva ficava sem peso; a r1 FAL-02 ele não
  reproduziu, **não mexeu no código** e atribui a uma publicação da homolog, perguntando o horário; e detalhou a
  tabela `Producao_EtapaEsquadrias` (ordem e peso anuláveis, marcação obrigatória, sem trigger, script idempotente,
  **ainda não aplicado em produção**).
- 2026-12-27 — 63 cenários: os 62 da r1, com os mesmos IDs, mais o **CEN-63**, vizinho direto da correção (fora do
  segmento o aviso não pode sair). O Esperado do CEN-52 foi reescrito contra `Producao_EtapaEsquadrias`, que é o que
  o dev entregou — na r1 ele vinha do CV-1 e por isso o cenário ficou sem fechar.
- 2026-12-27 — resposta à pergunta do dev sobre o horário da r1 FAL-02: o histórico da r1 não anotou a hora, mas os
  prints datam a janela — o último antes do travamento é 09:49:30 e o primeiro depois é 10:22:50, de 24/12. A
  publicação que ele cita (10:20–10:31) fica no fim dessa faixa, e a investigação que seguiu o travamento ocupou o
  intervalo, o que põe o travamento perto do começo dela.
- 2026-12-27 — Playwright, homolog (`admin44`, ADM_PROD_44, REPUBLICA INDUSTRIA DE ESQUADRIAS, janela 1920×1080):
  tela de Etapa, aba "Esquadrias", Etapa Banho, Etapa Complemento, Serviço, Referência, Acompanhamento de Produção,
  Relatório de Ocorrência, Produto de Terceiro, Relatório de Ficha Técnica, Parâmetros - Unidade de Negócio e
  Unidade de Negócio. Massa da r1 encontrada intacta: CORTE (252, ordem 1, peso 100,00, marcada), QA ETAPA 3045 A
  (253), B (254) e C (255).
- 2026-12-27 — os cenários que não gravam foram executados antes do OK: 33 cenários, todos CONFORME. Os obrigatórios
  (CEN-41, CEN-43, CEN-46) foram medidos com o envio bloqueado (`route` → `abort` em tudo que não é GET): nenhum
  pedido chegou ao servidor, o que confirma que a tela barra antes de enviar.
- 2026-12-27 — a troca de segmento da unidade **não** foi feita pelo agente: o "SALVAR" do "EDITAR UNIDADE DE
  NEGOCIO" reenvia o cadastro inteiro (abas DADOS, ENDERECO, CONTATOS e IMAGEM, 26 campos), caso da regra C18 do
  `navegador.md`. A janela foi aberta só para ler e fechada sem salvar; o CEN-25 a CEN-29 e o CEN-63 foram para o
  passo a passo (M1 a M3).
- 2026-12-27 — a **"QA REFERENCIA 3045"** criada pelo testador na r1 não está mais na base: a busca em
  Comercial > Referência, com "Todos" nos filtros Comercializável e Ativo, devolveu "Nenhum registro encontrado". A
  aba "Etapas" da Referência só existe com a referência gravada, então o CEN-33, o CEN-49 e o CEN-50 foram para o
  passo a passo (M5 e M6).
- 2026-12-27 — o testador autorizou a tabela dos testes que gravam, de uma vez.
- 2026-12-27 — **a r1 FAL-01 está corrigida.** Medida nas quatro condições: etapa **sem** peso com a soma das outras
  em 60% → avisou; a mesma com a soma em 110% → avisou (P03); etapa **com** peso, soma em 96% → avisou; soma em
  exatamente 100%, com peso e sem peso → **não** avisou. O controle negativo importa: a correção não transformou o
  aviso em "sempre", ele continua preso à soma diferente de 100%.
- 2026-12-27 — a r1 FAL-02 não se reproduziu: 20 gravações na tela de Etapa nesta rodada, todas com resposta, a mais
  lenta em 3,7 s. Decisão do testador em 2026-12-27: **PERSISTE**, porque o dev não mexeu no código e a explicação da
  publicação não bate com a janela de horário.
- 2026-12-27 — AC-01 (combos de etapa que não filtram o grupo econômico) reapareceu nos CEN-36 e CEN-37: agora com
  **176** opções e quatro "CORTE" (eram 173 na r1 — as três etapas QA entraram na lista de toda a base). É ocorrência
  do achado conhecido, não falha deste card.
- 2026-12-27 — atrito: o passo a passo da r1 criou massa em outra tela (a referência) que não sobreviveu até o
  reteste, e a skill não manda registrar no catálogo a massa que precisa existir de novo na rodada seguinte — o
  CEN-33, o CEN-49 e o CEN-50 voltaram para o testador por isso.
- 2026-12-27 — atrito: o `navegador.md` diz que a confirmação da homolog tem os botões "CANCELAR"/"OK", mas a
  confirmação de exclusão desta tela tem "CANCELAR"/"EXCLUIR"; o primeiro clique no "OK" não confirmou nada e o
  teste precisou ser refeito.
- 2026-12-27 — atrito: o print do aviso saiu vazio na primeira tentativa (`waitForSelector` mais espera fixa). Só
  esperando a condição e tirando o print **sem** espera adicional a mensagem apareceu — o toast desta tela sai antes
  do que o `navegador.md` sugere.
- 2026-12-27 — o testador determinou que o próprio agente executasse os passos a passo M1 a M8. Ficaram fora, por
  impossibilidade do agente: o M4 (consulta ao banco, CEN-52) e o M8 (celular físico). Antes do M1, os 25 campos das
  4 abas da unidade 149 foram capturados; depois do "SALVAR", a comparação campo a campo mostrou só o `ddlSegmento`
  alterado (ESQUADRIAS → GERAL), os outros 24 intactos — a regra C18 foi contornada com a medição, não ignorada.
- 2026-12-27 — M5: a referência precisou de uma categoria, e o campo "Categoria" estava vazio na base. Foram criadas
  a categoria **QA CATEGORIA 3045** (catálogo QA CATALOGO 3043) e a referência **QA REFERENCIA 3045 R2 (id 46291)**,
  que ficam na base como massa do próximo reteste.
- 2026-12-27 — previsão errada: o CEN-50 (trava de exclusão por passo de execução) não é alcançável pela tela. O
  combo de etapa do passo de execução (`pe-etapa`) só oferece as etapas já vinculadas à referência, então toda etapa
  com passo de execução tem também referência e a trava do CEN-49 dispara primeiro. O cenário supunha dois vínculos
  independentes; eles são encadeados.
- 2026-12-27 — M7: o CEN-53 não é mensurável na massa existente. O grupo econômico da REPUBLICA tem uma unidade só
  ("Total: 1 registro(s)" na tela de Unidade de Negócio com o `admin44`) e o `admin1` fica em outro grupo
  (MN VARIEDADES: BIJU, FÁBRICA, LOJA, todas sem o segmento ESQUADRIAS). Medir exigiria criar uma segunda unidade
  com o segmento, ou pôr o segmento em unidades da massa de outro uso — fora do que a rodada autorizou.
- 2026-12-27 — AC-01 ganhou um contraste útil: a **grid** de Etapa vista do grupo MN VARIEDADES traz 147 etapas e
  nenhuma "QA ETAPA 3045", enquanto os **combos** trazem 175 ou 176, com as QA e quatro "CORTE". A listagem filtra
  pelo grupo econômico; os combos, não. Terceira tela com a ocorrência: a aba "Etapas" da Referência.
- 2026-12-27 — base restaurada ao estado do começo da rodada: CORTE (ordem 1, peso 100,00, marcada), QA ETAPA 3045 A
  (ordem 2, sem peso, marcada, descrição "CEN-13"), B (ordem 3, sem peso, marcada, descrição "CEN-13") e C (vazia,
  desmarcada); medidor em "Soma dos pesos: 100%"; segmento da unidade 149 de volta em ESQUADRIAS.
- 2026-12-27 — responsividade medida pela `qa-responsividade` na mesma pasta: 6 estados × 3 tamanhos = 18 itens,
  todos CONFORME, 0 problema e 0 ajuste visual. A correção não mexeu no layout.
- 2026-12-27 — catálogo da funcionalidade atualizado com o que a r2 confirmou: o aviso da soma corrigido e o
  controle negativo, o comportamento fora do segmento, as travas de exclusão com os textos literais, o encadeamento
  referência → passo de execução, o contraste grid × combo e a massa que fica na base.
- 2026-12-27 — AC-01 atualizado com a terceira tela (aba "Etapas" da Referência) e com o contraste medido: a grid
  filtra pelo grupo econômico (147 no MN VARIEDADES, 4 na REPUBLICA), os combos não (175 ou 176).
- 2026-12-27 — artefatos gerados: `relatorio-dev.md` (reescrito à mão para começar pelo checklist do reteste, como
  manda o `reteste.md` — o `gerar_relatorio_dev.py` não monta esse cabeçalho e tinha anexado um print que não
  mostra a falha), `checklist-dev.json`, `card-3045-20261227-R2.pdf` e `comentario-card.md`.
- 2026-12-27 — a página de correções foi gerada em
  `C:\Users\Matheus Nascimento\AppData\Local\Temp\claude\s\180850140867\scratchpad\correcoes-card-3045-r2.html`
  e **não foi publicada no Artifact**: o comentário já foi para o card pelo MCP, que é a função do botão "Copiar"
  da página. Publicar, se o testador quiser o link para o time.
- 2026-12-27 — comentário publicado no card 3045 pelo MCP (`wit_work_item_comment_write`, `add`, Markdown):
  **id 3420159**, resultado REPROVADO. O PDF `card-3045-20261227-R2.pdf` tem de ser anexado ao card pelo testador.
- 2026-12-27 — validação ENCERRADA, resultado NÃO CONFORME (1 falha MÉDIA, a r1 FAL-02, que persiste).
- 2026-12-27 — candidatos gravados com o OK do testador: **CAND-015** (massa criada pelo passo a passo em outra
  tela não sobrevive ao reteste e não vai para o catálogo) e **CAND-016** (os botões da confirmação variam por
  tela e o `navegador.md` fixa "OK": o clique errado não confirma e o teste passa como se tivesse confirmado).
  Somada uma ocorrência ao **CAND-006** — desta vez o print do aviso, não a leitura.
- 2026-12-27 — manutenção devida, 4 gatilhos: auditoria dos candidatos (8 rodadas, nenhuma até hoje), CAND-006
  CONFIRMADO esperando promoção, celular físico em 5 rodadas e 3 cópias do qa-gcpro com mudança na origem.
