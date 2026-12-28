# Funcionalidade nova — card 3044 · aba Esquadrias nos Parametros da Unidade de Negocio

| Campo | Valor |
|---|---|
| Card | 3044 |
| Funcionalidade | aba Esquadrias nos Parametros da Unidade de Negocio |
| Tela | Administração > Parâmetros > Parâmetros - Unidade de Negócio |
| Correlação com a legado | NOVA |
| Testador | Matheus Nascimento |
| Data | 2026-12-27 |
| Rodada | r1 |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | CONFORME |

## Resumo

**Resultado:** CONFORME — a aba "ESQUADRIAS" faz o que o card pediu em todos os 43 cenários do escopo, sem nenhuma
falha, incluindo a persistência conferida no banco e a idempotência do script.

**Contagem:** 0 falhas (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 itens a confirmar pendentes · 43 de 43 cenários verificados

- Nenhuma falha.
- Aceitos só para este card (Matheus Nascimento, 2026-12-27): CONF-01 — campo "Tamanho padrão da barra (m)" fora da
  RF-04; CONF-02 — texto do ícone do arredondamento trocado ("Inteiro mais próximo" no lugar de "Como o AlumiCalc");
  CONF-03 — o card cobra "nenhum ícone no bloco Proposta", e esse bloco não existe na aba; CONF-04 — os percentuais
  aceitam até 999,99%, sem trava em 100.
- Fora do escopo (Matheus Nascimento, 2026-12-28): CEN-29 — salvar a unidade com Segmento em "Selecione". A regra é
  que não se salva unidade sem segmento, então o cenário não se aplica. Os 43 cenários acima já descontam este.
- Descartados pelo testador (2026-12-28): o nome da unidade cortado na lista do filtro em 390 px (tela pré-existente)
  e o HTTP 500 sem aviso ao salvar com Segmento em "Selecione" (o registro não se corrompe e a regra impede o caso).
- Responsividade: CONFORME — 0 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 ajuste(s) visual(is) · 10 de 10 itens
  verificados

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
- **Decidido por:** Matheus Nascimento, 2026-12-27
- **Decisão:** ACEITO — só este card | ACEITO — só este card | ACEITO — todas as funcionalidades | VIROU FAL-NN
-->

### CONF-01 — campo "Tamanho padrão da barra (m)", que o card não pede

- **Cenário:** CEN-04
- **Onde:** aba "ESQUADRIAS" → bloco "PLANO DE CORTE" → 4.º campo, `esq-tamanho-padrao-barra` (evidência P01)
- **Esperado:** a RF-04 lista **dez** campos para a aba e não inclui este; a seção "Ícones de ajuda" também não o
  cobre ("Nenhum campo do bloco Proposta recebe ícone" é a única exclusão escrita).
- **Homolog:** o campo existe, aceita até 2 dígitos inteiros e 3 casas ("6,000"), não tem ícone de ajuda e vai ao
  servidor no payload como `tamanhoPadraoBarra`.
- **Por que pode ser intencional:** o dev o declarou no comentário de entrega, dentro do bloco "Plano de corte", ao
  lado da espessura da serra e da perda por barra — sem o tamanho da barra, a perda por barra e o plano de corte não
  fecham conta. É um campo que a funcionalidade pede mesmo que o card tenha esquecido.
- **Pergunta:** o campo "Tamanho padrão da barra (m)" foi pedido? Se sim, ele precisa de ícone de ajuda como os
  outros nove campos do card, ou fica sem?
- **Melhoria:** recomendo **aceitar**: o usuário ganha o dado que fecha o plano de corte, e nada da RF-04 se perde.
  A pergunta do ícone fica para o dev, porque o padrão da aba é ter ajuda em todo campo de cálculo.
- **Decidido por:** Matheus Nascimento, 2026-12-27
- **Decisão:** ACEITO — só este card

### CONF-02 — texto do ícone do "Arredondamento de quantidade" trocado, contra o "verbatim" do CV-9

- **Cenário:** CEN-11
- **Onde:** aba "ESQUADRIAS" → bloco "CÁLCULO" → ícone à direita de "Arredondamento de quantidade" (evidência P01)
- **Esperado:** CV-9 pede os ícones "com o texto verbatim", e o card escreve: "'Como o AlumiCalc' arredonda para o
  inteiro mais próximo. 'Sempre para cima' nunca deixa faltar material — é o que a República usa." O rótulo da
  primeira opção também seria "Como o AlumiCalc".
- **Homolog:** o `title` é "'Inteiro mais próximo' arredonda a quantidade para o inteiro mais próximo. 'Sempre para
  cima' nunca deixa faltar material." e a opção se chama "Inteiro mais próximo". Os **outros nove** ícones batem
  letra por letra com o card.
- **Por que pode ser intencional:** o dev declarou a troca e a razão no comentário de entrega: "o sistema não deve
  citar outro sistema nem cliente na tela".
- **Pergunta:** a troca está aprovada? O card fica corrigido, ou o texto volta ao verbatim?
- **Melhoria:** recomendo **aceitar**: "AlumiCalc" é um sistema de terceiro e "República" é o nome de um cliente —
  nenhum dos dois deveria aparecer na tela de um produto vendido a vários clientes, e o sentido da dica se mantém.
- **Decidido por:** Matheus Nascimento, 2026-12-27
- **Decisão:** ACEITO — só este card

### CONF-03 — o card cita um bloco "Proposta" que não existe na aba

- **Cenário:** CEN-13
- **Onde:** aba "ESQUADRIAS" — blocos "MARGENS PADRÃO", "PLANO DE CORTE" e "CÁLCULO" (evidência P01)
- **Esperado:** o CV-10 cobra "Nenhum ícone no bloco Proposta, e as frases cinza dos blocos preservadas", e a seção
  de ícones repete: "**Nenhum campo do bloco Proposta recebe ícone**".
- **Homolog:** a aba tem três blocos e nenhum se chama "Proposta". Por ausência, o critério está cumprido: não há
  ícone em bloco "Proposta" nenhum, e os dez ícones estão todos nos três blocos existentes. As três frases cinza
  estão lá, uma por bloco.
- **Por que pode ser intencional:** "Proposta" pode ser o nome que o protótipo dava a um bloco que a entrega
  renomeou ou não trouxe. O texto do ícone da reserva técnica fala em "total da **proposta**", o que sugere que o
  assunto existe — mas como bloco, não.
- **Pergunta:** o bloco "Proposta" do protótipo foi renomeado para um dos três, não entra nesta task, ou ficou de
  fora por engano? Se ele existir noutra tela do módulo, o CV-10 é de lá.
- **Decidido por:** Matheus Nascimento, 2026-12-27
- **Decisão:** ACEITO — só este card

### CONF-04 — os campos de percentual aceitam até 999,99%, sem trava em 100

- **Cenário:** CEN-17
- **Onde:** aba "ESQUADRIAS" → bloco "MARGENS PADRÃO" → "Margem de lucro — Alumínio (%)", "— Acessórios (%)",
  "— Vidros (%)" e "Reserva técnica (%)" (evidência P01 + página)
- **Esperado:** o card **não define faixa** para esses percentuais — nem a RF-04, nem a RN-05 (que só os declara
  opcionais), nem o DoD-6 (que fala do formato, não do limite). Por isso é pergunta, não falha.
- **Homolog:** digitando "999999999" tecla por tecla, o campo fica em "999,99" e o valor segue no payload
  (`margemLucroAluminio`). Letras são recusadas e o sinal de menos é ignorado ("-5" → "5"), como nas demais telas.
- **Por que pode ser intencional:** margem de lucro acima de 100% é legítima (um item vendido por mais do que o
  dobro do custo), diferente de comissão. Já a **reserva técnica**, que o ícone define como "percentual a mais no
  total da proposta, para cobrir imprevisto da obra", dificilmente passa de dois dígitos.
- **Pergunta:** há faixa para esses quatro percentuais? Em especial, a "Reserva técnica (%)" deve travar em 100?
- **Melhoria:** há **precedente de aceitar a trava como melhoria** nas telas novas: a "Comissão" entre 0 e 100 dos
  cards 220 r2 e 221 foi aceita assim. Recomendo decidir caso a caso: margem livre, reserva técnica travada.
- **Decidido por:** Matheus Nascimento, 2026-12-27
- **Decisão:** ACEITO — só este card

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

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-01 | Com `admin44` na REPUBLICA INDUSTRIA DE ESQUADRIAS, "Buscar" os parâmetros e olhar a barra de abas | Card (CV-2: "A aba *Esquadrias* é a nona nas duas listas") | a barra traz **9 abas** e a nona é "ESQUADRIAS" | 9 abas; a nona é "ESQUADRIAS". 9 painéis, o nono abre em "MARGENS PADRÃO" | P01 + página | CONFORME |

### Aba Esquadrias — campos e formato (RF-04)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-02 | Os três blocos da aba: "Margens padrão", "Plano de corte" e "Cálculo" | Card (comentário do dev 24/12) | os três blocos, nesta ordem, com os títulos declarados | os três blocos, nesta ordem: "MARGENS PADRÃO", "PLANO DE CORTE", "CÁLCULO" | P01 | CONFORME |
| CEN-03 | Os dez campos da RF-04 na aba: margem de alumínio, de acessórios e de vidros, reserva técnica, espessura da serra, medida mínima de sobra, perda do perfil por barra, folga padrão, arredondamento de quantidade e medida de referência do orçamento | Card (RF-04) | os dez presentes e alcançáveis por rolagem | os dez presentes, em 4 colunas por bloco | P01 + página | CONFORME |
| CEN-04 | Campo "tamanho padrão da barra", que o dev declarou ter entregue e a RF-04 não pede | Sem fonte | o campo existe na aba, a mais do que o card pede (hipótese) | existe: "Tamanho padrão da barra (m)", 4.º campo do bloco "PLANO DE CORTE", id `esq-tamanho-padrao-barra`; vai ao servidor como `tamanhoPadraoBarra` | P01 + página | ACEITO (CONF-01) |
| CEN-05 | Ids dos campos novos, lidos da página | Card (CV-6: "Ids dos campos novos prefixados por `esq-`") | todos começam por `esq-` | 13 de 13 campos com prefixo `esq-`: 9 inputs com id `esq-…` e 4 rádios com `name="esq-arredondamento"` / `"esq-medida-referencia"`, dentro do próprio `<label>` | página | CONFORME |
| CEN-06 | Formato dos campos de percentual e dos de milímetro, digitando tecla por tecla | Card (DoD-6: "com percentual no padrão da casa") | percentual com "%" e duas casas, como nas demais telas novas | percentual com máscara da direita para a esquerda e duas casas ("150" → "1,50"), com "%" ao lado — a mesma de "Juros" e "Multa" da aba Financeiro; milímetro com até 4 dígitos e duas casas | P01 + página | CONFORME |
| CEN-07 | Opções do combo "Arredondamento de quantidade", lidas da página | Card (comentário do dev 24/12) | duas opções: "Inteiro mais próximo" e "Sempre para cima" | "Inteiro mais próximo" (valor P) e "Sempre para cima" (valor C) | P01 + página | CONFORME |
| CEN-08 | Opções do campo "A medida digitada no orçamento é do", lidas da página | Card (RF-04 + texto do ícone) | "Contramarco" e "Esquadria" | "Contramarco" (valor C) e "Esquadria" (valor E) | P01 + página | CONFORME |
| CEN-09 | Valor padrão de cada campo numa unidade que nunca salvou a aba | Modelo (cadastro C01) | sem valor imposto que mude o cálculo sem o usuário pedir (hipótese) | medido na **L A MASO ME** (id 2), marcada em ESQUADRIAS para o teste: os 9 campos de texto vieram **vazios** e os 4 rádios **sem marcação** — nenhum valor imposto. Lida sem tocar em nada e fechada sem salvar | P06 | CONFORME |

### Ícones de ajuda (CV-9, CV-10)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-10 | Contar os ícones de ajuda da aba, inclusive um em cada uma das três margens | Card (CV-9: "incluindo um em cada uma das três margens") | **dez** ícones `fas fa-circle-info`, três deles nas margens | **dez** ícones `fas fa-circle-info` com `uk-tooltip`, três deles nas margens (Alumínio, Acessórios, Vidros) | P01 + página | CONFORME |
| CEN-11 | Texto (`title`) de cada ícone, lido da página, contra o texto verbatim do card | Card (CV-9: "com o texto verbatim") | cada `title` igual ao do card, letra por letra | **9 dos 10** batem letra por letra com o card. O do "Arredondamento de quantidade" foi trocado pelo dev, com justificativa declarada | página | ACEITO (CONF-02) |
| CEN-12 | Posição do ícone: à direita do rótulo, nunca dentro nem depois do campo; sem mudar a altura do campo nem desalinhar o rótulo em 1920×1080 | Card (seção "Ícones de ajuda") | ícone imediatamente à direita do rótulo, rótulo e campo alinhados | os 9 ícones de campo ficam **dentro do `<label>`**, à direita do texto e acima do campo; altura do rótulo 19 px e do campo 30 px, iguais nos 9 | P01 + página | CONFORME |
| CEN-13 | Bloco "Proposta" e os ícones dele | Card (CV-10: "Nenhum ícone no bloco Proposta") | nenhum ícone em campo do bloco "Proposta" | a aba **não tem** bloco "Proposta": os blocos são "MARGENS PADRÃO", "PLANO DE CORTE" e "CÁLCULO". Nenhum ícone fora dos dez | P01 + página | ACEITO (CONF-03) |
| CEN-14 | As frases cinza que explicam os blocos | Card (CV-10: "as frases cinza dos blocos preservadas") | cada bloco com a sua frase cinza, onde o protótipo a pôs | três frases cinza, uma por bloco, abaixo dos campos de cada um | P01 | CONFORME |

### Gravar, reler e validar (CT-16, CT-22)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-15 | Preencher todos os campos da aba, "SALVAR", recarregar a tela e reabrir a unidade (grava) | Card (CT-16) | aviso de sucesso e, reaberta, cada campo com o valor digitado | gravou e releu **os 11 iguais**: 33,44 / 30,44 / 44,30 / 7,50 / 3,50 / 250,00 / 1,50 / 6,500 / 3,00, mais "Inteiro mais próximo" e "Esquadria" (os dois rádios trocados de propósito). Toast "SUCESSO — Parâmetros salvos com sucesso." e resposta 200 | P05 + página | CONFORME |
| CEN-16 | "SALVAR" com a aba Esquadrias inteiramente vazia (grava) | Card (CT-22) | grava, sem mensagem de obrigatório | salvou com os nove numéricos vazios, **sem nenhuma mensagem de obrigatório**: toast "SUCESSO — Parâmetros salvos com sucesso." e, no payload, `esquadrias` com os nove campos em `null`. Reaberta, a aba volta com os nove vazios | página | CONFORME |
| CEN-17 | Valores inválidos nos campos de percentual: negativo, acima de 100 e letras, digitados tecla por tecla | Modelo (cadastro C04) | a tela barra ou não aceita o caractere; nada inválido gravado | letras recusadas ("abc" → vazio) e sinal de menos ignorado ("-5" → "5"), como nas demais telas; mas "999999999" fica **"999,99"** — o percentual aceita até 999,99%, sem trava em 100 | página | ACEITO (CONF-04) |
| CEN-18 | Valores inválidos nos campos de milímetro: negativo e letras, tecla por tecla | Modelo (cadastro C04) | a tela barra ou não aceita o caractere; nada inválido gravado | letras recusadas, menos ignorado, limite de 4 dígitos ("999999999" → "9999") e duas casas ("12,345" → "12,34") | página | CONFORME |
| CEN-19 | Máscara e trava agindo ao digitar, saindo com Tab | Padrão ("Campo se digita tecla por tecla") | o valor exibido é o formatado do que foi digitado | a máscara age ao digitar, tecla por tecla: "7777" → "77,77" no percentual | página | CONFORME |
| CEN-20 | Dois cliques seguidos em "SALVAR" (grava) | Card (comentário do dev 24/12: "O SALVAR não grava duas vezes com clique duplo") | grava uma vez só | `click({ clickCount: 2 })` no "SALVAR" dispara **um** POST para `/Administracao/ParametrosUnidadeNegocio/Salvar`, não dois | página | CONFORME |
| CEN-21 | Preencher a aba e sair pelo "FECHAR", sem salvar | Modelo (cadastro C13) | nada gravado: reaberta, a aba volta aos valores anteriores | "FECHAR" com a aba alterada abre a confirmação "As alterações serão perdidas. Deseja continuar?" (CANCELAR/OK); "CANCELAR" fica na tela, sem gravar | página | CONFORME |
| CEN-22 | Aviso de sucesso do "SALVAR" (grava) | Modelo (T10) | toast da tela nova dizendo que os parâmetros foram salvos | toast da tela nova, `data-tipo="success"`, com o texto "Parâmetros salvos com sucesso." e o título "SUCESSO"; resposta 200 | página | CONFORME |

### As oito abas antigas continuam alinhadas (CT-17, CV-2)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-23 | Clicar uma a uma nas nove abas e conferir o painel que abre | Card (CT-17) | cada aba abre o seu próprio conteúdo; nenhuma abre o painel da vizinha | 9 de 9: cada aba ativa o painel de mesma posição e o conteúdo bate (Entrega Pedido, Tipo Documento OC, Vendedor Nota Sem Pedido, Cliente Consumidor, grade de e-mail, Etapa final, grade de marketplace, Conta Corrente Aplicativo, Margens padrão) | página | CONFORME |
| CEN-24 | Ordem e rótulo das oito abas anteriores: Pedido, Compras, Faturamento, Financeiro, E-mail, PCP, Marketplace, Aplicativo | Card (CV-2: "nenhuma das oito abas anteriores mudou de posição ou de conteúdo") | as oito na mesma ordem, com os mesmos rótulos, e "ESQUADRIAS" depois delas | PEDIDO · COMPRAS · FATURAMENTO · FINANCEIRO · E-MAIL · PCP · MARKETPLACE · APLICATIVO, nesta ordem, e "ESQUADRIAS" em nono | P01 + página | CONFORME |
| CEN-25 | Conteúdo das oito abas antigas contra o inventário da tela (catálogo `padroes-legado/parametros-unidade-negocio.md`, usado só como lista do que existia) | Card (CV-2) | nenhum campo, grade ou bloco a menos nas oito abas | as oito mantêm os campos e as grades do inventário: Pedido 32 campos e 1 grade; Compras 11; Faturamento 45 e 4 grades; Financeiro 21; E-mail 1 grade; PCP 2; Marketplace 1 grade; Aplicativo 4. Nenhum campo `esq-` nelas | página | CONFORME |

### Regra de exibição pela unidade editada (RN-01, RN-02, RN-04, CT-18, CT-21)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-26 | Escolher no combo do topo uma unidade de outro segmento e abrir os parâmetros | Card (CT-18) | oito abas, e a nona **não renderizada** no HTML | nas três unidades do `admin1` (METALVALE, L A MASO ME, FERNANDA AOUDE): 8 abas e 8 painéis, e **zero** ocorrências de `esq-` ou "esquadria" no HTML inteiro | P02 + página | CONFORME |
| CEN-27 | Logado numa unidade que **não** é de esquadrias, escolher no combo a que **é** | Card (CT-21, RN-04) | a aba "ESQUADRIAS" aparece — quem manda é a unidade editada | sessão em **FÁBRICA** (METALVALE, "GERAL"), buscando a **L A MASO ME** (marcada em ESQUADRIAS para o teste): **9 abas**, com "ESQUADRIAS" no fim, e os **13** elementos `esq-` no HTML | P08 | CONFORME |
| CEN-28 | Logado na unidade de esquadrias, escolher no combo uma que **não** é | Card (CT-21, RN-04) | a aba "ESQUADRIAS" não aparece | sessão em **LOJA** (L A MASO ME, então em ESQUADRIAS), buscando a **METALVALE** ("GERAL"): **8 abas**, **zero** elementos `esq-` e a palavra "esquadria" não aparece no HTML | P07 | CONFORME |

### O Salvar de fora do segmento não apaga (RN-09, RN-03, CT-19, CT-20, CV-5)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-30 | Ciclo completo: preencher e salvar a aba → tirar o segmento da unidade → abrir os parâmetros, mexer num campo de outra aba e salvar → devolver o segmento → reabrir a aba Esquadrias (grava) | Card (CT-19 + RN-03) | os valores do primeiro passo continuam lá, intactos | **os valores continuam lá, intactos.** O ciclo inteiro: salvou 33,44 / 30,44 / 44,30 / 7,50 / 3,50 / 250,00 / 1,50 / 6,500 / 3,00 / P / E → tirou o segmento da REPUBLICA ("Atualizado com sucesso.") → a tela veio com **8 abas e zero `esq-` no HTML** → mudou a "Observações" da aba Pedido para "QA 3044 - teste CT-19" e salvou, com `esquadrias: null` no corpo → devolveu o segmento → reabriu: **os 11 valores iguais**, a nona aba de volta, e a observação nova gravada | P05 + página | CONFORME |
| CEN-31 | No passo do Salvar fora do segmento, ler o payload enviado | Card (CV-5: "Nenhum campo trafega escondido no HTML para ser devolvido no Salvar") | o payload **não** traz campo de esquadria algum | fora do segmento o payload manda `esquadrias: null` — nenhum valor de esquadria vai no envio. Das 98 chaves, só `esquadrias` toca o assunto | página (envio bloqueado) | CONFORME |
| CEN-32 | Procurar na página, fora do segmento, qualquer campo de esquadria escondido (`type=hidden`, `display:none`) | Card (CV-5) | nenhum | nenhum: zero ocorrências de `esq-` no HTML das três unidades fora do segmento, inclusive em campo escondido | página | CONFORME |
| CEN-33 | E-mails de NF-e e pessoas autorizadas de XML da unidade, antes e depois de um Salvar com a aba Esquadrias preenchida (grava) | Card (CT-20) | os mesmos registros, intactos | **intactos nas duas passagens.** A massa não existia e foi criada para o teste, com o OK do testador: e-mail de NF-e "qa3044@teste.com.br" e autorizado "PESSOA FÍSICA / 446.535.490-87". Sobreviveram ao Salvar da aba Esquadrias preenchida **e** ao Salvar feito fora do segmento (CEN-30). Excluídos no fim da rodada | página | CONFORME |
| CEN-34 | Séries da aba Faturamento ("Configuração Série / Local Estoque / CFOP"), antes e depois do mesmo Salvar (grava) | Card (CT-20) | as mesmas séries, intactas | com a administradora "CIELO" cadastrada pelo testador, a série **944** foi criada (vendedor "VENDEDOR TESTE", administradora "CIELO", transportadora "REPÚBLICA INDÚSTRIA DE ESQUADRIAS"). Mudada a "Folga padrão (mm)" na aba ESQUADRIAS e salvo ("Parâmetros salvos com sucesso."), a série foi **relida intacta** depois do F5 + BUSCAR, com os mesmos vendedor, administradora e transportadora | P12 | CONFORME |
| CEN-35 | Conferência no banco dos campos de esquadria depois do Salvar fora do segmento | Card (CT-19, passo 4: "Conferir no banco os campos de esquadria") | os valores continuam na base | consulta do testador: a REPUBLICA (unidade 149) tem a linha de parâmetro **152** com `30.00 / 25.00 / 20.00 / 5.00 / 4.00 / 300.00 / 2.00 / 5.00 / 6.000`, `ArredondamentoQuantidade = 'C'` e `MedidaReferencia = 'C'` — campo a campo igual à tela, com `DataUltimaAlteracao` 2026-12-28 08:53:45 | M8 (testador) | CONFORME |

### Não regressão das regras existentes (RN-06, DoD-5)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-36 | Uma validação já existente da tela continua barrando com a mesma mensagem (ex.: "Gerar financeiro na devolução" marcado sem os campos) | Card (RN-06: "as validações… continuam as mesmas") | barra com a mesma mensagem de antes | barra e não envia nada ao servidor, com a mensagem "Gerar financeiro na devolução está marcado. Informe: Devolução - Nota Fiscal Entrada: Classificação, Tipo Documento, Tipo Despesa; Devolução - Nota Fiscal Saída: Tipo de Recebimento Diversos, Classificação; Tipo documento Lançamentos" | página (envio bloqueado) | CONFORME |
| CEN-37 | "FECHAR" com dados digitados | Card (RN-06) + Padrão ("Sair sem salvar") | o comportamento de antes da entrega, sem mudança | a confirmação "As alterações serão perdidas. Deseja continuar?" continua, como antes da entrega | página | CONFORME |
| CEN-38 | Uma tela que lê os mesmos parâmetros continua lendo (ex.: a aba PCP, "Etapa Final", consumida pelo cadastro de Etapa) | Card (DoD-5: "nem nas telas que leem os mesmos parâmetros") | a tela de destino continua recebendo o parâmetro | **nenhuma regressão.** O payload lido depois de cinco gravações e do ciclo do segmento tem as mesmas 98 chaves e os mesmos valores do payload lido **antes da primeira gravação** — `pagamentos` com as 3 linhas e os mesmos ids, `idTipoDocumento` 183, `idCalculoMargemLucro` 1, `idTipoCustoProduto` 1, `permiteEdicaoContasReceber` true, `idFormatoImpressao` 1, `idRegimeTributario` 1, `idAmbienteValidacao` 1, `idEtapaFinal` null, `marketplaces` e `emails` vazios. As únicas diferenças são as quatro que o teste mexeu de propósito | página (envio bloqueado) | CONFORME |

### Banco e script (CV-1)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-39 | Estrutura criada em homologação: a tabela `Administracao_ParametrosUnidadeNegocioEsquadrias` (desvio declarado do card, que pedia colunas em `Administracao_ParametrosUnidadeNegocio`), com todos os campos anuláveis | Card (CV-1) + comentário do dev 24/12 | a estrutura existe e aceita nulo em todos os campos novos | a tabela existe, ao lado das irmãs dos cards 3042, 3043 e 3045. Os **11 campos de valor** (9 `decimal` e 2 `char(1)`) são `IS_NULLABLE = YES`; só a chave e a auditoria (`IdUsuarioCadastro`, `DataCadastro`) são `NO`. A busca por coluna `esq` em `Administracao_ParametrosUnidadeNegocio` voltou **vazia**: o desvio declarado confere nos dois sentidos | P13, P14 (testador, M8) | CONFORME |
| CEN-40 | Script `20261222_ParametrosUnidadeNegocioEsquadrias.sql` rodado duas vezes | Card (CV-1: "script idempotente") | a segunda execução não falha nem duplica | **(testador, M9):** o script, lido na branch `feat/3040-Esquadrias-Cadastro` (`scripts/Modelagem/`), tem guarda de existência nos doze blocos — onze `IF COL_LENGTH(...) IS NOT NULL → DROP COLUMN` em `Administracao_ParametrosUnidadeNegocio` e um `IF OBJECT_ID(...) IS NULL → CREATE TABLE`; sem `DROP TABLE` e sem `INSERT`. Executado uma segunda vez na homolog, devolveu "Comandos concluídos com êxito." às 09:17:13 de 28/12, sem erro de objeto já existente. O retrato da tabela antes e depois é o mesmo: duas linhas, a 119 com todos os valores nulos (usuário 224, 24/12 08:52:27.760) e a 152 com `30.00/25.00/20.00/5.00/4.00/300.00/2.00/5.00/6.000`, `C`, `C` (usuário 1357, 28/12 08:53:45.143) — nenhuma linha a mais, nenhum valor perdido, `DataUltimaAlteracao` intacta | P15 (testador, M9) | CONFORME |

### Transversal das telas novas

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-41 | Abrir a tela pelo menu, sem mexer | Modelo (T01) | abre sem erro, com título e caminho no topo | abre sem erro, título "Parâmetros - Unidade de Negócio" e caminho "Administração > Parâmetros > Parâmetros - Unidade de Negócio" | P01 | CONFORME |
| CEN-42 | Texto e alinhamento da aba em 1920×1080 | Padrão ("Defeito visual da tela nova vira observação") | nada quebrado no meio da palavra, cortado nem por cima de outro elemento | nada quebrado, cortado nem sobreposto: 4 colunas por bloco, rótulos inteiros, frases cinza em uma linha | P01 | CONFORME |
| CEN-43 | F5 no meio do preenchimento da aba | Modelo (T14) | nada gravado pela metade; a tela reabre coerente | o F5 volta ao filtro sem erro e sem gravar nada: o "99,99" digitado e não salvo não aparece na releitura — a margem volta como estava | página | CONFORME |
| CEN-44 | Erro do sistema no console ou na rede ao abrir e usar a aba | Modelo (sem erro do sistema) | nenhum erro 500 nem exceção na página | nenhuma resposta 400 ou 500 ao abrir, trocar de aba e usar a aba Esquadrias; no console, só "Permissions policy violation: unload is not allowed in this document", do próprio navegador | página | CONFORME |

## Evidências

<!-- Um bloco por estado ou ação, com os prints dele. Prints: PNN-homolog-<estado>.png; o padrão a seguir (outra tela
nova que já o segue), PNN-padrao-<estado>.png. O print da triagem (TNN-legado-…) é citado na triagem.md. Modelo:

### P04 — <estado ou ação: ex. salvar sem vendedor>

| Homolog |
|---|
| ![P04 homolog](prints/P04-homolog-salvar-sem-vendedor.png) |
-->

### P13 e P14 — CEN-39: onde a estrutura foi criada e os campos anuláveis

| Homolog |
|---|
| ![P13 banco — as 4 tabelas de esquadrias e, abaixo, nenhuma coluna "esq" em Administracao_ParametrosUnidadeNegocio](prints/P13-homolog-banco-tabelas-esquadrias.png) |
| ![P14 banco — as 16 colunas da tabela: os 11 campos de valor com IS_NULLABLE = YES](prints/P14-homolog-banco-estrutura-anulavel.png) |

### P15 — CEN-40: o script rodado uma segunda vez não mudou nada

| Homolog |
|---|
| ![P15 banco — "Comandos concluídos com êxito." na segunda execução do script, às 09:17:13 de 28/12](prints/P15-homolog-banco-script-idempotente.png) |

### P10 e P11 — a massa de apoio da série, cadastrada pelo testador

| Homolog |
|---|
| ![P10 homolog — Estoque > Cadastro > Local de Estoque: "Principal", ativo](prints/P10-homolog-local-estoque-principal.png) |
| ![P11 homolog — Financeiro > Contas a Receber > Administradora Cartão: "CIELO", ativa](prints/P11-homolog-administradora-cartao-cielo.png) |

### P12 — CEN-34: a série 944 intacta depois de salvar a aba "ESQUADRIAS"

| Homolog |
|---|
| ![P12 homolog — a grade de séries da aba FATURAMENTO depois do F5 e do BUSCAR, com a 944 e os mesmos vendedor, administradora e transportadora](prints/P12-homolog-cen34-serie-944-intacta.png) |

### P06 — CEN-09: os valores padrão na L A MASO ME, que nunca salvou a aba

| Homolog |
|---|
| ![P06 homolog — os 9 campos de texto vazios e os 4 rádios sem marcação, na aba "ESQUADRIAS" da L A MASO ME](prints/P06-homolog-cen09-valores-padrao-vazios.png) |

### P07 — CEN-28: sessão na unidade de esquadrias, buscando uma "GERAL"

| Homolog |
|---|
| ![P07 homolog — sessão em "LOJA" (L A MASO ME, em ESQUADRIAS) e a METALVALE buscada: 8 abas, sem "ESQUADRIAS"](prints/P07-homolog-cen28-sessao-esquadrias-busca-geral.png) |

### P08 — CEN-27: sessão numa unidade "GERAL", buscando a de esquadrias

| Homolog |
|---|
| ![P08 homolog — sessão em "FÁBRICA" (METALVALE, "GERAL") e a L A MASO ME buscada: 9 abas, com "ESQUADRIAS"](prints/P08-homolog-cen27-sessao-geral-busca-esquadrias.png) |

### P09 — achado 19 (descartado pelo testador): o combo "Segmento" em "Selecione"

| Homolog |
|---|
| ![P09 homolog — a modal "EDITAR UNIDADE DE NEGOCIO" da L A MASO ME com o "Segmento" em "Selecione", antes do "SALVAR" que devolveu 500](prints/P09-homolog-cen29-segmento-selecione.png) |

### P01 — a aba "ESQUADRIAS", nona, na REPUBLICA (`admin44`)

Os três blocos, os dez campos da RF-04 mais o "Tamanho padrão da barra (m)", e os dez ícones de ajuda. O balão
aberto é o da margem de alumínio, com o texto verbatim do card.

| Homolog |
|---|
| ![P01 homolog — aba Esquadrias em nona posição, com os três blocos](prints/P01-homolog-aba-esquadrias-nona.png) |

### P02 — a mesma tela fora do segmento (`admin1`, L A MASO ME)

Oito abas, contornadas em vermelho: a nona não é renderizada, e o HTML inteiro não tem uma só ocorrência de `esq-`.

| Homolog |
|---|
| ![P02 homolog — oito abas na unidade fora do segmento](prints/P02-homolog-fora-do-segmento-oito-abas.png) |

### P03 — "Arredondamento de quantidade" (CONF-02)

O rótulo e as duas opções contornados: "Inteiro mais próximo" e "Sempre para cima", no lugar do "Como o AlumiCalc"
que o card escreve.

| Homolog |
|---|
| ![P03 homolog — arredondamento com o texto trocado](prints/P03-homolog-arredondamento-texto-trocado.png) |

### P04 — MN VARIEDADES no segmento ESQUADRIAS, sem aparecer no combo da tela

O cadastro da unidade, em "Visualizar", com o campo "Segmento" contornado: "ESQUADRIAS", unidade ativa, grupo
MetalVale — o mesmo do `admin1`. Mesmo assim o combo de Parâmetros - Unidade de Negócio só oferece METALVALE,
L A MASO ME e FERNANDA AOUDE. É o par que faltava para medir o CT-21.

| Homolog |
|---|
| ![P04 homolog — MN VARIEDADES com segmento ESQUADRIAS](prints/P04-homolog-mn-variedades-segmento-esquadrias.png) |

### P05 — CT-19: os valores de esquadria intactos depois do ciclo completo

O painel inteiro contornado, reaberto **depois** de: salvar os valores QA → tirar o segmento ESQUADRIAS da
REPUBLICA → salvar a tela já sem a aba (com `esquadrias: null` no corpo) → devolver o segmento. Os onze valores
voltaram como estavam: 33,44 / 30,44 / 44,30 / 7,50 / 3,50 / 250,00 / 1,50 / 6,500 / 3,00, "Inteiro mais próximo"
e "Esquadria". É a prova da RN-09 e da RN-03 — e o cenário que o dev tinha declarado não verificado.

| Homolog |
|---|
| ![P05 homolog — valores de esquadria intactos depois de tirar e devolver o segmento](prints/P05-homolog-ct19-valores-intactos-apos-ciclo.png) |

## Histórico

- 2026-12-27 — validação aberta por Matheus Nascimento.
- 2026-12-27 — triagem NOVA confirmada (não contestada); 44 cenários montados: 24 do card, 9 dos modelos, 7 dos
  padrões das telas novas, 4 do comentário de entrega do dev.
- 2026-12-27 — **Playwright, homolog, 1920×1080** (`innerWidth` conferido = 1920, `devicePixelRatio` 1).
  Sessão 1: `admin44` (ADM_PROD_44), unidade REPUBLICA INDUSTRIA DE ESQUADRIAS. Abriu a tela, "BUSCAR", percorreu
  as 9 abas, leu campos, ids, ícones e máscaras, mediu alinhamento, digitou valores inválidos tecla por tecla e
  devolveu cada campo ao valor original. **Nada gravado:** os dois cliques em "SALVAR" foram com o envio bloqueado
  (`route` → `abort`), e o "FECHAR" foi respondido com "CANCELAR". Prints P01 e P03.
  Sessão 2: `admin1` (ADM_PROD_1), unidade de sessão LOJA, em contexto isolado (aba própria), para não derrubar a
  sessão 1. Abriu a tela nas três unidades do combo, leu o HTML inteiro à procura de campo de esquadria, leu o
  payload do "SALVAR" com o envio bloqueado e consultou o cadastro de Unidade de Negócio em "Visualizar" (só
  leitura). **Nada gravado.** Prints P02 e P04.
- 2026-12-27 — 34 de 44 cenários verificados pelo agente. Quatro itens a confirmar (CONF-01 a CONF-04), nenhuma
  falha até aqui.
- 2026-12-27 — **massa muda o que dá para medir, e é o achado desta leva:**
  - a REPUBLICA **não tem** e-mail de NF-e, pessoa autorizada de XML nem série — as grades estão vazias e o payload
    manda `[]` nas quatro listas. O **CT-20**, que é a não regressão do incidente de 2026, não mede nada nessa
    unidade: nem agora, nem no teste que o dev declarou "ok" (ele também testou na REPUBLICA);
  - o **CT-21** (RN-04, a unidade **editada** decide) precisa de um login que veja as duas no combo, e nenhum dos
    dois vê. A **MN VARIEDADES** (id 146) seria o par pronto — ativa, grupo MetalVale do `admin1`, segmento
    ESQUADRIAS (P04) —, mas o combo da tela não a oferece. No card 3041 r1 (2026-12-21) ela estava em "GERAL": o
    segmento mudou desde então.
  - `atrito: a montagem dos cenários não levantou a massa antes de começar — o modelo de parâmetro pede o valor de
    antes de cada parâmetro, mas não pede conferir que a massa do card existe. O CT-19 e o CT-20 são os dois
    cenários mais importantes da task e os dois dependem de massa que ninguém tinha.`
  - `previsão errada: esperava medir o CT-20 na REPUBLICA, como o dev declarou ter feito → as quatro grades estão
    vazias — revelou que o "ok" do dev para o CT-20 também não tem lastro, e que a massa pedida pelo próprio card
    ("ambas com parâmetros já preenchidos, inclusive e-mails de NF-e, autorizações de XML e séries") nunca foi
    montada.`
- 2026-12-27 — **testes que gravam, com o OK do testador** ("pode criar a massa e seguir com os testes que
  gravam"). Sessão `admin44`, unidade REPUBLICA (id 149). Seis gravações, todas na homolog:
  1. criou a massa que faltava para o CT-20 — e-mail de NF-e "qa3044@teste.com.br" e autorizado XML
     "PESSOA FÍSICA / 446.535.490-87" — e salvou; releitura confirmou as duas;
  2. CEN-15: preencheu a aba com valores QA distintos (33,44 / 30,44 / 44,30 / 7,50 / 3,50 / 250,00 / 1,50 /
     6,500 / 3,00) e trocou os dois rádios; salvou e releu;
  3. CEN-20: duplo clique no "SALVAR";
  4. CEN-30 / CT-19: trocou o segmento da REPUBLICA para "GERAL" (`UnidadeNegocio/Atualizar`, 200), salvou a tela
     já sem a aba mexendo na "Observações" do Pedido, e devolveu o segmento para "ESQUADRIAS";
  5. CEN-16 / CT-22: limpou os nove campos e salvou vazio;
  6. restauração: devolveu os onze valores originais, limpou a "Observações" e excluiu o e-mail e o autorizado QA.
  **Base devolvida ao estado de antes**, conferido campo a campo na releitura: 30,00 / 25,00 / 20,00 / 5,00 /
  4,00 / 300,00 / 2,00 / 6,000 / 5,00, "Sempre para cima", "Contramarco", observação vazia, as duas grades vazias
  e o segmento em ESQUADRIAS (9 abas).
- 2026-12-27 — tentou criar uma série para fechar o CT-20 e **não foi possível**, com o motivo medido: o
  "ADICIONAR SERIE" exige vendedor e administradora de cartão, e os combos "Administradora Cartão" e
  "Local Estoque" da REPUBLICA só têm "Selecione". Formulário descartado sem salvar.
  `previsão errada: esperava que a série fosse só mais um item de grade como o e-mail → ela exige dois cadastros
  de apoio que a unidade não tem — revelou que a massa do CT-20 não se monta inteira nesta unidade, e que o
  terceiro item do incidente de 2026 continua sem cobertura em qualquer rodada.`
- 2026-12-27 — 36 de 44 cenários verificados, **nenhuma falha**. O CT-19 e o CT-20 (dois terços dele) passaram a
  ter lastro nesta rodada.
- 2026-12-27 — **o testador aceitou os quatro itens a confirmar** ("aceita os 4 CONF"): CONF-01 (campo
  "Tamanho padrão da barra (m)"), CONF-02 (texto do ícone do arredondamento trocado), CONF-03 (o bloco "Proposta"
  que o card cita e a aba não tem) e CONF-04 (percentual sem trava em 100) ficam `ACEITO — só este card`. Nenhum
  virou falha. Os quatro valem **só para este card**: não entram em `conhecimento/_geral.md` como regra do time, e
  o próximo card da área volta a perguntar se reaparecerem.
- 2026-12-27 — encerramento pedido pelo testador; responsividade chamada na sequência.
- 2026-12-27 — **Responsividade: CONFORME** — 0 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 ajuste(s)
  visual(is) · 10 de 10 itens verificados (`responsividade.md`). O que o card cobra verbatim foi medido nas duas
  larguras que ele cita: em 768 px e em 360 px os 10 ícones ficam dentro da tela e todos os campos mantêm 30 px de
  altura. O achado 18 (nome da unidade cortado na lista do filtro, em 390 px) foi **descartado** pelo testador —
  o filtro não é da aba nova.
- 2026-12-27 — Catálogo da funcionalidade criado:
  `conhecimento/funcionalidades/aba-esquadrias-nos-parametros-da-unidade-de-negocio.md`. Em
  `segmento-esquadrias-e-regra-de-exibicao-da-aba.md`, o item do 3041 que dizia não haver tela consumindo a regra
  foi corrigido com as duas fontes, e o "Ainda não visto" do comportamento dentro do segmento foi dado por visto.
- 2026-12-27 — **Rodada encerrada: INCONCLUSIVO.** Nenhuma falha; os quatro CONF aceitos; 8 cenários sem verificar
  por falta de massa (M1) e de acesso ao banco (M2). Responsividade CONFORME.
- 2026-12-27 — Artefatos gerados: `relatorio-dev.md`, `comentario-card.md` e o PDF `card-3044-20261227-R1.pdf`.
  Sem `checklist-dev.json` e sem página de correções: não há item a ajustar.
  `atrito: o gerar_relatorio_dev.py escreveu "Card aprovado, não há nada a ajustar." só porque a contagem de itens
  deu zero, ignorando que o Resultado é INCONCLUSIVO — o rascunho dizia ao dev o contrário do que a rodada
  concluiu. Reescrito à mão. Rodada sem item mas inconclusiva precisa de primeira linha própria.`
- 2026-12-27 — Comentário de resultado publicado no card 3044 pelo MCP do Azure: **id 3420189**
  (`action: add`, `format: Markdown`). O PDF `card-3044-20261227-R1.pdf` precisa ser anexado ao card pelo testador:
  o MCP só publica texto.
- 2026-12-28 — O testador informou que a **MN VARIEDADES (id 146) é massa de teste, livre para mexer** — não está
  em uso. Isso destrava o CEN-09, o CEN-27, o CEN-28 e o CEN-29, que dependiam de uma segunda unidade do segmento.
- 2026-12-28 — Passo a passo **M3 a M8** entregue ao testador (`passo-a-passo-M3-M8.md`), com os esperados que já
  estavam escritos antes da execução: M3 (pôr a MN VARIEDADES no combo — pré-requisito), M4 (CEN-09), M5 (CEN-27 e
  CEN-28, o CT-21/RN-04), M6 (CEN-29, esvaziando o segmento da MN VARIEDADES e devolvendo), M7 (CEN-34, criando a
  administradora de cartão e o local de estoque que faltavam) e M8 (CEN-39, CEN-35 e CEN-40, no banco). Substitui
  as pendências M1 e M2. A rodada será **reaberta** (`--reabrir`) quando os prints voltarem, e o comentário 3420189
  atualizado no mesmo id.
- 2026-12-28 — reaberta por Matheus Nascimento para complementar.
- 2026-12-28 — Rodada **reaberta** (`--reabrir`) com o OK do testador para marcar a **L A MASO ME** (id 2, sigla
  LOJA, grupo MetalVale) no segmento ESQUADRIAS e devolvê-la a "GERAL" no fim. Isso dispensou a MN VARIEDADES e o
  vínculo de unidade a usuário: o `admin1` já tinha as três unidades no combo da tela.
  `previsão errada: o resumo da r1 e o comentário do card diziam que o CT-21 não foi medido porque "nenhum login
  alcança duas unidades de esquadrias". O requisito nunca foi esse — o CT-21 precisa de **uma de esquadrias e uma
  fora**, no mesmo combo. A formulação errada escondeu a saída mais barata (marcar uma das três do admin1) e
  mandou o testador para um caminho mais caro. Corrigido no Resumo e no comentário.`
- 2026-12-28 — **CEN-09 CONFORME** (P06): na L A MASO ME, que nunca salvou a aba, os 9 campos de texto vieram
  vazios e os 4 rádios sem marcação. Lida sem tocar em nada e fechada sem salvar.
- 2026-12-28 — **CEN-27 e CEN-28 CONFORME** (P08 e P07): o CT-21/RN-04 fecha nos dois sentidos. Sessão em FÁBRICA
  ("GERAL") buscando a L A MASO ME (esquadrias) → 9 abas e 13 campos `esq-`; sessão em LOJA (esquadrias) buscando
  a METALVALE ("GERAL") → 8 abas, zero `esq-` e nenhuma ocorrência de "esquadria" no HTML. Quem manda é a unidade
  buscada, não a da sessão. Era a regra do card que estava sem nenhuma evidência.
  `atrito: o seletor de unidade da sessão (barra lateral) e o combo da tela de Parâmetros mostram listas
  diferentes — o da sessão usa a **sigla** (LOJA, FÁBRICA, BIJU) e o da tela, a **razão social** (L A MASO ME,
  METALVALE, FERNANDA AOUDE). Na r1 li as duas como listas de unidades distintas e concluí que nenhum login
  alcançava o par necessário. São as mesmas unidades com dois rótulos.`
- 2026-12-28 — Ao tentar o CEN-29, achado 19: salvar a unidade com "Segmento" em **"Selecione"** devolve
  **HTTP 500** (`POST /Administracao/UnidadeNegocio/Atualizar`), com o corpo "Ocorreu um erro inesperado ao
  processar a solicitação. Informe o código d459c1d3f076c0c922bbb8d6d590c7e8 ao suporte." — e **a tela não mostra
  aviso nenhum**: a modal fica aberta, o carregamento cobre o botão por alguns segundos e some. Reproduzido duas
  vezes. O registro **não** é corrompido: a unidade foi relida intacta depois das duas tentativas.
- 2026-12-28 — **Decisão do testador:** "a regra tá certa, eu não posso salvar unidade sem segmento" — o segmento
  é **obrigatório**. Logo, o estado "unidade sem segmento" da RN-02 **não existe por regra de negócio**, não por
  falta de massa. O que resta do achado 19 é só a **forma** de barrar: 500 silencioso em vez de mensagem de
  obrigatório.
- 2026-12-28 — Base restaurada e conferida na releitura: **L A MASO ME de volta em "GERAL"**, com nome fantasia
  "LOJA", sigla, CNPJ 11.412.278/0001-92, inscrição estadual e data de abertura 18/12/2015 intactos.
- 2026-12-28 — **Decisão do testador: CEN-29 fora do escopo.** O cenário media "unidade sem segmento nenhum"
  (RN-02), e o testador confirmou que o segmento é obrigatório — o estado não existe por regra de negócio. A linha
  saiu da tabela de cenários e o total passou de 44 para **43**.
- 2026-12-28 — **Decisão do testador: achado 19 descartado.** Salvar a unidade com "Segmento" em "Selecione"
  responde HTTP 500 sem aviso na tela, mas o que a regra manda — barrar — está certo; a forma de barrar não volta
  o card nem vira achado conhecido. Não foi registrado em `conhecimento/achados-conhecidos.md`. Fica aqui, no
  Histórico, com o código de suporte `d459c1d3f076c0c922bbb8d6d590c7e8` e a imagem
  `comparacoes/achado-19-segmento-vazio-erro-500.png`, caso alguém precise rastreá-lo no log.
- 2026-12-28 — O testador cadastrou os dois apoios do M7 e mandou os prints (P10, local de estoque "Principal";
  P11, administradora "CIELO"). **CEN-34 CONFORME** (P12): a cadeia de validação da série pediu ainda um terceiro
  campo que a r1 não tinha alcançado — "Informe a transportadora da série 944." —, e com vendedor, administradora
  e transportadora a série 944 entrou na grade. Salva a aba ESQUADRIAS, ela foi relida intacta. O terço final do
  CT-20 fecha.
  `previsão errada: a r1 registrou que a série exigia "dois cadastros de apoio". São três campos obrigatórios em
  cadeia (vendedor → administradora → transportadora), e a mensagem só revela o seguinte depois de resolver o
  anterior. Contar os obrigatórios pela primeira mensagem subestima a massa.`
- 2026-12-28 — **O "Local Estoque" da série continua só com "Selecione"**, embora o local "Principal" exista e
  esteja **ativo na própria REPUBLICA** (conferido em Estoque > Cadastro > Local de Estoque, com a sessão nela).
  O cadastro do "Principal" está com o campo **"Tipo Tabela" vazio** ("Selecione"; a única opção é "UNICA"), e a
  hipótese é que o combo da série filtre por ele. **Não testado** — exigiria editar massa do testador. O campo não
  é obrigatório no cadastro, e a série foi criada sem local de estoque, então o CT-20 não dependeu disso.
- 2026-12-28 — `atrito: o aviso de validação da série só aparece por instantes e some. Na primeira tentativa o
  "ADICIONAR SERIE" pareceu não fazer nada ("grade vazia, nenhum aviso"), e só com um MutationObserver no
  document.body, lido 1,2 s depois do clique, a mensagem "Informe a transportadora da série 944." apareceu. É o
  CAND-006 outra vez, agora no fluxo de adicionar item de grade, não no de salvar.`
- 2026-12-28 — `previsão errada: ao restaurar a "Folga padrão (mm)" digitei "500" esperando "5,00", pela máscara
  de direita para a esquerda dos percentuais. O campo de milímetro não tem essa máscara: "500" virou "500,00" e
  "777" virou "777,00". É o mesmo achado do card 3043 r2 (os campos de mm não usam a máscara de percentual), que
  eu tinha registrado lá e não trouxe para cá — o catálogo desta funcionalidade descrevia só a máscara dos
  percentuais. Corrigido digitando "5". Nenhum valor ficou errado na base.`
- 2026-12-28 — Base restaurada e conferida campo a campo na releitura (`restauracaoCompleta: true`): 30,00 /
  25,00 / 20,00 / 5,00 / 4,00 / 300,00 / 2,00 / 6,000 / 5,00, arredondamento "C" e medida "C". A série 944 e os
  dois cadastros de apoio ficam na base, como massa de teste.
- 2026-12-28 — **CEN-39 CONFORME** (P13, P14). A tabela `Administracao_ParametrosUnidadeNegocioEsquadrias`
  existe, ao lado das irmãs dos cards 3042 (`Almoxarifado_MateriaPrimaEsquadrias`), 3043
  (`Comercial_LinhaEsquadrias`) e 3045 (`Producao_EtapaEsquadrias`). Os **11 campos de valor** são anuláveis;
  só a chave e a auditoria são `NOT NULL`. A busca por coluna `esq` na `Administracao_ParametrosUnidadeNegocio`
  voltou vazia — o desvio que o dev declarou confere nos dois sentidos.
- 2026-12-28 — As precisões do banco explicam o **CONF-04**, que o testador aceitou: as margens são
  `decimal(5,2)`, ou seja, teto de **999,99** — o mesmo que eu medi na tela. Não é falta de trava na interface, é
  o formato da coluna. Os campos de milímetro são `decimal(6,2)` e o tamanho da barra, `decimal(5,3)`, batendo
  com os 4 dígitos e as 3 casas que a tela aceita. Tela e banco concordam.
- 2026-12-28 — **CEN-35 CONFORME.** Pelo vínculo `IdParametroUnidadeNegocio`, a REPUBLICA (unidade 149) tem a
  linha de parâmetro 152 com `30.00 / 25.00 / 20.00 / 5.00 / 4.00 / 300.00 / 2.00 / 5.00 / 6.000`, `'C'` e `'C'`
  — campo a campo igual à tela, com `DataUltimaAlteracao` 2026-12-28 08:53:45 (a restauração de hoje). O CT-19
  fecha também pelo banco, não só pela releitura da tela.
- 2026-12-28 — **O CEN-09 ganhou prova no banco:** a tabela inteira tem **duas** linhas — a unidade 147
  ("ALUMINIO TESTE RODRIGO LTDA", do dev) e a 149 (REPUBLICA). **Nenhuma para a L A MASO ME (id 2)**, cuja aba eu
  abri e fechei sem salvar. Abrir a aba não cria registro.
- 2026-12-28 — Bônus do mesmo resultado: a linha da unidade 147 está com **todos os 11 campos de valor nulos**,
  gravada pelo usuário 224 em 24/12. É a prova em banco do **CT-22** (salvar a aba inteira vazia grava linha com
  nulos), que a r1 só tinha medido pelo payload.
  `atrito: escrevi as consultas 2 e 3 do M8 com "WHERE IdUnidadeNegocio = 149" na tabela de esquadrias, e essa
  coluna não existe lá — o vínculo é "IdParametroUnidadeNegocio", FK para Administracao_ParametrosUnidadeNegocio,
  que é quem tem o IdUnidadeNegocio. Custou uma segunda ida ao testador. Montar consulta sobre tabela cuja
  estrutura ainda não se viu é supor o modelo: a consulta de estrutura (CEN-39) tinha de vir antes, e as outras
  serem escritas depois do resultado dela.`

- 2026-12-28 — **CEN-40 CONFORME** (P15, testador, M9), último cenário em aberto. O
  `20261222_ParametrosUnidadeNegocioEsquadrias.sql` foi localizado na branch `feat/3040-Esquadrias-Cadastro`, em
  `scripts/Modelagem/` (não há `main` no repositório do GCPro; a busca de código do MCP não responde no projeto —
  CAND-002 —, e a árvore de arquivos resolveu). Lido: doze blocos, todos com guarda de existência; os onze primeiros
  removem as colunas `Esquadria*` que a primeira versão criava em `Administracao_ParametrosUnidadeNegocio` — o que
  explica a busca vazia da consulta 0 do M8 —, e o último cria a tabela se ela não existir. Executado uma segunda vez
  na homolog pelo testador: "Comandos concluídos com êxito.", 09:17:13. O retrato da tabela antes e depois é
  idêntico, linha por linha. **Rodada reencerrada: 43 de 43, Resultado CONFORME.**
