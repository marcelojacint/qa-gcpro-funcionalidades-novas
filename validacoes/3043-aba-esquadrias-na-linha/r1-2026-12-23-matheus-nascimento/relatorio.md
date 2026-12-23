# Funcionalidade nova — card 3043 · aba Esquadrias na Linha

| Campo | Valor |
|---|---|
| Card | 3043 |
| Funcionalidade | aba Esquadrias na Linha |
| Tela | Comercial > Desenvolvimento de Produtos > Linha |
| Correlação com a legado | NOVA |
| Testador | Matheus Nascimento |
| Data | 2026-12-23 |
| Rodada | r1 |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | NÃO CONFORME |

## Resumo

**Resultado:** NÃO CONFORME — a aba "ESQUADRIAS" faz o que o card pediu (os cinco campos gravam, releem e
sobrevivem à saída do segmento; a aba só aparece no segmento Esquadrias; as travas de exclusão do CV-7 continuam
valendo e as três novas funcionam), mas o cadastro de Linha deixa dois cliques seguidos em "SALVAR" criarem duas
linhas com o mesmo nome, contornando a validação de nome único da própria tela.

**Contagem:** 1 falha (ALTA: 0 · MÉDIA: 1 · BAIXA: 0) · 1 item a confirmar pendente · 35 de 36 cenários verificados

- FAL-01 (MÉDIA) — dois cliques seguidos em "SALVAR" cadastram duas linhas iguais
- Pendente de decisão: CONF-01 — "Margem própria (%)" aceita 999,99%: há um teto?
- Observação para o dev: OBS-01 — crase indevida em "vinculado à esta linha", nas três mensagens de trava antigas
- Não verificados: CEN-34 (limpeza do DTO num POST forjado — fora do olhar do usuário, por decisão do time; o
  efeito pelo usuário está medido em CEN-11 e CEN-12)
- Medido só em parte: CEN-35 — a tabela `Comercial_LinhaEsquadrias` e as duas FKs foram confirmadas pelo testador
  no banco; a idempotência do script `20261221_LinhaEsquadrias.sql` e a conferência das colunas de
  `Comercial_Linha` (CV-2) não foram medidas
- Responsividade: CONFORME — 0 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 ajuste(s) visual(is) · 15 de 15 itens verificados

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

### FAL-01 — dois cliques seguidos em "SALVAR" cadastram duas linhas iguais

- **Severidade:** MÉDIA
- **Cenário:** CEN-27
- **Fonte do esperado:** Modelo (`transversal-telas-novas.md`, T13 — duplo clique em gravar não pode gerar dois
  registros) · Modelo (regra universal: não gravar dado inválido — a própria tela proíbe nome de linha repetido)
- **Onde:** Comercial > Desenv. de Produtos > Linha → "+ NOVO" → janela "ADICIONAR LINHA" → botão "SALVAR"
  (evidência P14, P15)
- **Como reproduzir:** Comercial > Desenv. de Produtos > Linha → "+ NOVO" → "Linha" = "QA LINHA 3043 B" →
  clicar duas vezes seguidas em "SALVAR" (dois cliques rápidos, sem esperar o aviso) → "BUSCAR"
