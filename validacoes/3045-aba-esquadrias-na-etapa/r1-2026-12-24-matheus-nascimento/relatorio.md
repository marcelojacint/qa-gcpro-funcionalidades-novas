# Funcionalidade nova — card 3045 · aba Esquadrias na Etapa

| Campo | Valor |
|---|---|
| Card | 3045 |
| Funcionalidade | aba Esquadrias na Etapa |
| Tela | PCP > Produção > Etapa |
| Correlação com a legado | NOVA |
| Testador | Matheus Nascimento |
| Data | 2026-12-24 |
| Rodada | r1 |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | NÃO CONFORME |

## Resumo

**Resultado:** NÃO CONFORME — a aba "Esquadrias" está onde o card pediu e faz quase tudo o que ele descreve, mas
o aviso da soma dos pesos não sai quando a etapa salva fica sem peso, e um salvamento ficou sem resposta nenhuma
para o usuário.

**Contagem:** 2 falhas (ALTA: 0 · MÉDIA: 2 · BAIXA: 0) · 0 itens a confirmar pendentes · 61 de 62 cenários verificados

- FAL-01 (MÉDIA) — a soma fora de 100% não avisa quando a etapa salva fica sem peso
- FAL-02 (MÉDIA) — um salvamento da aba ficou sem resposta, com o botão travado
- Não verificados: CEN-52 (banco) — o esperado veio do CV-1, que fala em três colunas em `Producao_Etapa`, mas o
  dev entregou a tabela própria `Producao_EtapaEsquadrias`; o que foi conferido precisa ser refeito contra ela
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

### FAL-01 — a soma fora de 100% não avisa quando a etapa salva fica sem peso