- **Esperado:** uma linha só é cadastrada, como quando se clica uma vez; a segunda submissão é ignorada ou barrada
  pela mesma validação de nome único que a tela já aplica ("Já existe uma Linha cadastrada com o nome informado,
  verifique.")
- **Homolog (observado):** os dois cliques cadastram **duas** linhas com o mesmo nome, "QA LINHA 3043 B" — a grid
  passa de "Total: 2 registro(s)" para "Total: 3 registro(s)" —, com **uma só** mensagem "Linha salva com sucesso.".
  O duplicado contorna a validação de nome único da própria tela: pela tela, a segunda linha não poderia existir.
- **Outras ocorrências:** nenhuma — o mesmo duplo clique em "SALVAR" na **edição** de uma linha existente não
  duplicou nada (o registro é um só, atualizado uma vez). Varredura em P14 e P15.
- **Para considerar corrigido:** dois cliques seguidos em "SALVAR" no "+ NOVO" da tela de Linha deixam **uma**
  linha na grid, com o mesmo nome digitado — ou barram a segunda com "Já existe uma Linha cadastrada com o nome
  informado, verifique.".
- **Sugestão ao dev:** desabilitar "SALVAR" no primeiro clique até a resposta voltar; a validação de nome único
  também corre só no cliente, e as duas submissões partem antes de a primeira gravar.

| Esperado | Homolog |
|---|---|
| Modelo transversal T13: o duplo clique em "SALVAR" não gera dois registros; e a própria tela já barra nome de linha repetido com "Já existe uma Linha cadastrada com o nome informado, verifique." | ![P15 homolog — as duas linhas "QA LINHA 3043 B" na grid, contornadas](comparacoes/achado1-duplo-clique.png) |

<!-- Apague a frase abaixo ao registrar a primeira falha. -->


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

### CONF-01 — "Margem própria (%)" aceita 999,99%: há um teto?

- **Cenário:** CEN-17
- **Onde:** Comercial > Desenv. de Produtos > Linha → "+ NOVO" / "Editar" → aba "ESQUADRIAS" → "Margem de lucro" →
  "Margem própria (%)" → campo `esq-margem-lucro` (evidência P16)
- **Esperado:** o card não diz. CV-5 e o comentário do dev de 22/12 descrevem a escolha entre "Usa a margem geral"
  e "Margem própria (%)", mas nenhum dos dois fixa mínimo ou máximo para o percentual.
- **Homolog:** o campo aceita "999,99", grava e relê "999,99". A máscara é a mesma das outras telas novas (digitar
  "2250" resulta em "22,50"), e o limite da máscara é de cinco dígitos — ou seja, 999,99% é o maior valor possível.
  Nenhum aviso aparece.
- **Por que pode ser intencional:** margem acima de 100% é legítima em formação de preço (markup), e a tela de
  "Parâmetros de Comissão Vendedor" aceita percentuais do mesmo jeito; pode ser o padrão da casa, não descuido.
- **Pergunta:** a margem própria da linha deve ter teto (por exemplo 100%), ou qualquer percentual até 999,99% é
  válido para o negócio?
- **Aguardando:** dev (Rodrigo Diniz) ou o gestor do produto
- **Decisão:** PENDENTE

| Homolog |
|---|
| ![P16 homolog — "Margem própria (%)" com 999,99 gravado e relido, contornado](comparacoes/achado2-margem-teto.png) |

<!-- Apague a frase abaixo ao registrar o primeiro item a confirmar. -->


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

### OBS-01 — crase indevida em "vinculado à esta linha", nas três mensagens de trava de exclusão

- **Onde:** Comercial > Desenv. de Produtos > Linha → "Excluir" de uma linha que tem grupo, catálogo ou cliente
  vinculado → aviso da trava (evidência P24, P25, P26)
- **Como reproduzir:** Comercial > Desenv. de Produtos > Linha → "Excluir" em "QA LINHA 3043" com um grupo
  vinculado a ela → "EXCLUIR" na confirmação → ler o aviso. Repetir com catálogo vinculado e com cliente
  (Cliente → "Dados Adicionais" → "Linhas Liberadas").
- **Observado:** as três mensagens trazem "à" com crase antes de "esta":
  - "Existe um Grupo vinculado **à** esta linha, verifique."
  - "Existe um Catálogo vinculado **à** esta linha, verifique."
  - "Existe um Cliente vinculado **à** esta linha, verifique."

  Não há crase antes de pronome demonstrativo "esta": o certo é "vinculado a esta linha". As mensagens **não
  vieram neste card** — são as travas antigas, que o CV-7 só manda continuar valendo —, e as mensagens novas da
  entrega ("Existe uma matéria-prima vinculada a esta linha, verifique.", "…a este banho…", "Existe uma linha
  vinculada a esta matéria-prima, verifique.") já estão escritas certas, sem crase. É a mesma observação do 3042
  r1 (OBS-01 de lá), vista agora do lado da Linha.
- **Sugestão ao dev:** tirar a crase das três mensagens antigas, para ficarem iguais às novas.

| Homolog |
|---|
| ![P24 homolog — "Existe um Grupo vinculado à esta linha, verifique.", com a crase, ao lado da mensagem nova da entrega, já sem crase](comparacoes/achado3-crase-mensagens.png) |

<!-- Apague a frase abaixo ao registrar a primeira observação. -->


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
| CEN-01 | Em unidade do segmento ESQUADRIAS, abrir Comercial > Desenv. de Produtos > Linha e "Editar" uma linha | Card (CV-3) | a janela tem barra de abas, com "ESQUADRIAS" em **último** lugar; hoje, sem a entrega, ela "não tem abas" | a janela "ADICIONAR LINHA" abre com barra de abas `uk-tab` — "DADOS" (ativa) e "ESQUADRIAS" —, com "ESQUADRIAS" em **último** lugar | P02 + página | CONFORME |

### Aba Esquadrias: campos e gravação (RF-03, CT-11)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-02 | Abrir a aba "ESQUADRIAS" no "+ NOVO" e olhar os campos, rótulos e valores padrão | Card (RF-03) | cinco campos: perfil de contramarco padrão, desconto do contramarco em largura e em altura, acréscimo do arremate e margem de lucro | os cinco campos estão lá: "Perfil de contramarco padrão" (`esq-perfil-contramarco`), "Desconto do contramarco" com "Largura (mm)" (`esq-desconto-largura`) e "Altura (mm)" (`esq-desconto-altura`), "Acréscimo do arremate (mm)" (`esq-acrescimo-arremate`) e "Margem de lucro" (rádios `esq-margem` G/P e `esq-margem-lucro`) | P03 | CONFORME |
| CEN-03 | Abrir a lista "Perfil de contramarco padrão" | Card (item 4: "o campo é uma referência a matéria-prima") | lista as matérias-primas ativas da unidade | criada a matéria-prima ativa "QA PERFIL CONTRAMARCO 3043", a lista passou a trazê-la (2 opções: a vazia e ela). A inativa "QA MP DUPLO MINÚSCULO" **não** entra na lista | P03 + página | CONFORME |
| CEN-04 | Preencher os cinco campos na edição de uma linha e "SALVAR" (grava) | Card (CT-11) | aviso de sucesso da tela nova; o modal fecha | com perfil "QA PERFIL CONTRAMARCO 3043", largura 15, altura 8, arremate 25 e margem própria: "Linha salva com sucesso." e o modal fecha | P08 | CONFORME |
| CEN-05 | Reabrir a mesma linha pelo "Editar" e conferir campo a campo | Card (CT-11) · Modelo (cadastro C10) | os cinco valores relidos iguais aos digitados | reaberta pelo "Editar", os cinco voltam iguais ao gravado: "QA PERFIL CONTRAMARCO 3043", "15,00", "8,00", "25,00", "Margem própria (%)". Os de mm voltam normalizados com duas casas ("15" → "15,00") | P09 | CONFORME |
| CEN-06 | Digitar cada numérico tecla por tecla e sair com Tab (desconto largura, desconto altura, acréscimo do arremate, margem) | Padrão ("Campo se digita tecla por tecla", T02) | máscara e trava agem ao digitar; o valor fica como a tela formata | "12,5" digitado em "Largura (mm)" fica "12,5" — o campo não reformata nem exige casas decimais, e nenhum numérico tem `maxlength` | P04 | CONFORME |
| CEN-07 | Valores inválidos nos numéricos: letras, "-1" e acima do máximo | Modelo (cadastro C04) | letras não entram e nada inválido é gravado | letras não entram ("abc" em "Altura (mm)" deixa o campo vazio) e o sinal "-" é ignorado ("-30" em "Acréscimo do arremate" fica "30") | P04 | CONFORME |

### Regra de exibição pelo segmento (RN-01, RN-02, CT-12)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-08 | Com a unidade **fora** do segmento, abrir o "+ NOVO" e o "Editar" de uma linha | Card (RN-01, RN-02, CT-12) | nenhuma barra de abas e nenhum campo novo: a janela igual à de antes da entrega | com a REPUBLICA em GERAL, o "+ NOVO" e o "Editar" abrem **sem nenhuma barra de abas** e sem nenhum campo novo: só "Linha *", "Ativo", "Unidade de Negócio", "Forma Pagamento", "Classificação" e "Prazo" | P17, P18 | CONFORME |
| CEN-09 | Ler a página fora do segmento: `.uk-tab`, os campos `esq-*` e as chamadas dos combos | Card (CT-12: "a aba não é renderizada"; CV-4) | nenhum vestígio no HTML e nenhuma carga do combo de perfil | o HTML da modal não tem `.uk-tab` nenhuma (0), nenhum `esq-` (0 ocorrências) e nenhuma palavra "contramarco", "arremate" ou "margem" — a aba **não é renderizada**, não está escondida, e o combo de perfil nem é montado. A única ocorrência de "esquadria" é a razão social da unidade | P17 + página | CONFORME |
| CEN-10 | Tirar o segmento da unidade e reabrir a linha, sem relogar (grava — parâmetro) | Card (RN-01) · catálogo 3042 r1 | a aba some na hora, sem relogar | tirado o segmento (ESQUADRIAS → GERAL, "Atualizado com sucesso."), a aba sumiu já na primeira abertura da tela, **sem relogar** | P17, P18 | CONFORME |

### Dado sobrevive à saída do segmento (RN-03, CT-13)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-11 | Com os cinco valores gravados e a unidade fora do segmento, abrir a linha e "SALVAR" sem mexer em nada (grava) | Card (CT-13) | grava com aviso de sucesso, sem a aba na tela | com a unidade em GERAL, "SALVAR" na linha sem mexer em nada devolveu "Linha salva com sucesso.", com a janela sem aba | P18 | CONFORME |
| CEN-12 | Devolver o segmento à unidade e reabrir a linha (grava — parâmetro) | Card (RN-03, CT-13) | os cinco valores continuam lá, iguais | devolvido ESQUADRIAS ("Atualizado com sucesso."), a aba voltou e os cinco valores estão lá, iguais: "QA PERFIL CONTRAMARCO 3043", "15,00", "8,00", "25,00" e "Margem própria (%)" com "22,50" — RN-03 cumprida | P19 | CONFORME |

### Campos opcionais (RN-05, CT-14, CV-6)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-13 | Cadastrar uma linha nova sem tocar na aba "ESQUADRIAS" (grava) | Card (RN-05, CT-14) | grava normalmente, sem nenhuma mensagem de obrigatório vinda da aba | "QA LINHA 3043" cadastrada sem abrir a aba: "Linha salva com sucesso.", sem nenhum obrigatório vindo da aba, e a grid passou a "Total: 1 registro(s)" | P07 | CONFORME |
| CEN-14 | Editar uma linha e salvar com **um só** campo da aba preenchido (grava) | Card (RN-05) — par espelho da inclusão | grava, sem exigir os outros quatro | só "Altura (mm)" = 7 preenchido: "Linha salva com sucesso."; reaberta, "7,00" na altura e os outros quatro vazios | P11 | CONFORME |
| CEN-15 | Apagar os campos de uma linha que já tinha valores e salvar; reabrir (grava) | Modelo (cadastro C10, C13) — par espelho | grava vazio e relê vazio, sem erro do sistema | apagados os quatro campos e o perfil: "Linha salva com sucesso."; reaberta, todos vazios, sem erro do sistema, e a margem voltou a "Usa a margem geral" | P11 | CONFORME |

### Margem de lucro

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-16 | Olhar os rádios "Usa a margem geral" / margem própria: qual vem marcado e o que acontece com o campo de margem em cada um | Card (comentário do dev 22/12) · Sem fonte (o card não diz qual é o padrão) | "Usa a margem geral" marcado ao abrir e o campo de margem indisponível nele (hipótese) | "Usa a margem geral" (`esq-margem` = "G") vem marcado ao abrir e "Margem própria (%)" ("P") desmarcado; com "G" o campo `esq-margem-lucro` está `disabled`, e marcar "P" o habilita. Voltar para "G" desabilita e **limpa** o valor digitado | P04 | CONFORME |
| CEN-17 | Gravar com margem própria, reabrir; gravar com "Usa a margem geral", reabrir (grava) | Card (comentário do dev 22/12) | cada escolha é relida como foi gravada | "Margem própria (%)" com 999,99 gravou e releu "999,99" com o rádio "P"; trocada para "Usa a margem geral", gravou e releu com o rádio "G", o campo vazio e `disabled`. Cada escolha é relida como foi gravada — o que ficou em aberto é só o teto do percentual (CONF-01) | P09, P11, P16 | A CONFIRMAR (CONF-01) |

### Ícones de ajuda (CV-9, CV-10)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-18 | Os quatro ícones `fas fa-circle-info` com `uk-tooltip`, à direita do rótulo, e o `title` palavra por palavra | Card (CV-9, seção "Ícones de ajuda") | os quatro textos verbatim do card, em português e sem HTML | os quatro `<i class="fas fa-circle-info">` com `uk-tooltip`, à direita do rótulo, com os quatro textos do card **palavra por palavra** no `title`, em português e sem HTML | P03 + página | CONFORME |
| CEN-19 | O par largura/altura do desconto do contramarco | Card (CV-9: "um ícone só") | **um** ícone no rótulo do par, não um por campo | **um** ícone só, no `span` do rótulo "Desconto do contramarco"; "Largura (mm)" e "Altura (mm)" não têm ícone | P03 + página | CONFORME |
| CEN-20 | Os cinco campos de cima do modal: "Linha", "Unidade de Negócio", "Forma de Pagamento", "Classificação" e "Prazo" | Card (CV-10: "Nenhum campo de cima do modal recebe ícone") | nenhum ícone de ajuda neles | nenhum ícone de ajuda na aba "DADOS": "Linha *", "Ativo", "Unidade de Negócio", "Forma Pagamento", "Classificação" e "Prazo" ficam como estão | P02 + página | CONFORME |
| CEN-21 | A frase cinza do fim do bloco | Card (CV-10, item 7: "continua onde está") | "Estes são os valores padrão da linha. Cada tipologia pode sobrescrevê-los na aba Opções." presente no fim do bloco | "Estes são os valores padrão da linha. Cada tipologia pode sobrescrevê-los na aba Opções." presente, em cinza, no fim do bloco | P03, P04 | CONFORME |
| CEN-22 | Altura do campo, alinhamento do rótulo e texto da aba em 1920×1080 | Card (seção "Ícones de ajuda") · Padrão (T16) | o ícone não muda a altura do campo nem desalinha o rótulo; nada quebrado, cortado ou por cima de outro elemento | os quatro ícones ficam na linha do rótulo, sem mudar a altura dos campos nem desalinhar nada; nenhum texto quebrado, cortado ou por cima de outro elemento | P04 | CONFORME |

### Não regressão do cadastro de Linha (RN-06, CT-15)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-23 | "SALVAR" com "Linha" vazia | Card (CT-15, RN-06) | barra com "O preenchimento do campo “Linha” é obrigatório." e não grava | "O preenchimento do campo “Linha” é obrigatório." (aviso `warning`), o campo fica com `uk-form-danger` e borda vermelha, e nada é gravado | P12 | CONFORME |
| CEN-24 | Digitar mais de 50 caracteres em "Linha" | Card (CT-15) | o excedente não entra: ficam os 50 primeiros | 55 caracteres digitados ficam nos 50 primeiros (`maxlength=50` em `form-nome`) | P04 + página | CONFORME |
| CEN-25 | Salvar uma linha com nome igual ao de outra já cadastrada (grava) | Card (CT-15: "nome duplicado") | barra com a mesma mensagem de antes da entrega | "Já existe uma Linha cadastrada com o nome informado, verifique." (aviso `error`); a janela continua aberta e a grid não ganhou registro | P13 | CONFORME |
| CEN-26 | Os campos de cima do modal continuam carregando e gravando: "Unidade de Negócio", "Forma de Pagamento", "Classificação", "Prazo" (grava) | Card (RN-06) · Modelo (cadastro C12) | carregam as listas, gravam e são relidos — como antes da entrega | "Forma Pagamento" = "BOLETO", "Classificação" = "NORMAL" e "Prazo" = "30 / 60 / 90" gravaram e voltaram iguais no "Editar"; as listas carregam como antes da entrega | P14 | CONFORME |
| CEN-27 | Clicar duas vezes seguidas em "SALVAR" (grava) | Modelo (transversal T13) | grava uma vez só | dois cliques seguidos em "SALVAR" no "+ NOVO" cadastraram **duas** linhas "QA LINHA 3043 B" (grid em "Total: 3 registro(s)"), com uma só mensagem de sucesso, contornando a validação de nome único da própria tela. Na **edição** não duplicou | P14, P15 | FALHA (FAL-01) |
| CEN-28 | "FECHAR" ou "×" com dados digitados na aba | Padrão ("Sair sem salvar não precisa de confirmação", T12) | sai sem perguntar e sem gravar — não é falha | o "×" fecha a janela com os campos preenchidos, **sem perguntar**, e nada é gravado (a grid segue em "Nenhum registro encontrado.") | P05 | CONFORME |

### Travas de exclusão (CV-7, CT-15, comentário do dev 22/12)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-29 | Excluir uma linha com matéria-prima vinculada na aba Esquadrias (grava) | Card (comentário do dev 22/12) | "Existe uma matéria-prima vinculada a esta linha, verifique." — **sem** a crase do OBS-01 do 3042 r1 | confirmação "Deseja realmente excluir esta Linha?" (CANCELAR / EXCLUIR) e, no EXCLUIR, "Existe uma matéria-prima vinculada a esta linha, verifique." — **sem a crase** do OBS-01 do 3042 r1; a linha continua na grid | P20, P21 | CONFORME |
| CEN-30 | Excluir um banho com matéria-prima vinculada (grava) | Card (comentário do dev 22/12) | "Existe uma matéria-prima vinculada a este banho, verifique." | confirmação "Deseja realmente excluir este Banho?" e, no EXCLUIR, "Existe uma matéria-prima vinculada a este banho, verifique."; o banho continua na grid | P23 | CONFORME |
| CEN-31 | Excluir uma matéria-prima usada como perfil de contramarco de uma linha (grava) | Card (comentário do dev 22/12) | "Existe uma linha vinculada a esta matéria-prima, verifique." | confirmação "Deseja realmente excluir esta matéria-prima?" e, no EXCLUIR, "Existe uma linha vinculada a esta matéria-prima, verifique."; a matéria-prima continua na grid | P22 | CONFORME |
| CEN-32 | As três travas de exclusão de Linha do card: vinculada a grupo, a catálogo e a cliente (grava) | Card (CV-7: "continuam valendo com as mesmas mensagens") | cada uma barra com a mensagem de antes da entrega | as três barram, cada uma com a sua mensagem: "Existe um Grupo vinculado à esta linha, verifique.", "Existe um Catálogo vinculado à esta linha, verifique." e "Existe um Cliente vinculado à esta linha, verifique." (o cliente pelas "Linhas Liberadas" da aba "Dados Adicionais"). Cada trava foi medida sozinha, tirando o vínculo anterior. As três mantêm a crase indevida "vinculado **à** esta linha" — OBS-01 | P24, P25, P26 | CONFORME |
| CEN-33 | Excluir uma linha de teste sem vínculo e, depois, a matéria-prima que ela usava (grava) | Card (comentário do dev 22/12) · Modelo (cadastro C15) | confirmação antes, exclusão com sucesso e a matéria-prima volta a ser excluída | tirado o vínculo do cliente, o "Excluir" da linha devolveu "A linha foi excluída com sucesso." e ela saiu da grid ("Total: 2 registro(s)") | P27 | CONFORME |

### Servidor e banco

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-34 | Limpeza dos campos de esquadria no DTO quando a unidade não é do segmento (CV-5) | Card (CV-5) | o servidor descarta os campos de esquadria do POST forjado | fora do olhar do usuário, por decisão do time (não se forja POST). O efeito pelo usuário está medido em CEN-11 e CEN-12: salvar fora do segmento não apaga nem cria dado de esquadria |  | NÃO VERIFICADO |
| CEN-35 | Tabela complementar 1:1 com FK para `Almoxarifado_MateriaPrima`, script idempotente e `Comercial_Linha` intacta (CV-1, CV-2) | Card (CV-1, CV-2) | a tabela existe com a FK, o script roda duas vezes sem erro e `Comercial_Linha` tem as colunas de antes | consulta rodada pelo testador (2026-12-23): a tabela **`Comercial_LinhaEsquadrias`** existe, com PK clustered `Comercial_LinhaEsquadrias_PK` em `IdLinha` (1:1 de verdade), FK `Comercial_Linha_Comercial_LinhaEsquadrias_FK1` para `Comercial_Linha (IdLinha)` com **delete Cascade** — é o que faz o complemento sair junto com a linha — e FK `Almoxarifado_MateriaPrima_Comercial_LinhaEsquadrias_FK1` de `IdMateriaPrimaContramarco` para `Almoxarifado_MateriaPrima (IdMateriaPrima)`, com No Action (a trava do contramarco é da aplicação). **Não medidos:** a idempotência do script `20261221_LinhaEsquadrias.sql` (segunda execução) e a conferência das colunas de `Comercial_Linha` (CV-2) | relato do testador (consulta ao banco) | CONFORME |
| CEN-36 | O item 6 do card (a tela resolve a Linha sem filtrar o grupo econômico) registrado no card, para virar item próprio (CV-8) | Card (CV-8) | registro presente no card, como declaração do dev | registrado pelo dev no comentário de entrega de 22/12: "Item 6 do card, para virar card próprio: a tela Linha carrega, atualiza e exclui a linha só pelo id, sem conferir o grupo econômico. É falha anterior a esta entrega e não foi corrigida aqui." | card 3043, comentário 3411896 | CONFORME |

## Evidências

<!-- Um bloco por estado ou ação, com os prints dele. Prints: PNN-homolog-<estado>.png; o padrão a seguir (outra tela
nova que já o segue), PNN-padrao-<estado>.png. O print da triagem (TNN-legado-…) é citado na triagem.md. Modelo:

### P04 — <estado ou ação: ex. salvar sem vendedor>

| Homolog |
|---|
| ![P04 homolog](prints/P04-homolog-salvar-sem-vendedor.png) |
-->

### P01 a P05 — a aba nova na tela de Linha

| Homolog |
|---|
| ![P01 homolog — grid de Linha, tela inicial](prints/P01-homolog-tela-inicial-grid.png) |
| ![P02 homolog — "+ NOVO", aba "DADOS"](prints/P02-homolog-novo-aba-dados.png) |
| ![P03 homolog — aba "ESQUADRIAS" vazia, com os cinco campos e os quatro ícones de ajuda](prints/P03-homolog-novo-aba-esquadrias.png) |
| ![P04 homolog — aba "ESQUADRIAS" preenchida](prints/P04-homolog-aba-esquadrias-preenchida.png) |
| ![P05 homolog — "×" fecha sem perguntar](prints/P05-homolog-fechar-sem-salvar.png) |

### P06 a P09 — massa e gravação dos cinco campos

| Homolog |
|---|
| ![P06 homolog — "QA PERFIL CONTRAMARCO 3043", a matéria-prima usada como perfil](prints/P06-homolog-massa-materia-prima.png) |
| ![P07 homolog — cadastro sem tocar na aba "ESQUADRIAS"](prints/P07-homolog-salvar-sem-tocar-na-aba.png) |
| ![P08 homolog — "Linha salva com sucesso." com os cinco campos preenchidos](prints/P08-homolog-salvar-cinco-campos.png) |
| ![P09 homolog — reabertura: 15,00 / 8,00 / 25,00 / 22,50 relidos](prints/P09-homolog-reabrir-cinco-campos.png) |

### P10 a P13 — máscara de percentual, campos opcionais e obrigatórios

| Padrão | Homolog |
|---|---|
| ![P10 padrão — "Comissão" dos Parâmetros de Comissão Vendedor, mesma máscara de percentual](prints/P10-padrao-comissao-percentual.png) | ![P11 homolog — aba apagada e relida vazia](prints/P11-homolog-aba-apagada-relida.png) |
| | ![P12 homolog — "O preenchimento do campo “Linha” é obrigatório."](prints/P12-homolog-salvar-linha-vazia.png) |
| | ![P13 homolog — "Já existe uma Linha cadastrada com o nome informado, verifique."](prints/P13-homolog-nome-duplicado.png) |

### P14 a P16 — duplo clique (FAL-01) e teto da margem (CONF-01)

| Homolog |
|---|
| ![P14 homolog — a grid logo depois do duplo clique](prints/P14-homolog-duplo-clique-grid.png) |
| ![P15 homolog — as duas linhas "QA LINHA 3043 B"](prints/P15-homolog-duplo-clique-duas-linhas.png) |
| ![P16 homolog — "Margem própria (%)" com 999,99](prints/P16-homolog-margem-999.png) |

### P17 a P19 — regra de exibição pelo segmento e RN-03

| Homolog |
|---|
| ![P17 homolog — "+ NOVO" fora do segmento Esquadrias: sem barra de abas](prints/P17-homolog-sem-segmento-novo.png) |
| ![P18 homolog — "Editar" fora do segmento: sem barra de abas](prints/P18-homolog-sem-segmento-editar.png) |
| ![P19 homolog — segmento devolvido: os cinco valores voltaram intactos](prints/P19-homolog-segmento-devolvido-valores.png) |

### P20 a P27 — travas de exclusão (CV-7) e exclusão limpa

| Homolog |
|---|
| ![P20 homolog — "Deseja realmente excluir esta Linha?"](prints/P20-homolog-confirmacao-excluir-linha.png) |
| ![P21 homolog — "Existe uma matéria-prima vinculada a esta linha, verifique."](prints/P21-homolog-excluir-linha-com-materia-prima.png) |
| ![P22 homolog — "Existe uma linha vinculada a esta matéria-prima, verifique."](prints/P22-homolog-excluir-materia-prima-contramarco.png) |
| ![P23 homolog — "Existe uma matéria-prima vinculada a este banho, verifique."](prints/P23-homolog-excluir-banho-com-materia-prima.png) |
| ![P24 homolog — "Existe um Grupo vinculado à esta linha, verifique." (OBS-01)](prints/P24-homolog-excluir-linha-com-grupo.png) |
| ![P25 homolog — "Existe um Catálogo vinculado à esta linha, verifique." (OBS-01)](prints/P25-homolog-excluir-linha-com-catalogo.png) |
| ![P26 homolog — "Existe um Cliente vinculado à esta linha, verifique." (OBS-01)](prints/P26-homolog-excluir-linha-com-cliente.png) |
| ![P27 homolog — "A linha foi excluída com sucesso." sem vínculo](prints/P27-homolog-excluir-linha-sem-vinculo.png) |

### R01 a R16 — responsividade

Os prints `R01` a `R16` são da `qa-responsividade` e estão citados em
[responsividade.md](responsividade.md), nos três tamanhos (1366×768, 768×1024 e 390×844).

## Histórico

- 2026-12-23 — validação aberta por Matheus Nascimento.
- 2026-12-23 — triagem CONFIRMADA como NOVA (14 partes, nenhuma troca de tela): a tela de Linha já é a tela nova,
  e a paridade dela foi encerrada CONFORME no card 238 r2 do qa-gcpro (2026-12-16).
- 2026-12-23 — 36 cenários montados e executados pelo agente na homolog (Playwright), unidade REPUBLICA INDUSTRIA
  DE ESQUADRIAS, segmento ESQUADRIAS. Massa criada para o teste: "QA LINHA 3043", "QA PERFIL CONTRAMARCO 3043",
  "QA BANHO 3043", "QA GRUPO 3043", "QA CATALOGO 3043" e "QA CLIENTE 3043".
- 2026-12-23 — OK do testador para os testes que gravam, para ir até o fim nas três travas do CV-7 e para o passo
  a passo do banco (M1).
- 2026-12-23 — previsão errada: eu esperava que "22,5" no campo de margem ficasse "22,5". A máscara de percentual
  move a vírgula ("22,5" vira "2,25"; "2250" vira "22,50"). Conferi o campo "Comissão" dos Parâmetros de Comissão
  Vendedor (tela nova, P10): comporta-se igual — é o padrão da casa, não defeito desta entrega.
- 2026-12-23 — cada trava do CV-7 foi medida sozinha, tirando o vínculo anterior antes de testar a seguinte
  (grupo → catálogo → cliente), para nenhuma esconder a outra.
- 2026-12-23 — M1 respondido pelo testador: consulta ao banco de homologação confirmou `Comercial_LinhaEsquadrias`
  com PK clustered em `IdLinha`, FK Cascade para `Comercial_Linha` e FK No Action de `IdMateriaPrimaContramarco`
  para `Almoxarifado_MateriaPrima`.
- 2026-12-23 — o testador trouxe também o conteúdo da tabela: a linha gravada por mim (`IdLinha` 51) tem
  15.00 / 8.00 / 25.00 / 22.50, igual ao que a tela relê; e há um registro com os cinco campos NULL
  (`IdLinha` 50) — salvar sem preencher cria o complemento vazio em vez de não criar nada. Sem fonte que diga o
  contrário e sem efeito para o usuário, não vira item; fica no catálogo da funcionalidade.
- 2026-12-23 — responsividade conferida pela skill `qa-responsividade`: CONFORME, 15 de 15 itens.
- 2026-12-23 — decisão do testador sobre os três achados: Achado 1 → FAL-01 (MÉDIA); Achado 2 → CONF-01;
  Achado 3 → OBS-01. Massa mantida na homolog para o reteste, a pedido dele.
- 2026-12-23 — rodada encerrada NÃO CONFORME: 1 falha (MÉDIA), 1 item a confirmar pendente, 1 observação,
  35 de 36 cenários verificados; responsividade CONFORME (15 de 15).
- 2026-12-23 — comentário de resultado publicado no card: id 3414260 (REPROVADO). O PDF
  `card-3043-20261223-R1.pdf` precisa ser anexado ao card pelo testador — o MCP só publica texto.
- 2026-12-23 — atrito: o relatório tem 36 cenários em 10 tabelas, e atualizar o status de um cenário sem reescrever
  o arquivo exigiu um script próprio, feito à mão nesta rodada (as linhas de exemplo dentro do comentário `<!-- -->`
  do modelo foram alteradas por engano na primeira tentativa e tiveram de ser restauradas). Categoria SCRIPT.