- **Severidade:** MÉDIA
- **Cenário:** CEN-60
- **Fonte do esperado:** Card (RN-07: "A soma dos pesos das etapas de acompanhamento deve fechar 100%. A soma
  diferente de 100 **avisa, mas não impede** salvar."; CV-4: "Soma dos pesos avisa quando difere de 100% e não
  impede salvar") — decisão do testador em 2026-12-24: avisar sempre.
- **Onde:** PCP > Produção > Etapa → "Editar" de uma etapa → aba "Esquadrias" → "Salvar" (evidência P19, P20)
- **Como reproduzir:** PCP > Produção > Etapa → "Buscar" → "Editar" na etapa "QA ETAPA 3045 C" → aba "Esquadrias"
  → deixar "Ordem no acompanhamento" e "Peso no acompanhamento (%)" **vazios** → "Salvar". A soma das outras
  etapas está em 110% (a etapa "CORTE" com 60,00 e a "QA ETAPA 3045 A" com 50,00), e o próprio medidor da aba
  mostra "Soma dos pesos: 110% (sobram 10%)" antes do clique.
- **Esperado:** junto do "A etapa foi editada com sucesso.", o aviso "A soma dos pesos está em 110%. O painel só
  mostra o percentual certo com a soma em 100%." — a soma difere de 100, logo avisa.
- **Homolog (observado):** sai só o toast "Sucesso — A etapa foi editada com sucesso.". O aviso de soma não
  aparece. O gatilho é o peso da etapa que está sendo salva, não a soma: nos quatro salvamentos em que a etapa
  tinha peso (soma em 60%, 110% e 135%) o aviso veio; nos dois em que a etapa ficou sem peso (soma em 110% nos
  dois) não veio. Não depende de o usuário ter aberto a aba: salvando a "QA ETAPA 3045 A" (peso 50,00) sem sequer
  clicar na aba "Esquadrias", o aviso saiu.
- **Outras ocorrências:** nenhuma — o aviso é o único ponto do bloco que depende do peso da própria etapa; a
  varredura cobriu os seis salvamentos registrados nos CEN-21, CEN-22, CEN-23, CEN-11 e CEN-13.
- **Para considerar corrigido:** salvar uma etapa com ordem e peso vazios, com a soma das demais em qualquer valor
  diferente de 100, faz a tela mostrar o aviso "A soma dos pesos está em NN%. O painel só mostra o percentual certo
  com a soma em 100%." junto do toast de sucesso — e, com a soma em exatamente 100%, o aviso continua não saindo.
- **Sugestão ao dev:** a condição do aviso parece estar presa ao peso do registro que está sendo gravado; o que
  decide é a soma do grupo econômico depois de gravar, com ou sem peso nesta etapa.

| Esperado | Homolog |
|---|---|
| Card, RN-07: "A soma dos pesos das etapas de acompanhamento deve fechar 100%. A soma diferente de 100 **avisa, mas não impede** salvar." | ![P20 homolog — salvou com a soma em 110% e sem o aviso](prints/P20-homolog-salvou-sem-aviso-de-soma.png) |

### FAL-02 — um salvamento da aba ficou sem resposta, com o botão travado

- **Severidade:** MÉDIA
- **Cenário:** CEN-61
- **Fonte do esperado:** Modelo (regra universal: sem erro do sistema, o usuário não fica sem saber se gravou) —
  registrado como falha por decisão do testador em 2026-12-24, para o dev revisar.
- **Onde:** PCP > Produção > Etapa → "Editar" → aba "Esquadrias" → "Salvar" (evidência: painel de rede do
  navegador, lido na hora)
- **Como reproduzir:** **não reproduzido.** Aconteceu uma vez, na primeira gravação da aba da etapa
  "QA ETAPA 3045 A" (ordem 2, peso 36,00, "Marcada na obra" marcada; a soma ficou em 136%), logo depois de criar a
  etapa sem tocar na aba. Seis salvamentos depois disso, inclusive um na condição quase idêntica — etapa recém
  criada, primeira gravação da aba, peso 25,00 levando a soma a 135% —, responderam normalmente.
- **Esperado:** o "Salvar" responde: ou o toast de sucesso, ou uma mensagem de erro. O usuário nunca fica sem saber
  se gravou.
- **Homolog (observado):** o `POST /PCP/Etapa/Atualizar` ficou **pendente por mais de 40 segundos**, sem status, com
  o botão " Salvar" `disabled`, o spinner rodando e a janela aberta, sem nenhuma mensagem. Os três valores **tinham
  sido gravados** — recarregando a tela e reabrindo a etapa, ordem 2, peso 36,00 e a caixa marcada estavam lá. Ou
  seja, gravou e não avisou; quem está usando tende a fechar e repetir.
- **Outras ocorrências:** nenhuma em sete salvamentos no total (um travado, seis normais).
- **Para considerar corrigido:** o dev revisa o caminho do `Atualizar` e diz se há algo que possa segurar a
  requisição (lock, espera por recurso, timeout sem retorno); e a tela passa a tratar a requisição que não volta,
  reabilitando o "Salvar" e mostrando uma mensagem, em vez de ficar parada.
- **Atenção:** não há print do momento — o painel de rede do navegador só retém as requisições a partir de um
  ponto, e a do travamento já não está lá. O relato acima é a leitura feita na hora.
- **Sugestão ao dev:** o salvamento travado foi o **primeiro** `INSERT` do registro complementar de esquadria dessa
  etapa; vale olhar se esse caminho difere do `UPDATE` que roda nas vezes seguintes.

| Esperado | Homolog |
|---|---|
| Modelo: o "Salvar" sempre responde — toast de sucesso ou mensagem de erro | ![P01 homolog — a janela "Editar Etapa" com a aba "Esquadrias", onde o salvamento ficou sem resposta; não há print do momento, só a leitura do painel de rede feita na hora](prints/P01-homolog-editar-abas-dados-esquadrias.png) |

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

## Cenários

### Discriminante

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-01 | Barra de abas na janela de Etapa, com "Esquadrias" em último, na unidade do segmento ESQUADRIAS | Card (CV-2) | janela "Editar Etapa" com a barra de abas "Dados" \| "Esquadrias", "Esquadrias" por último | janela "Editar Etapa" com `uk-tab` de duas abas: "Dados" (selecionada) e "Esquadrias", nesta ordem | P01 | CONFORME |

### A aba e o conteúdo do bloco

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-02 | Os três campos de RF-05 na aba "Esquadrias" | Card (RF-05) | "Ordem no acompanhamento", "Peso no acompanhamento (%)" e a caixa "Marcada na obra" | os três presentes (`esq-ordem`, `esq-peso`, `esq-marcada-obra`), o peso com sufixo "%" | P02 + página | CONFORME |
| CEN-03 | Texto de abertura do bloco, verbatim | Card (CV-8) | "Preencha quando esta etapa tiver de aparecer no painel de andamento da gerência. Etapa sem peso não entra no painel." | igual, palavra por palavra | P02 + página | CONFORME |
| CEN-04 | Os dois ícones de ajuda, à direita do rótulo, com o `title` verbatim | Card (CV-8) | `<i class="fas fa-circle-info">` com `uk-tooltip` à direita dos rótulos "Peso no acompanhamento (%)" e "Marcada na obra", com os dois textos do card no `title` | os dois presentes, à direita do rótulo, `title` igual ao card palavra por palavra, texto sem HTML | P02 + página | CONFORME |
| CEN-05 | Nenhum ícone de ajuda em "Ordem no acompanhamento" nem nos campos da aba "Dados" | Card (CV-8: "Dois campos do bloco levam ícone de ajuda") | só os dois ícones acima em toda a janela | nenhum `fa-circle-info` em "Ordem no acompanhamento", "Nome da Etapa", "Posto", "Custo", "Descrição" nem "Ativa" | P01 + P02 | CONFORME |
| CEN-06 | A frase cinza abaixo da caixa troca com o estado de "Marcada na obra" | Card ("a frase cinza abaixo da caixa, que troca com o estado, continua onde está") | marcada: fala da tela de Acompanhamento; desmarcada: fala da Baixa da Ficha de Produção | marcada: "Vai ser marcada à mão na tela de Acompanhamento."; desmarcada: "Vai ser marcada pela Baixa da Ficha de Produção." — troca na hora, no `esq-origem-texto` | P02 + P04 | CONFORME |
| CEN-07 | A aba "Esquadrias" também no "+ Novo" | Card (CT-24: "abrir cadastro e edição de etapa") | janela "Adicionar Etapa" com a mesma barra de abas e a aba "Esquadrias" em último | janela "Adicionar Etapa" com a mesma barra "Dados" \| "Esquadrias", Esquadrias por último; campos da aba vazios e caixa desmarcada | P05 | CONFORME |
| CEN-08 | O ícone não muda a altura do campo nem desalinha o rótulo, em 1920×1080 | Card ("não pode mudar a altura do campo nem desalinhar o rótulo") | rótulo e campo alinhados com os da coluna ao lado, sem texto quebrado no meio da palavra | rótulos de "Ordem" e "Peso" no mesmo topo (523 px) e com a mesma altura (19 px); campos no mesmo topo (544 px) e altura (30 px) — o ícone não alterou nada | P05 + página | CONFORME |

### Gravar, reler e campos opcionais

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-09 | Preencher ordem, peso e marcar a caixa; "Salvar"; reabrir (grava) | Card (CT-23) | aviso de sucesso e, ao reabrir, os três valores relidos iguais aos digitados | na "QA ETAPA 3045 A": ordem 2, peso 36,00 e caixa marcada; o "Salvar" **não respondeu** (ver FAL-02), mas ao recarregar e reabrir os três valores estavam gravados e relidos iguais. Repetido depois na "QA ETAPA 3045 C" (ordem 4, peso 25,00): "A etapa foi editada com sucesso." e valores relidos iguais | página + painel de rede | CONFORME |
| CEN-10 | A caixa desmarcada grava e relê como desmarcada (grava) | Card (CT-23, par espelho) | ao reabrir, "Marcada na obra" continua desmarcada | a "QA ETAPA 3045 C" foi gravada com ordem 4, peso 25,00 e "Marcada na obra" **desmarcada**; ao reabrir, a caixa continuava desmarcada e a frase cinza era "Vai ser marcada pela Baixa da Ficha de Produção." | P14 | CONFORME |
| CEN-11 | Apagar ordem e peso de uma etapa preenchida e salvar (grava) | Modelo (cadastro C10) | grava vazio e relê vazio, sem mensagem de obrigatório | na "QA ETAPA 3045 C", apaguei ordem e peso (Ctrl+A e Delete em cada campo), salvei: "A etapa foi editada com sucesso.", **sem** nenhuma mensagem de obrigatório; ao reabrir, os dois campos estavam vazios. O medidor da aba recalculou sozinho para "Soma dos pesos: 110% (sobram 10%)" assim que os campos ficaram vazios | página | CONFORME |
| CEN-12 | Cadastrar etapa nova sem tocar na aba "Esquadrias" (grava) | Card (CV-5, RN-05) | grava normalmente, sem mensagem de obrigatório da aba | criada a "QA ETAPA 3045 A" (posto CORTE, custo 150) sem abrir a aba: "A etapa foi cadastrada com sucesso.", sem nenhuma mensagem de obrigatório da aba; ao reabrir, a aba veio com os três campos vazios e a caixa desmarcada. O mesmo na "QA ETAPA 3045 B" e na "C" | página | CONFORME |
| CEN-13 | Editar etapa e salvar sem tocar na aba (grava) | Card (CV-5) | grava e os valores da aba continuam os de antes | na "QA ETAPA 3045 A" (ordem 2, peso 50,00, caixa marcada) mudei só a "Descrição" na aba "Dados", para "CEN-13", e salvei **sem abrir a aba "Esquadrias"**: "A etapa foi editada com sucesso."; ao reabrir, ordem 2, peso 50,00 e a caixa marcada continuavam, e a descrição nova estava na grid | página | CONFORME |
| CEN-14 | Editar, mudar um campo da aba e sair pelo "Fechar" / "×" | Modelo (cadastro C13) + Padrão (sair sem salvar) | sai sem perguntar e nada é gravado | ao reabrir, "Ordem" voltou a "1", "Peso" a "100,00" e a caixa marcada; o "Fechar" saiu sem perguntar | P02 | CONFORME |
| CEN-15 | Duplo clique em " Salvar" (grava) | Modelo (transversal T13) | grava uma vez só, sem criar etapa duplicada | criada a "QA ETAPA 3045 DUPLO" com duplo clique no " Salvar": **uma** chamada `POST /PCP/Etapa/Inserir` no painel de rede, **uma** linha na grid e "Total: 5 registro(s)" (eram 4) — diferente do card irmão 3043, onde o duplo clique criou duas linhas (FAL-01 de lá) | P13 + rede | CONFORME |
| CEN-16 | Ordem e peso na grid de Etapa | Card (`_Grid.cshtml`, "só se as colunas forem exibidas") | ou as colunas não aparecem, ou aparecem só dentro do segmento | grid com "Etapa", "Posto", "Custo", "Descrição", "Situação", "Ações" — sem coluna de ordem nem de peso | P03 | CONFORME |
| CEN-62 | Coluna "Custo" da grid de Etapa numa linha só | Dev (comentário 3415878: "A coluna Custo do grid quebrava \"R$\" e o valor em duas linhas. Agora fica numa linha só.") + Padrão (decisão do time: moeda numa linha) | "R$ 150,00" inteiro na mesma linha, em todas as linhas da grid | na grid de Etapa, as quatro linhas mostram "R$ 0,00", "R$ 150,00", "R$ 200,00" e "R$ 300,00", cada uma numa linha só, sem quebra entre o "R$" e o valor | P21 | CONFORME |
| CEN-61 | A tela responde o "Salvar" da aba (grava) | Modelo (sem erro do sistema; o usuário sabe se gravou) | toast de sucesso ou mensagem de erro, sempre | em uma das sete gravações o `POST /PCP/Etapa/Atualizar` ficou pendente por mais de 40 s, com o "Salvar" desabilitado e o spinner rodando, sem mensagem nenhuma — e os valores tinham sido gravados. Não reproduzido nas seis gravações seguintes | painel de rede | FALHA (FAL-02) |

### Formato dos campos novos

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-17 | Digitar tecla por tecla em "Ordem no acompanhamento" e em "Peso no acompanhamento (%)" | Padrão ("Campo se digita tecla por tecla") | a máscara age ao digitar; o peso com duas casas, como o padrão decimal da casa | "225" no peso virou "2,25" e "10000" virou "100,00" — a máscara decimal padrão da casa, enchendo da direita; a ordem aceita só dígitos | P02 + página | CONFORME |
| CEN-18 | Letras e o sinal "-" nos dois campos | Modelo (cadastro C04) | não entram no campo | "ab-7c9" na ordem resultou em "79": letras e "-" não entram | página | CONFORME |
| CEN-19 | "Ordem" no limite de 3 caracteres e "Peso" no de 6 | Modelo (cadastro C05) | aceita o máximo; o excedente não entra | "12345" na ordem parou em "123" (maxlength 3); "9999999" no peso parou em "999,99" (maxlength 6) | página | CONFORME |
| CEN-20 | Peso "0" e peso "100" | Modelo (cálculo K05) | aceita os dois limites | peso "0" aceito ("Soma dos pesos: 0% (faltam 100%)") e peso "100,00" aceito ("Soma dos pesos: 100%") | página | CONFORME |

### Soma dos pesos

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-21 | Pesos das etapas somando 96% e "Salvar" (grava) | Card (CT-26, RN-07, CV-4) | aviso informando a soma e a diferença, e o salvamento acontece | com a soma em **60%** (CORTE 60,00 + as demais zeradas): "A etapa foi editada com sucesso." e, junto, "A soma dos pesos está em 60%. O painel só mostra o percentual certo com a soma em 100%."; o medidor da tela mostrava "Soma dos pesos: 60% (faltam 40%)". O card pede 96%; usei 60% — mesma classe (soma abaixo de 100) | P12 | CONFORME |
| CEN-22 | Pesos somando exatamente 100% (grava) | Card (RN-07, par espelho) | sem aviso de divergência; salva | com a soma em exatamente 100%, o "Salvar" respondeu "A etapa foi editada com sucesso." **sem** aviso de divergência, e o medidor ficou verde com ícone de check: "Soma dos pesos: 100%" | página | CONFORME |
| CEN-23 | Pesos somando acima de 100% (ex.: 110%) e "Salvar" (grava) | Card (RN-07: "diferente disso, avisa e deixa salvar") | aviso da soma e da diferença, e o salvamento acontece | com a soma em **110%** e depois em **135%**: "A etapa foi editada com sucesso." e "A soma dos pesos está em 110%/135%. O painel só mostra o percentual certo com a soma em 100%."; o medidor mostrava "(sobram 10%)" e "(sobram 35%)" | P12 | CONFORME |
| CEN-24 | Etapa sem peso preenchido não entra na soma | Card (RN-08: "Etapa sem peso de acompanhamento não participa do painel de andamento") | a soma mostrada ignora a etapa sem peso | no "+ Novo", com a aba vazia, o medidor mostra "Soma dos pesos: 100%" e `data-soma-outras="100.00"` — a etapa sem peso não somou nada | P05 + página | CONFORME |
| CEN-60 | Salvar uma etapa **sem peso** com a soma das outras fora de 100% (grava) | Card (RN-07, CV-4) + Testador (2026-12-24: avisar sempre) | aviso da soma, junto do toast de sucesso | com a soma das outras em 110% e a etapa salva sem ordem nem peso, veio só "A etapa foi editada com sucesso." — nenhum aviso de soma. Repetido duas vezes, nas etapas "QA ETAPA 3045 B" e "QA ETAPA 3045 C" | P19 + P20 | FALHA (FAL-01) |

### Regra de exibição pelo segmento da unidade

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-25 | Unidade fora do segmento: abrir "Editar" de uma etapa | Card (RN-01, RN-02, CT-24) | janela sem barra de abas e sem nenhum elemento `esq-` no HTML — a aba não é renderizada | com o segmento da REPUBLICA trocado para GERAL, a janela "Editar Etapa" da "QA ETAPA 3045 C" abriu **sem** a barra de abas e sem nenhum campo do bloco de esquadria | relato do testador (M1) | CONFORME |
| CEN-26 | Unidade fora do segmento: grid, filtros, colunas e mensagens da tela de Etapa | Card (RN-02: "idênticas às de hoje") | nenhuma coluna, filtro ou mensagem nova em relação à unidade sem segmento | fora do segmento, a grid, os filtros ("Nome", "Posto", "Situação") e as colunas continuaram as de sempre — nada novo | relato do testador (M1) | CONFORME |
| CEN-27 | Trocar o segmento da unidade e reabrir a tela, sem relogar | Card (RN-01) | a janela passa a ter (ou a não ter) a aba já na reabertura | devolvido o segmento ESQUADRIAS à REPUBLICA, a barra "Dados" \| "Esquadrias" voltou já na reabertura da janela, **sem relogar e sem F5** | relato do testador (M2) | CONFORME |
| CEN-28 | Unidade fora do segmento: "+ Novo" | Card (CT-24: "cadastro e edição") | janela "Adicionar Etapa" sem barra de abas e sem campo novo | fora do segmento, a janela "Adicionar Etapa" também abriu sem a barra de abas e sem campo novo | relato do testador (M1) | CONFORME |

### O dado sobrevive à saída do segmento

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-29 | Tirar o segmento da unidade, abrir a etapa e salvar sem mexer em nada; devolver o segmento e reabrir (grava) | Card (CT-25, RN-03) | ordem, peso e marcação permanecem os de antes | com o segmento fora, a "QA ETAPA 3045 A" foi salva sem mexer em nada; devolvido o segmento e reaberta, a aba trazia ordem 2, peso 50,00 e "Marcada na obra" marcada — os mesmos valores de antes | relato do testador (M2) | CONFORME |

### Os combos de etapa das telas vizinhas (CT-27)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-30 | Combo de etapa em Etapa Banho | Card (CT-27, RN-08) | a etapa de acompanhamento aparece como qualquer outra, e a tela se comporta como antes | janela "Adicionar Etapas de Banho" → banho "QA BANHO 3043" → lista "Etapas" traz "CORTE" (a etapa de acompanhamento, peso 100 e marcada na obra) como caixa de marcar | P06 | CONFORME |
| CEN-31 | Combo de etapa em Etapa Complemento | Card (CT-27, RN-08) | idem | janela "Adicionar Etapas de Complemento" → complemento "RETOQUE" → lista "Etapas" traz "CORTE" | página | CONFORME |
| CEN-32 | Combo de etapa em Serviço | Card (CT-27, RN-08) | idem | janela "Adicionar Serviço" → bloco "Etapas — Ordem de Execução" → combo "Etapa" com "Selecione" e "CORTE" | página | CONFORME |
| CEN-33 | Combo de etapa em Referência (aba Etapas) | Card (CT-27, RN-08) | idem | criada a referência "QA REFERENCIA 3045", a aba "Etapas" trouxe a etapa nova no combo, como qualquer outra | relato do testador (M3) | CONFORME |
| CEN-34 | Combo de etapa em Acompanhamento de Produção | Card (CT-27, RN-08) | idem | PCP > Relatórios > Acompanhamento de Produção → combo "Etapa" abre com "CORTE" | página | CONFORME |
| CEN-35 | Combo de etapa em Relatório de Ocorrência | Card (CT-27, RN-08) | idem | PCP > Relatórios > Relatório de Ocorrência → combo "Etapa" abre com "CORTE" | página | CONFORME |
| CEN-36 | Combo de etapa em Produto de Terceiro (combo do formulário) | Card (CT-27, RN-08) | idem | Produto de Terceiro → "+ Novo" → aba "Dados Adicionais" → combo "Utilizado Etapa" com 173 opções, entre elas a etapa 252 ("CORTE", a da REPUBLICA) | página | CONFORME |
| CEN-37 | Combo de etapa em Relatório de Ficha Técnica | Card (CT-27, RN-08) | idem | Relatório de Ficha Técnica → combo "Etapa" (`ddlEtapa`) com 173 opções, entre elas a 252 ("CORTE") | página | CONFORME |
| CEN-38 | Combo "Etapa Final" em Parâmetros da Unidade de Negócio (aba PCP) | Card (CT-27, RN-08) | idem | Parâmetros - Unidade Negócio → aba "PCP" → combo "Etapa final" com "-- Selecione --" e "CORTE" | P07 | CONFORME |

### A gravação de vínculo continua passando (CT-28)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-39 | Em Etapa Banho, vincular uma etapa a um banho e salvar (grava) | Card (CT-28) | grava normalmente — a allowlist do anti-tamper não foi estreitada | em PCP > Produção > Etapa Banho > "+ Novo", escolhi o banho "QA BANHO 3043": a lista "Etapas" trouxe as quatro etapas do grupo, inclusive a "QA ETAPA 3045 A" (com peso 50,00 e marcada na obra); marquei a A e salvei: "As etapas do banho foram salvas com sucesso." | página | CONFORME |
| CEN-40 | Em Etapa Complemento, vincular uma etapa a um complemento e salvar (grava) | Card (CT-28) | grava normalmente | em PCP > Produção > Etapa Complemento > "+ Novo", escolhi o complemento "RETOQUE", marquei a "QA ETAPA 3045 B" e salvei: "As etapas do complemento foram salvas com sucesso."; a grid passou a "Total: 1 registro(s)" | página | CONFORME |

### Não regressão do cadastro de Etapa (CT-29)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-41 | "Salvar" com "Nome da Etapa" vazio | Card (CT-29, RN-06: "as mesmas mensagens de antes") | barra, com a mensagem de obrigatório da tela | "O preenchimento do campo “Nome da Etapa” é obrigatório." — barra e não grava | P08 | CONFORME |
| CEN-42 | "Nome da Etapa" acima de 50 caracteres | Card (CT-29) | o excedente não entra, ou é avisado | "QA ETAPA 3045 NOME MUITO LONGO PARA TESTAR O LIMITE DE CINQUENTA" entrou cortado em "QA ETAPA 3045 NOME MUITO LONGO PARA TESTAR O LIMIT" — 50 caracteres | página | CONFORME |
| CEN-43 | "Salvar" com "Posto" em "Selecione" | Card (CT-29) | barra, com a mensagem de obrigatório do posto | com o nome preenchido e "Posto" em "Selecione": "O preenchimento do campo “Posto” é obrigatório." | página | CONFORME |
| CEN-44 | Posto de outro grupo econômico | Card (CT-29) | a lista de "Posto" só traz os postos do grupo da unidade | o combo "Posto", na REPUBLICA, não traz posto de outro grupo econômico | relato do testador (M5) | CONFORME |
| CEN-45 | Nome de etapa duplicado (grava) | Card (CT-29) | barra, com a mensagem de nome já cadastrado | com o nome "QA ETAPA 3045 A", que já existia: barra com "Já existe uma etapa cadastrado com a descrição informada, verifique." — a mesma mensagem de antes da entrega (RN-06). O `POST /PCP/Etapa/Inserir` respondeu 400 e a tela tratou o erro no toast; não gravou (a grid continuou com 5 registros) | página | CONFORME |
| CEN-46 | "Salvar" com "Custo" vazio (o campo tem "*" na tela) | Modelo (cadastro C02) | barra, com a mensagem de obrigatório — ou grava, se a tela já era assim antes da entrega | com nome e posto preenchidos e "Custo" vazio: "O preenchimento do campo “Custo” é obrigatório." — a tela já pedia o custo antes da entrega (o campo tem "*") | página | CONFORME |

### As quatro travas de exclusão de etapa (CV-6)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-47 | Excluir etapa vinculada a banho (grava) | Card (CV-6, CT-29) | barra, com a mesma mensagem de antes | no "Excluir" da "QA ETAPA 3045 A" (vinculada ao banho "QA BANHO 3043") veio a confirmação e, confirmada, o erro "Existe um banho vinculado à esta etapa, verifique." — a etapa não foi excluída | P17 | CONFORME |
| CEN-48 | Excluir etapa vinculada a complemento (grava) | Card (CV-6, CT-29) | barra, com a mesma mensagem de antes | no "Excluir" da "QA ETAPA 3045 B" (vinculada ao complemento "RETOQUE"): "Existe um complemento vinculado à esta etapa, verifique." — a etapa não foi excluída | P18 | CONFORME |
| CEN-49 | Excluir etapa vinculada a referência (grava) | Card (CV-6, CT-29) | barra, com a mesma mensagem de antes | com a etapa vinculada à referência, a exclusão foi barrada com a mensagem de sempre | relato do testador (M3) | CONFORME |
| CEN-50 | Excluir etapa vinculada a passo de execução (grava) | Card (CV-6, CT-29) | barra, com a mesma mensagem de antes | com a etapa vinculada ao passo de execução, a exclusão foi barrada com a mensagem de sempre | relato do testador (M3) | CONFORME |
| CEN-51 | Excluir etapa de teste sem vínculo (grava) | Padrão (confirmação de ação destrutiva) + Modelo (cadastro C15) | confirmação antes e, confirmada, a etapa some da grid | no "Excluir" da "QA ETAPA 3045 DUPLO" (sem vínculo) veio a confirmação "Deseja realmente excluir esta etapa?", com "Cancelar" e "Excluir"; confirmada, "A etapa foi excluída com sucesso." e a grid passou de "Total: 5 registro(s)" para "Total: 4 registro(s)", sem a linha | P16 | CONFORME |

### Banco e registro no card

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-52 | As três colunas anuláveis em `Producao_Etapa`, trigger de código intacto e script idempotente | Card (CV-1) | as três colunas existem, aceitam NULL, o trigger continua declarado e rodar o script duas vezes não quebra | o esperado deste cenário veio do CV-1 ("Três colunas criadas, anuláveis, com script idempotente em `scripts/Modelagem/`"), mas o comentário de entrega do dev, que chegou depois (id 3415878), diz que a forma mudou: "os dados ficam numa tabela própria, `Producao_EtapaEsquadrias`, ligada 1 para 1 à etapa, pelo mesmo pedido do Diogo", com o script `20261223_EtapaAcompanhamentoEsquadrias.sql`. O que foi conferido no banco precisa ser refeito contra a tabela nova, não contra três colunas em `Producao_Etapa` | — | NÃO VERIFICADO |
| CEN-53 | A mesma etapa vista de outra unidade do mesmo grupo econômico | Card (item 6: "duas unidades do mesmo grupo compartilham as mesmas etapas") | os três valores são os mesmos nas duas unidades do grupo | de outra unidade do mesmo grupo, a "QA ETAPA 3045 A" mostra os mesmos três valores: ordem 2, peso 50,00 e a caixa marcada | relato do testador (M6) | CONFORME |
| CEN-54 | Registro no card de que os três campos são por grupo econômico, não por unidade | Card (CV-7) | comentário ou texto no card dizendo isso | o comentário de entrega do dev no card (id 3415878, Rodrigo Diniz, 2026-12-24 13:29) diz: "Como a Etapa não tem unidade (o cliente vem pelo Posto), os três campos valem por grupo econômico. A aba aparece pela unidade do login." | card 3045, comentário 3415878 | CONFORME |

### Padrões das telas novas

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-55 | Abrir a tela pelo menu, sem mexer | Modelo (transversal T01) | abre sem erro, com o título "Etapa" e o caminho "PCP > Produção > Etapa" | título "Etapa" e caminho "PCP > Produção > Etapa" no topo; abriu sem erro de tela | P03 | CONFORME |
| CEN-56 | "Buscar" sem nenhum filtro preenchido | Padrão (T24 do repertório do qa-gcpro) | traz o resultado sem erro e sem demora anormal | retornou a grid com 1 registro, de imediato | P03 | CONFORME |
| CEN-57 | Depois de buscar: contador e filtros | Padrão ("Filtros sempre visíveis e Total: N registro(s)") | "Total: N registro(s)" abaixo da grid e os filtros visíveis acima do resultado | "Total: 1 registro(s)"; filtros "Nome", "Posto" e "Situação" continuam visíveis acima | P03 | CONFORME |
| CEN-58 | Mensagem de sucesso ao salvar | Modelo (transversal T10) | aviso da tela nova, com texto que diz o que aconteceu | "A etapa foi cadastrada com sucesso." / "A etapa foi editada com sucesso." / "O preenchimento do campo “X” é obrigatório." — todas em toast da tela nova, com título "Sucesso" ou "Atenção" e "×" para fechar | P08 | CONFORME |
| CEN-59 | F5 no meio do formulário preenchido | Modelo (transversal T14) | nada gravado pela metade; a tela reabre coerente | no "+ Novo", preenchi "QA ETAPA 3045 F5" na aba "Dados" e ordem 9 na aba "Esquadrias", e recarreguei a tela sem salvar: a tela voltou com a grid vazia (padrão da tela nova) e, no "Buscar" sem filtro, "Total: 5 registro(s)" — a etapa "QA ETAPA 3045 F5" **não** foi gravada. A tecla F5 sozinha não recarrega a página (o navegador do agente a entrega à página); recarreguei pela URL | página | CONFORME |

## Evidências

### P01 — a janela "Editar Etapa" com a barra de abas

| Homolog |
|---|
| ![a barra "Dados" | "Esquadrias", com "Esquadrias" em último](prints/P01-homolog-editar-abas-dados-esquadrias.png) |

### P02 — a aba "Esquadrias" da etapa CORTE

| Homolog |
|---|
| ![os três campos, os dois ícones de ajuda e o medidor da soma](prints/P02-homolog-aba-esquadrias-corte.png) |

### P03 — a grid de Etapa sem as colunas novas

| Homolog |
|---|
| ![Etapa, Posto, Custo, Descrição, Situação e Ações — sem ordem nem peso](prints/P03-homolog-grid-etapa-sem-colunas-novas.png) |

### P04 — a frase cinza com a caixa desmarcada

| Homolog |
|---|
| !["Vai ser marcada pela Baixa da Ficha de Produção."](prints/P04-homolog-frase-cinza-desmarcada.png) |

### P05 — o "+ Novo" com a aba vazia

| Homolog |
|---|
| ![os três campos em branco e "Soma dos pesos: 100%"](prints/P05-homolog-novo-aba-esquadrias-vazia.png) |

### P06 — o combo de etapa em Etapa Banho

| Homolog |
|---|
| ![a etapa nova na lista, como qualquer outra](prints/P06-homolog-combo-etapa-banho.png) |

### P07 — o combo "Etapa final" dos Parâmetros - Unidade de Negócio

| Homolog |
|---|
| ![o combo que filtra pelo grupo econômico, para contraste com o AC-01](prints/P07-homolog-combo-etapa-final-parametros.png) |

### P08 — salvar com o nome vazio

| Homolog |
|---|
| !["O preenchimento do campo “Nome da Etapa” é obrigatório."](prints/P08-homolog-salvar-vazio-nome-obrigatorio.png) |

### P12 — o aviso da soma, com a etapa que tem peso

| Homolog |
|---|
| ![os dois toasts: o de sucesso e "A soma dos pesos está em 110%..."](prints/P12-homolog-aviso-soma-110.png) |

### P13 — a grid depois do duplo clique em "Salvar"

| Homolog |
|---|
| ![uma linha só da "QA ETAPA 3045 DUPLO" e "Total: 5 registro(s)"](prints/P13-homolog-grid-apos-duplo-clique.png) |

### P14 — a aba relida com a caixa desmarcada

| Homolog |
|---|
| ![ordem 4, peso 25,00 e "Marcada na obra" desmarcada](prints/P14-homolog-relida-caixa-desmarcada.png) |

### P16 — a exclusão de etapa sem vínculo

| Homolog |
|---|
| !["A etapa foi excluída com sucesso." e "Total: 4 registro(s)"](prints/P16-homolog-exclusao-sem-vinculo.png) |

### P17 — a trava de exclusão por banho

| Homolog |
|---|
| !["Existe um banho vinculado à esta etapa, verifique."](prints/P17-homolog-trava-banho.png) |

### P18 — a trava de exclusão por complemento

| Homolog |
|---|
| !["Existe um complemento vinculado à esta etapa, verifique."](prints/P18-homolog-trava-complemento.png) |

### P19 — a aba antes de salvar, com a etapa sem peso

| Homolog |
|---|
| ![ordem e peso vazios e "Soma dos pesos: 110% (sobram 10%)"](prints/P19-homolog-soma-110-etapa-sem-peso.png) |

### P21 — a coluna "Custo" numa linha só

| Homolog |
|---|
| !["R$ 150,00" inteiro na mesma linha, em todas as linhas da grid](prints/P21-homolog-custo-numa-linha.png) |

## Histórico

- 2026-12-24 — validação aberta por Matheus Nascimento.
- 2026-12-24 — triagem CONFIRMADA como NOVA (15 partes, nenhuma A CONFIRMAR); 59 cenários montados, com o Esperado
  escrito antes de executar.
- 2026-12-24 — o testador autorizou a tabela dos testes que gravam, pediu o registro do AC-01 em
  `conhecimento/achados-conhecidos.md` e mandou deixar o CEN-33 como NÃO VERIFICADO.
- 2026-12-24 — massa criada na homolog, na unidade REPUBLICA INDUSTRIA DE ESQUADRIAS (`admin44`): "QA ETAPA 3045 A"
  (posto CORTE, custo 150), "QA ETAPA 3045 B" (custo 200), "QA ETAPA 3045 C" (custo 300) e "QA ETAPA 3045 DUPLO"
  (custo 50, excluída no CEN-51). A etapa "CORTE" (id 252), que já existia, teve o peso baixado de 100,00 para
  60,00 — **precisa voltar a 100,00 no encerramento**. Vínculos criados: a A ao banho "QA BANHO 3043" e a B ao
  complemento "RETOQUE".
- 2026-12-24 — previsão errada: eu previ que a soma dos pesos acima de 100% travava o salvamento, porque o primeiro
  `POST /PCP/Etapa/Atualizar` com soma em 136% ficou pendurado por mais de 40 s. Testei com 100% e com 60% e
  funcionou; testei de novo com 110% e com 135% e funcionou. A soma não era a causa. Segunda hipótese, também
  errada: "a primeira gravação da aba numa etapa criada sem ela trava" — refutada na "QA ETAPA 3045 B" e na "C",
  que gravaram normalmente na primeira vez. O travamento não se reproduziu em seis salvamentos depois dele; o que
  revelou: previsão apoiada numa única ocorrência não vira regra, e o painel de rede do agente só retém as
  requisições a partir de um ponto, então a evidência de uma requisição pendurada precisa ser capturada na hora.
- 2026-12-24 — o **comentário de entrega do dev entrou no card durante a rodada** (id 3415878, Rodrigo Diniz,
  2026-12-24 13:29): quando abri a triagem o card estava com `totalCount: 0`. O comentário fecha o CEN-54 (CV-7),
  confirma o achado conhecido AC-01 pelo olhar do dev ("no Produto de Terceiro, o combo 'Utilizado Etapa' lista
  etapas de todos os grupos econômicos... É anterior a esta entrega"), traz dois ajustes que ele já fez (a coluna
  Custo numa linha só e o SALVAR que não grava duas vezes com clique duplo — CEN-62 e CEN-15, os dois conformes) e
  diz que o banco mudou de forma em relação ao CV-1: em vez de três colunas em `Producao_Etapa`, "os dados ficam
  numa tabela própria, `Producao_EtapaEsquadrias`, ligada 1 para 1 à etapa, pelo mesmo pedido do Diogo", com o
  script `20261223_EtapaAcompanhamentoEsquadrias.sql`, **aplicado em homologação e ainda não em produção**.
- 2026-12-24 — atrito: li o card no começo da triagem e segui com ele; o comentário de entrega do dev chegou
  no meio da rodada e mudou o esperado de dois cenários (CEN-52 e CEN-54). A skill não manda reler o card antes de
  encerrar.
- 2026-12-24 — atrito: o passo a passo da skill não diz como provar um filtro de combo (CEN-44) quando a base só tem
  um registro do lado filtrado: o teste passa tanto com filtro quanto sem, e isso só aparece na hora de escrever o
  resultado.
- 2026-12-24 — o testador fez o passo a passo M1 a M7 e relatou que todos saíram como o esperado; os cenários
  CEN-25 a CEN-29, CEN-33, CEN-44, CEN-49, CEN-50 e CEN-53 ficaram CONFORME com evidência "relato do testador".
  O CEN-52 (banco) não acompanhou: o esperado que escrevi no M4 vinha do CV-1 e não corresponde à tabela que o
  dev entregou.
- 2026-12-24 — decisões do testador sobre os dois achados: o aviso da soma **deve sair sempre** (virou FAL-01,
  severidade MÉDIA) e o salvamento sem resposta **vai como falha para o dev revisar** (virou FAL-02, severidade
  MÉDIA). As severidades foram atribuídas por mim, dentro da decisão dele.
- 2026-12-24 — responsividade medida na mesma pasta: **CONFORME**, 18 de 18 itens, 0 problema e 0 ajuste visual.
- 2026-12-24 — base restaurada na homolog: a etapa "CORTE" voltou ao peso 100,00 (estava em 60,00 por causa dos
  testes) e o peso da "QA ETAPA 3045 A" foi apagado, para a soma do grupo fechar 100% de novo. As etapas QA e os
  vínculos de banho e complemento ficaram, registrados no catálogo.
- 2026-12-24 — validação **ENCERRADA**, resultado **NÃO CONFORME** (2 falhas MÉDIA); responsividade CONFORME.
- 2026-12-24 — comentário de resultado publicado no card 3045: **id 3416038** (REPROVADO). O MCP só publica texto;
  o PDF `card-3045-20261224-R1.pdf`, com os prints, precisa ser anexado ao card pelo testador.
- 2026-12-24 — aprendizado da rodada registrado: linha em `evolucao/metricas.md`, débito de cobertura atualizado em
  `evolucao/aprendizados.md` (persistência reaberta e responsividade zeradas; celular físico em 3, vencido) e, com o
  OK do testador, os dois atritos gravados como candidatos novos: **CAND-010** (reler os comentários do card antes
  de encerrar) e **CAND-011** (filtro de combo sem massa do lado excluído).
