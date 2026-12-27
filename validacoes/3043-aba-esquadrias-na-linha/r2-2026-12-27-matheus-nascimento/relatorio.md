# Funcionalidade nova — card 3043 · aba Esquadrias na Linha

| Campo | Valor |
|---|---|
| Card | 3043 |
| Funcionalidade | aba Esquadrias na Linha |
| Tela | Comercial > Desenvolvimento de Produtos > Linha |
| Correlação com a legado | NOVA |
| Testador | Matheus Nascimento |
| Data | 2026-12-27 |
| Rodada | r2 (anterior: `validacoes/3043-aba-esquadrias-na-linha/r1-2026-12-23-matheus-nascimento`) |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | CONFORME |

## Resumo

**Resultado:** CONFORME — a entrega faz o que o card pediu, no padrão das telas novas: a falha da r1 foi corrigida, nenhuma falha nova apareceu nos vizinhos dela e o único item que estava a confirmar foi decidido.

**Contagem:** 0 falhas (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 itens a confirmar pendentes · 38 de 38 cenários verificados

- Corrigidas da rodada anterior: r1 FAL-01 (MÉDIA) — dois cliques seguidos em "SALVAR" cadastravam duas linhas iguais. Medida de três formas nesta rodada: o duplo clique dispara um único POST no cadastro e na edição, a grid recebe uma linha só, e a validação de nome único do servidor barra a segunda gravação quando ela chega por outro caminho (CEN-39).
- Decidido nesta rodada: CONF-01 — "Margem própria (%)" aceita 999,99%: ACEITO, só este card *(Matheus Nascimento, 2026-12-27)*. Nada a corrigir.
- Observação para o dev, que não pesa no resultado: OBS-01 — crase indevida em "vinculado à esta linha", nas três mensagens de trava antigas. A correção pedida é só nesta tela.
- Fora do escopo da rodada, por decisão do testador: CEN-34 (limpeza do DTO por POST forjado) — o efeito pelo olhar do usuário está medido em CEN-11 e CEN-12.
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
### CONF-01 — "Margem própria (%)" aceita 999,99%: há um teto?

- **Cenário:** CEN-17
- **Onde:** Comercial > Desenv. de Produtos > Linha → "+ NOVO" / "Editar" → aba "ESQUADRIAS" → "Margem de lucro" →
  "Margem própria (%)" → campo `esq-margem-lucro` (evidência P44 desta rodada)
- **Esperado:** o card não diz. CV-5 e o comentário do dev de 22/12 descrevem a escolha entre "Usa a margem geral"
  e "Margem própria (%)", mas nenhum dos dois fixa mínimo ou máximo para o percentual.
- **Homolog:** continua igual na r2. O campo tem `maxlength` 6 e a máscara de percentual: digitar "2250" resulta em
  "22,50" e "99999999" é cortado em "999,99" — 999,99% segue sendo o maior valor possível, gravado e relido sem
  nenhum aviso.
- **O dev respondeu** (comentário 3415876, 24/12): "hoje o campo aceita até 999,99%, porque o card não fixa limite.
  Quer um teto, por exemplo 100%? Se quiser, me diga o valor e eu coloco a trava na tela e no servidor." A questão
  volta ao testador: o dev depende da decisão de negócio.
- **Por que pode ser intencional:** margem acima de 100% é legítima em formação de preço (markup), e a tela de
  "Parâmetros de Comissão Vendedor" aceita percentuais do mesmo jeito; pode ser o padrão da casa, não descuido.
- **Pergunta:** a margem própria da linha deve ter teto (por exemplo 100%), ou qualquer percentual até 999,99% é
  válido para o negócio?
- **Quem decidiu:** Matheus Nascimento, 2026-12-27. Qualquer percentual até 999,99% é válido para o negócio: o card não fixa teto, margem acima de 100% é legítima em formação de preço por markup, e o 999,99 não é uma regra escrita — é o que cabe na coluna `MargemLucro DECIMAL(5, 2)`. Nada a corrigir nesta entrega. A decisão vale só para este card: outro card pode fixar teto se o negócio pedir.
- **Decisão:** ACEITO — só este card

- **Reapresentada da:** r1 — ficou pendente, e o dev devolveu a pergunta no comentário de 24/12.

| Homolog |
|---|
| ![P44 homolog — "Margem própria (%)" com 999,99 depois de digitar "99999999"](prints/P44-homolog-margem-propria-999-99.png) |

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

### OBS-01 — crase indevida em "vinculado à esta linha", nas três mensagens de trava de exclusão (persiste)

- **Cenário:** CEN-32
- **Onde:** Comercial > Desenv. de Produtos > Linha → "Excluir" de uma linha que tem grupo, catálogo ou cliente
  vinculado → aviso da trava (evidências P36, P37 e P39)
- **Como reproduzir:** Estoque > Cadastros > Grupo → "Editar" em "QA GRUPO 3043" → "Linha" = a linha de teste →
  "SALVAR" → Comercial > Desenv. de Produtos > Linha → "Excluir" nessa linha → "EXCLUIR" na confirmação → ler o
  aviso. Repetir com o catálogo (Comercial > Desenv. de Produtos > Catálogo, campo "Linha") e com o cliente
  (Comercial > Cliente → "Editar" → aba "DADOS ADICIONAIS" → "Linhas Liberadas").
- **Observado:** as três mensagens antigas continuam com "à" antes de "esta": "Existe um Grupo vinculado **à** esta
  linha, verifique.", "Existe um Catálogo vinculado **à** esta linha, verifique." e "Existe um Cliente vinculado
  **à** esta linha, verifique.". Não há crase antes do pronome demonstrativo "esta": o certo é "vinculado a esta
  linha". As três mensagens novas desta entrega já estão escritas certas, sem crase (CEN-29, CEN-30 e CEN-31).
- **O dev respondeu** (comentário 3415876, 24/12): "as três mensagens antigas (Grupo, Catálogo e Cliente) vieram do
  legado, e a mesma crase se repete em outras telas, como Grupo, Unidade de Medida e Tipo Documento. Não mexi porque
  não são desta entrega. Tiro só na Linha ou deixo igual ao legado até corrigirem todas juntas?" A pergunta volta ao
  testador.
- **Sugestão ao dev:** tirar a crase das três mensagens antigas desta tela — "Existe um Grupo vinculado a esta linha, verifique.", "Existe um Catálogo vinculado a esta linha, verifique." e "Existe um Cliente vinculado a esta linha, verifique." —, para ficarem iguais às três novas da entrega.
- **Decisão do testador** *(Matheus Nascimento, 2026-12-27)*: corrigir **só na Linha**, nesta entrega. As mesmas crases em Grupo, Unidade de Medida e Tipo Documento ficam de fora: não são desta tela, e varrê-las aqui misturaria assuntos.

| Homolog |
|---|
| ![P36 homolog — a trava do grupo com a crase indevida em "vinculado à esta linha"](prints/P36-homolog-trava-linha-com-grupo.png) |

## Rodada anterior

Reteste de [`r1-2026-12-23-matheus-nascimento`](../r1-2026-12-23-matheus-nascimento/relatorio.md). Cada falha de lá é conferida nesta rodada.

<!-- Situação de FAL: CORRIGIDA · PERSISTE (FAL-NN) · PARCIAL (FAL-NN) ·
     ACEITA (CONF-NN) · PADRONIZAÇÃO (PAD-NN) · NÃO VERIFICADA. O que persiste mantém o número.
     A confirmar que ficou pendente: REAPRESENTADA (CONF-NN), com o mesmo número.
     Evidência: os prints desta rodada que provam (P01, P03). Comentário curto depois de " — ". -->

| Item anterior | Situação nesta rodada | Evidência |
|---|---|---|
| r1 FAL-01 — dois cliques seguidos em "SALVAR" cadastram duas linhas iguais (MÉDIA) | CORRIGIDA | P12, P13, P14 — o duplo clique dispara um só POST, no "+ NOVO" e na edição; o botão fica `disabled` durante a gravação e volta depois |
| r1 CONF-01 — "Margem própria (%)" aceita 999,99%: há um teto? (a confirmar, ficou pendente) | REAPRESENTADA (CONF-01) | P05, P44 — o campo continua aceitando até 999,99%; o dev devolveu a pergunta ao testador em 24/12, e o testador decidiu nesta rodada: ACEITO — só este card |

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
| CEN-01 | Em unidade do segmento ESQUADRIAS, abrir Comercial > Desenv. de Produtos > Linha e "Editar" uma linha | Card (CV-3) | a janela tem barra de abas, com "ESQUADRIAS" em **último** lugar; hoje, sem a entrega, ela "não tem abas" | a janela "EDITAR LINHA" traz a barra `.uk-tab` com "DADOS" (ativa) e "ESQUADRIAS" em último lugar | P02 + página | CONFORME | CONFORME |

### Aba Esquadrias: campos e gravação (RF-03, CT-11)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-02 | Abrir a aba "ESQUADRIAS" no "+ NOVO" e olhar os campos, rótulos e valores padrão | Card (RF-03) | cinco campos: perfil de contramarco padrão, desconto do contramarco em largura e em altura, acréscimo do arremate e margem de lucro | os cinco campos presentes: `esq-perfil-contramarco`, `esq-desconto-largura`, `esq-desconto-altura`, `esq-acrescimo-arremate` e `esq-margem-lucro` | P03 + página | CONFORME | CONFORME |
| CEN-03 | Abrir a lista "Perfil de contramarco padrão" | Card (item 4: "o campo é uma referência a matéria-prima") | lista as matérias-primas ativas da unidade | a lista traz "-- vazio --" e "QA PERFIL CONTRAMARCO 3043", a única matéria-prima ativa da unidade | P04 + página | CONFORME | CONFORME |
| CEN-04 | Preencher os cinco campos na edição de uma linha e "SALVAR" (grava) | Card (CT-11) | aviso de sucesso da tela nova; o modal fecha | em "QA LINHA 3043 F", com perfil, largura 12, altura 7, arremate 30 e margem própria 18,50: "Linha salva com sucesso." e o modal fecha | P18 | CONFORME | CONFORME |
| CEN-05 | Reabrir a mesma linha pelo "Editar" e conferir campo a campo | Card (CT-11) · Modelo (cadastro C10) | os cinco valores relidos iguais aos digitados | reaberta pelo "Editar", os cinco voltam iguais: "QA PERFIL CONTRAMARCO 3043", "12,00", "7,00", "30,00", "18,50" e "Margem própria (%)". Os de mm voltam normalizados com duas casas | P19 | CONFORME | CONFORME |
| CEN-06 | Digitar cada numérico tecla por tecla e sair com Tab (desconto largura, desconto altura, acréscimo do arremate, margem) | Padrão ("Campo se digita tecla por tecla", T02) | máscara e trava agem ao digitar; o valor fica como a tela formata | "2250" digitado fica "2250" nos três campos de mm (sem reformatar, teto de 4 dígitos) e "22,50" na margem (máscara de percentual, `maxlength` 6) — igual à r1 | P05 + página | CONFORME | CONFORME |
| CEN-07 | Valores inválidos nos numéricos: letras, "-1" e acima do máximo | Modelo (cadastro C04) | letras não entram e nada inválido é gravado | letras não entram (o campo fica vazio), o sinal "-" é ignorado ("-1" fica "1") e "99999999" é cortado em "9999" nos de mm e "999,99" na margem | P05 + página | CONFORME | CONFORME |

### Regra de exibição pelo segmento (RN-01, RN-02, CT-12)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-08 | Com a unidade **fora** do segmento, abrir o "+ NOVO" e o "Editar" de uma linha | Card (RN-01, RN-02, CT-12) | nenhuma barra de abas e nenhum campo novo: a janela igual à de antes da entrega | com a unidade 149 no segmento GERAL, o "Editar" e o "+ NOVO" abrem sem barra de abas e sem nenhum campo novo | P25, P27 | CONFORME | CONFORME |
| CEN-09 | Ler a página fora do segmento: `.uk-tab`, os campos `esq-*` e as chamadas dos combos | Card (CT-12: "a aba não é renderizada"; CV-4) | nenhum vestígio no HTML e nenhuma carga do combo de perfil | `.uk-tab` = 0 no modal e nenhum `esq-` no HTML dele; as requisições da tela são só `Pesquisar` e `FormEdicao/51` — nenhuma carga de combo de perfil | P25 + página | CONFORME | CONFORME |
| CEN-10 | Tirar o segmento da unidade e reabrir a linha, sem relogar (grava — parâmetro) | Card (RN-01) · catálogo 3042 r1 | a aba some na hora, sem relogar | trocado o segmento da unidade 149 para GERAL e reaberta a tela, a aba some sem relogar | P24, P25 | CONFORME | CONFORME |

### Dado sobrevive à saída do segmento (RN-03, CT-13)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-11 | Com os cinco valores gravados e a unidade fora do segmento, abrir a linha e "SALVAR" sem mexer em nada (grava) | Card (CT-13) | grava com aviso de sucesso, sem a aba na tela | "Linha salva com sucesso." sem a aba na tela; o corpo do POST vai com `"esquadrias":null` | P26 + página | CONFORME | CONFORME |
| CEN-12 | Devolver o segmento à unidade e reabrir a linha (grava — parâmetro) | Card (RN-03, CT-13) | os cinco valores continuam lá, iguais | devolvido o segmento ESQUADRIAS, a linha reabre com os cinco valores iguais: "QA PERFIL CONTRAMARCO 3043", "15,00", "8,00", "25,00", "22,50" e margem própria | P28, P29 | CONFORME | CONFORME |

### Campos opcionais (RN-05, CT-14, CV-6)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-13 | Cadastrar uma linha nova sem tocar na aba "ESQUADRIAS" (grava) | Card (RN-05, CT-14) | grava normalmente, sem nenhuma mensagem de obrigatório vinda da aba | "QA LINHA 3043 C" cadastrada sem abrir a aba: "Linha salva com sucesso.", nenhuma mensagem de obrigatório, a grid passa a "Total: 3 registro(s)" | P09 | CONFORME | CONFORME |
| CEN-14 | Editar uma linha e salvar com **um só** campo da aba preenchido (grava) | Card (RN-05) — par espelho da inclusão | grava, sem exigir os outros quatro | salva com só "Acréscimo do arremate (mm)" = 40: "Linha salva com sucesso."; reaberta, relê "40,00" e os outros quatro vazios | P21 | CONFORME | CONFORME |
| CEN-15 | Apagar os campos de uma linha que já tinha valores e salvar; reabrir (grava) | Modelo (cadastro C10, C13) — par espelho | grava vazio e relê vazio, sem erro do sistema | apagados os cinco e salvos: "Linha salva com sucesso."; reaberta, todos vazios e "Usa a margem geral" marcado, sem erro do sistema | P20 | CONFORME | CONFORME |

### Margem de lucro

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-16 | Olhar os rádios "Usa a margem geral" / margem própria: qual vem marcado e o que acontece com o campo de margem em cada um | Card (comentário do dev 22/12) · Sem fonte (o card não diz qual é o padrão) | "Usa a margem geral" marcado ao abrir e o campo de margem indisponível nele (hipótese) | no "+ NOVO", "Usa a margem geral" (valor `G`) vem marcado e o campo de percentual vem vazio e `disabled` — a hipótese se confirma | P07 + página | CONFORME | CONFORME |
| CEN-17 | Gravar com margem própria, reabrir; gravar com "Usa a margem geral", reabrir (grava) | Card (comentário do dev 22/12) | cada escolha é relida como foi gravada | gravada com margem própria 18,50 e relida "P"/"18,50"; gravada com "Usa a margem geral" e relida "G", campo vazio e `disabled`. Trocar para "G" desabilita e limpa o valor | P19, P20 | A CONFIRMAR (r1 CONF-01) | ACEITO (CONF-01) |

### Ícones de ajuda (CV-9, CV-10)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-18 | Os quatro ícones `fas fa-circle-info` com `uk-tooltip`, à direita do rótulo, e o `title` palavra por palavra | Card (CV-9, seção "Ícones de ajuda") | os quatro textos verbatim do card, em português e sem HTML | os quatro `fas fa-circle-info` com `uk-tooltip` estão lá, e os quatro `title` batem palavra por palavra com os textos do card (rev 17) | P03, P23 + página | CONFORME | CONFORME |
| CEN-19 | O par largura/altura do desconto do contramarco | Card (CV-9: "um ícone só") | **um** ícone no rótulo do par, não um por campo | um ícone só, no rótulo "Desconto do contramarco"; "Largura (mm)" e "Altura (mm)" não têm ícone próprio — quatro ícones ao todo | P23 + página | CONFORME | CONFORME |
| CEN-20 | Os cinco campos de cima do modal: "Linha", "Unidade de Negócio", "Forma de Pagamento", "Classificação" e "Prazo" | Card (CV-10: "Nenhum campo de cima do modal recebe ícone") | nenhum ícone de ajuda neles | nenhum ícone de ajuda em "Linha", "Unidade de Negócio", "Forma Pagamento", "Classificação" e "Prazo" | P02, P23 + página | CONFORME | CONFORME |
| CEN-21 | A frase cinza do fim do bloco | Card (CV-10, item 7: "continua onde está") | "Estes são os valores padrão da linha. Cada tipologia pode sobrescrevê-los na aba Opções." presente no fim do bloco | "Estes são os valores padrão da linha. Cada tipologia pode sobrescrevê-los na aba Opções." presente, literal, no fim do bloco | P23 + página | CONFORME | CONFORME |
| CEN-22 | Altura do campo, alinhamento do rótulo e texto da aba em 1920×1080 | Card (seção "Ícones de ajuda") · Padrão (T16) | o ícone não muda a altura do campo nem desalinha o rótulo; nada quebrado, cortado ou por cima de outro elemento | em 1920×1080 conferido: os quatro campos com 30 px de altura e os rótulos com 19 px, com ícone ou sem; o modal cabe na janela (`scrollHeight` = `clientHeight` = 498) e nada fica cortado ou por cima | P23 + página | CONFORME | CONFORME |

### Não regressão do cadastro de Linha (RN-06, CT-15)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-23 | "SALVAR" com "Linha" vazia | Card (CT-15, RN-06) | barra com "O preenchimento do campo “Linha” é obrigatório." e não grava | barra com "O preenchimento do campo “Linha” é obrigatório." (`data-tipo` warning), o modal fica aberto e nada é gravado | P08 | CONFORME | CONFORME |
| CEN-24 | Digitar mais de 50 caracteres em "Linha" | Card (CT-15) | o excedente não entra: ficam os 50 primeiros | `maxlength` 50 no campo: de 64 caracteres digitados ficam os 50 primeiros | P08 + página | CONFORME | CONFORME |
| CEN-25 | Salvar uma linha com nome igual ao de outra já cadastrada (grava) | Card (CT-15: "nome duplicado") | barra com a mesma mensagem de antes da entrega | com o nome "QA LINHA 3043 C" já existente: "Já existe uma Linha cadastrada com o nome informado, verifique." (erro vindo do servidor), o modal fica aberto e nada é gravado | P10 | CONFORME | CONFORME |
| CEN-26 | Os campos de cima do modal continuam carregando e gravando: "Unidade de Negócio", "Forma de Pagamento", "Classificação", "Prazo" (grava) | Card (RN-06) · Modelo (cadastro C12) | carregam as listas, gravam e são relidos — como antes da entrega | as quatro listas carregam; gravados "REPUBLICA…" (149), "BOLETO" (6), "NORMAL" (106) e "À VISTA" (664), e relidos iguais ao reabrir | P22 + página | CONFORME | CONFORME |
| CEN-27 | Clicar duas vezes seguidas em "SALVAR" (grava) | Modelo (transversal T13) | grava uma vez só | **corrigido:** o duplo clique no "+ NOVO" dispara **um só** POST para `/Comercial/Linha/Inserir` e cadastra **uma** linha; a grid vai de 5 para 6. O botão fica `disabled` enquanto a gravação corre | P12, P13 + página | FALHA (r1 FAL-01) | CONFORME |
| CEN-28 | "FECHAR" ou "×" com dados digitados na aba | Padrão ("Sair sem salvar não precisa de confirmação", T12) | sai sem perguntar e sem gravar — não é falha | "CANCELAR" fecha sem perguntar e sem gravar; reaberta, a linha mantém os valores de antes | P05, P06 | CONFORME | CONFORME |
| CEN-37 | Depois de um "SALVAR" barrado pela tela (nome vazio e nome repetido), o botão "SALVAR" volta a funcionar na mesma janela (grava) | Card (comentário do dev 24/12: "Se der erro, ele libera para tentar de novo") | o botão volta habilitado e a segunda tentativa, com nome válido, grava com "Linha salva com sucesso." | depois do "SALVAR" barrado por nome vazio o botão nem chega a desabilitar; depois do barrado por nome repetido a série medida é `DDDD---…` (≈240 ms desabilitado e liberado em seguida). Na mesma janela, trocado o nome para "QA LINHA 3043 D", grava com "Linha salva com sucesso." | P08, P10, P11 + página | — | CONFORME |
| CEN-38 | Clicar duas vezes seguidas em "SALVAR" na **edição** de uma linha já existente (grava) | Modelo (transversal T13) · varredura do desvio da r1 FAL-01 | grava uma vez só, com um aviso de sucesso só, e nenhuma linha nova aparece na grid | o duplo clique no "SALVAR" da edição de "QA LINHA 3043 F" dispara **um só** POST para `/Comercial/Linha/Atualizar`; a grid continua em "Total: 6 registro(s)" | P14 + página | — | CONFORME |
| CEN-39 | Duas abas do navegador com o "+ NOVO" aberto e o mesmo nome de linha, salvando uma depois da outra (grava) | Modelo (regra universal: não gravar dado inválido — a tela proíbe nome de linha repetido) · checklist c01b da r1 | a segunda é barrada com "Já existe uma Linha cadastrada com o nome informado, verifique." e não cadastra a linha repetida | duas abas com "QA LINHA 3043 G" salvas juntas: uma responde "Linha salva com sucesso." e a outra "Já existe uma Linha cadastrada com o nome informado, verifique."; a grid fica com **uma** linha "G" | P15, P16, P17 | — | CONFORME |

### Travas de exclusão (CV-7, CT-15, comentário do dev 22/12)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-29 | Excluir uma linha com matéria-prima vinculada na aba Esquadrias (grava) | Card (comentário do dev 22/12) | "Existe uma matéria-prima vinculada a esta linha, verifique." — **sem** a crase do OBS-01 do 3042 r1 | "Existe uma matéria-prima vinculada a esta linha, verifique." — sem crase; a grid continua em "Total: 7 registro(s)" | P30, P31 | CONFORME | CONFORME |
| CEN-30 | Excluir um banho com matéria-prima vinculada (grava) | Card (comentário do dev 22/12) | "Existe uma matéria-prima vinculada a este banho, verifique." | medido isolado em "QA BANHO 3043 R2" (o QA BANHO 3043 tem uma etapa do card 3045 vinculada, cuja trava dispara antes): "Existe uma matéria-prima vinculada a este banho, verifique."; desfeito o vínculo, o banho exclui — controle positivo | P33, P34, P35 | CONFORME | CONFORME |
| CEN-31 | Excluir uma matéria-prima usada como perfil de contramarco de uma linha (grava) | Card (comentário do dev 22/12) | "Existe uma linha vinculada a esta matéria-prima, verifique." | "Existe uma linha vinculada a esta matéria-prima, verifique."; a grid continua em "Total: 2 registro(s)" | P32 | CONFORME | CONFORME |
| CEN-32 | As três travas de exclusão de Linha do card: vinculada a grupo, a catálogo e a cliente (grava) | Card (CV-7: "continuam valendo com as mesmas mensagens") | cada uma barra com a mensagem de antes da entrega | cada trava medida sozinha em "QA LINHA 3043 B": "Existe um Grupo vinculado à esta linha, verifique.", "Existe um Catálogo vinculado à esta linha, verifique." e "Existe um Cliente vinculado à esta linha, verifique." — as três com a crase do OBS-01 | P36, P37, P38, P39 | CONFORME | CONFORME |
| CEN-33 | Excluir uma linha de teste sem vínculo e, depois, a matéria-prima que ela usava (grava) | Card (comentário do dev 22/12) · Modelo (cadastro C15) | confirmação antes, exclusão com sucesso e a matéria-prima volta a ser excluída | confirmação "Deseja realmente excluir esta Linha?" (CANCELAR/EXCLUIR) e, desfeitos os vínculos, "A linha foi excluída com sucesso." nas cinco linhas de teste. A exclusão da matéria-prima depois de tirada da linha **não** foi refeita, por decisão do testador *(Matheus Nascimento, 2026-12-27)*: a "QA PERFIL CONTRAMARCO 3043" é a massa do catálogo da funcionalidade e continua servindo de perfil nos próximos retestes. O mesmo controle positivo foi medido no banho (CEN-30), e a r1 já havia medido esta exclusão | P30, P40 | CONFORME | CONFORME |

### Servidor e banco

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-35 | Tabela complementar 1:1 com FK para `Almoxarifado_MateriaPrima`, script idempotente e `Comercial_Linha` intacta (CV-1, CV-2) | Card (CV-1, CV-2) | a tabela existe com a FK, o script roda duas vezes sem erro e `Comercial_Linha` tem as colunas de antes | **CV-2 (testador, M1):** `INFORMATION_SCHEMA.COLUMNS` devolve 12 colunas em `Comercial_Linha` — `IdLinha`, `IdGrupoEconomico`, `NomeLinha`, `Ativo`, `IdUsuarioCadastro`, `DataCadastro`, `IdUsuarioUltimaAlteracao`, `DataUltimaAlteracao`, `IdUnidadeNegocio`, `IdClassificacao`, `IdTipoLancamento` e `IdPrazoPagamento` —, exatamente as que o card lista e nenhuma de esquadria. **CV-1 (testador, M2):** o `20261221_LinhaEsquadrias.sql` rodado uma segunda vez no banco de homologação devolveu "Comandos concluídos com êxito.", sem erro de objeto já existente — o `IF OBJECT_ID('dbo.Comercial_LinhaEsquadrias', 'U') IS NULL` que guarda o `CREATE TABLE` único do arquivo (branch `feat/3040-Esquadrias-Cadastro`) encontra a tabela e não faz nada. A tabela e as duas FKs já estavam confirmadas na r1 | P42, P43 (testador, M1 e M2) | CONFORME | CONFORME |
| CEN-36 | O item 6 do card (a tela resolve a Linha sem filtrar o grupo econômico) registrado no card, para virar item próprio (CV-8) | Card (CV-8) | registro presente no card, como declaração do dev | registrado pelo dev no comentário de entrega de 22/12 (id 3411896): "a tela Linha carrega, atualiza e exclui a linha só pelo id, sem conferir o grupo econômico. É falha anterior a esta entrega e não foi corrigida aqui." | card 3043, comentário 3411896 | CONFORME | CONFORME |

## Evidências

<!-- Um bloco por estado ou ação, com os prints dele. Prints: PNN-homolog-<estado>.png; o padrão a seguir (outra tela
nova que já o segue), PNN-padrao-<estado>.png. O print da triagem (TNN-legado-…) é citado na triagem.md. Modelo:

### P04 — <estado ou ação: ex. salvar sem vendedor>

| Homolog |
|---|
| ![P04 homolog](prints/P04-homolog-salvar-sem-vendedor.png) |
-->

### P13 — duplo clique em "SALVAR" no "+ NOVO": uma linha só

| Homolog |
|---|
| ![P13 homolog — a grid depois do duplo clique, com uma única "QA LINHA 3043 F"](prints/P13-homolog-duplo-clique-uma-linha.png) |

### P14 — duplo clique em "SALVAR" na edição

| Homolog |
|---|
| ![P14 homolog — a grid intacta depois do duplo clique na edição](prints/P14-homolog-duplo-clique-edicao.png) |

### P17 — duas abas com o mesmo nome: a segunda é barrada

| Homolog |
|---|
| ![P15 homolog — a aba barrada pela validação de nome único](prints/P15-homolog-duas-abas-aba1.png) |
| ![P16 homolog — a aba que gravou, com "Linha salva com sucesso."](prints/P16-homolog-duas-abas-aba2.png) |
| ![P17 homolog — a grid com uma única "QA LINHA 3043 G"](prints/P17-homolog-duas-abas-grid.png) |

### P23 — a aba "ESQUADRIAS" em 1920×1080

| Homolog |
|---|
| ![P23 homolog — a aba com os quatro ícones de ajuda, os campos alinhados e a frase cinza](prints/P23-homolog-aba-esquadrias-1920.png) |

### P29 — os cinco valores de volta depois da ida e volta do segmento

| Homolog |
|---|
| ![P29 homolog — a aba relida com perfil, 15,00, 8,00, 25,00 e margem própria 22,50](prints/P29-homolog-segmento-devolvido-valores.png) |

### P01 — a grid de Linha no começo da rodada

| Homolog |
|---|
| ![P01 homolog — a massa da r1: “QA LINHA 3043” e “QA LINHA 3043 B”, Total: 2 registro(s)](prints/P01-homolog-grid-inicial.png) |

### P02 — a janela EDITAR LINHA, aba DADOS

| Homolog |
|---|
| ![P02 homolog — a barra de abas com DADOS ativa e ESQUADRIAS em último](prints/P02-homolog-editar-aba-dados.png) |

### P03 — a aba ESQUADRIAS com os valores gravados

| Homolog |
|---|
| ![P03 homolog — os cinco campos relidos da QA LINHA 3043](prints/P03-homolog-editar-aba-esquadrias.png) |

### P04 — a lista Perfil de contramarco padrão

| Homolog |
|---|
| ![P04 homolog — só a matéria-prima ativa da unidade](prints/P04-homolog-lista-perfil-contramarco.png) |

### P06 — reaberta depois do CANCELAR

| Homolog |
|---|
| ![P06 homolog — os valores de antes, intactos: nada do que foi digitado gravou](prints/P06-homolog-reaberto-apos-cancelar.png) |

### P07 — o + NOVO com os padrões da aba

| Homolog |
|---|
| ![P07 homolog — Usa a margem geral marcado e o campo de percentual indisponível](prints/P07-homolog-novo-aba-esquadrias-padrao.png) |

### P08 — SALVAR com Linha vazia

| Homolog |
|---|
| ![P08 homolog — o aviso O preenchimento do campo “Linha” é obrigatório.](prints/P08-homolog-salvar-nome-vazio.png) |

### P09 — cadastro sem tocar na aba

| Homolog |
|---|
| ![P09 homolog — QA LINHA 3043 C na grid, Total: 3 registro(s)](prints/P09-homolog-salvar-sem-tocar-na-aba.png) |

### P10 — nome repetido

| Homolog |
|---|
| ![P10 homolog — o aviso Já existe uma Linha cadastrada com o nome informado, verifique.](prints/P10-homolog-nome-duplicado.png) |

### P11 — a segunda tentativa, depois do erro

| Homolog |
|---|
| ![P11 homolog — a grid com QA LINHA 3043 D: o botão voltou a funcionar na mesma janela](prints/P11-homolog-segunda-tentativa-apos-erro.png) |

### P12 — a grid depois do duplo clique no + NOVO

| Homolog |
|---|
| ![P12 homolog — uma única QA LINHA 3043 E](prints/P12-homolog-duplo-clique-novo-grid.png) |

### P18 — os cinco campos preenchidos antes de salvar

| Homolog |
|---|
| ![P18 homolog — perfil, 12, 7, 30 e margem própria 18,50](prints/P18-homolog-cinco-campos-preenchidos.png) |

### P19 — os cinco campos relidos

| Homolog |
|---|
| ![P19 homolog — 12,00, 7,00, 30,00 e 18,50, com a margem própria marcada](prints/P19-homolog-reabrir-cinco-campos.png) |

### P20 — a aba apagada e relida

| Homolog |
|---|
| ![P20 homolog — os cinco vazios e Usa a margem geral marcado](prints/P20-homolog-campos-apagados-relidos.png) |

### P21 — um só campo preenchido

| Homolog |
|---|
| ![P21 homolog — 40,00 no arremate e os outros quatro vazios](prints/P21-homolog-um-campo-so.png) |

### P22 — os campos do topo relidos

| Homolog |
|---|
| ![P22 homolog — unidade, forma de pagamento, classificação e prazo gravados](prints/P22-homolog-campos-topo-relidos.png) |

### P24 — a unidade 149 no segmento GERAL

| Homolog |
|---|
| ![P24 homolog — o aviso Atualizado com sucesso.](prints/P24-homolog-unidade-segmento-geral.png) |

### P25 — a edição de Linha fora do segmento

| Homolog |
|---|
| ![P25 homolog — a janela sem barra de abas e sem nenhum campo novo](prints/P25-homolog-editar-sem-segmento.png) |

### P26 — salvar a linha fora do segmento

| Homolog |
|---|
| ![P26 homolog — grava normalmente, sem a aba na tela](prints/P26-homolog-salvar-fora-do-segmento.png) |

### P27 — o + NOVO fora do segmento

| Homolog |
|---|
| ![P27 homolog — a janela ADICIONAR LINHA sem abas](prints/P27-homolog-novo-sem-segmento.png) |

### P28 — o segmento ESQUADRIAS devolvido

| Homolog |
|---|
| ![P28 homolog — o aviso Atualizado com sucesso.](prints/P28-homolog-unidade-segmento-devolvido.png) |

### P30 — a confirmação de exclusão de Linha

| Homolog |
|---|
| ![P30 homolog — Deseja realmente excluir esta Linha? com CANCELAR e EXCLUIR](prints/P30-homolog-confirmacao-excluir-linha.png) |

### P31 — a trava da linha com matéria-prima

| Homolog |
|---|
| ![P31 homolog — Existe uma matéria-prima vinculada a esta linha, verifique. — sem crase](prints/P31-homolog-trava-linha-com-materia-prima.png) |

### P32 — a trava da matéria-prima usada como contramarco

| Homolog |
|---|
| ![P32 homolog — Existe uma linha vinculada a esta matéria-prima, verifique.](prints/P32-homolog-trava-materia-prima-contramarco.png) |

### P33 — o QA BANHO 3043 barrado pela trava da etapa

| Homolog |
|---|
| ![P33 homolog — Existe uma etapa vinculada a este banho, verifique. — a massa do card 3045 escondia a trava que se queria medir](prints/P33-homolog-banho-trava-da-etapa.png) |

### P34 — a trava do banho com matéria-prima, isolada

| Homolog |
|---|
| ![P34 homolog — Existe uma matéria-prima vinculada a este banho, verifique. no QA BANHO 3043 R2](prints/P34-homolog-trava-banho-com-materia-prima.png) |

### P35 — o banho de teste excluído depois de desfeito o vínculo

| Homolog |
|---|
| ![P35 homolog — O banho foi excluído com sucesso. — controle positivo da trava](prints/P35-homolog-banho-r2-excluido.png) |

### P37 — a trava da linha com catálogo

| Homolog |
|---|
| ![P37 homolog — Existe um Catálogo vinculado à esta linha, verifique.](prints/P37-homolog-trava-linha-com-catalogo.png) |

### P38 — o vínculo do cliente em Linhas Liberadas

| Homolog |
|---|
| ![P38 homolog — a caixa marcada e o aviso Cliente salvo com sucesso.](prints/P38-homolog-cliente-linha-liberada.png) |

### P39 — a trava da linha com cliente

| Homolog |
|---|
| ![P39 homolog — Existe um Cliente vinculado à esta linha, verifique.](prints/P39-homolog-trava-linha-com-cliente.png) |

### P40 — a exclusão limpa das linhas de teste

| Homolog |
|---|
| ![P40 homolog — A linha foi excluída com sucesso. nas cinco, e a grid de volta a Total: 2 registro(s)](prints/P40-homolog-exclusao-limpa.png) |

### P41 — a massa do catálogo no fim da rodada

| Homolog |
|---|
| ![P41 homolog — QA LINHA 3043 com os cinco valores intactos](prints/P41-homolog-massa-final.png) |

### P42 — as colunas de `Comercial_Linha`, sem nenhuma de esquadria

| Homolog |
|---|
| ![P42 homolog — INFORMATION_SCHEMA.COLUMNS no banco de homologação: 12 colunas, nenhuma de esquadria](prints/P42-homolog-colunas-comercial-linha.png) |

### P43 — o script da tabela complementar rodado uma segunda vez

| Homolog |
|---|
| ![P43 homolog — Comandos concluídos com êxito., sem erro de objeto já existente](prints/P43-homolog-script-idempotente.png) |

### P05 — o teto dos três campos de milímetros

| Homolog |
|---|
| ![P05 homolog — "9999" nos três campos de mm; eles não têm a máscara de percentual](prints/P05-homolog-aba-esquadrias-valores-digitados.png) |

### P44 — o teto da "Margem própria (%)"

| Homolog |
|---|
| ![P44 homolog — digitar "99999999" deixa "999,99" no campo `esq-margem-lucro`, de `maxlength` 6](prints/P44-homolog-margem-propria-999-99.png) |

## Histórico
- 2026-12-27 — M1 respondido pelo testador: consulta `INFORMATION_SCHEMA.COLUMNS` em `Comercial_Linha` no banco de homologação, 12 colunas e nenhuma de esquadria. Print salvo como `P42-homolog-colunas-comercial-linha.png`. O CV-2 do CEN-35 fica conferido.
- 2026-12-27 — M2, passo 1: o `20261221_LinhaEsquadrias.sql` foi lido no repositório do GCPro (branch `feat/3040-Esquadrias-Cadastro`, ainda não na `main`). É um `CREATE TABLE` único guardado por `IF OBJECT_ID('dbo.Comercial_LinhaEsquadrias', 'U') IS NULL`, com a PK em `IdLinha` (1:1), a FK para `Comercial_Linha` com `ON DELETE CASCADE` e a FK para `Almoxarifado_MateriaPrima`. Sem `DROP` e sem `ALTER`: rodar de novo é seguro. Falta o passo 2 (executar de novo), que é do testador.
- 2026-12-27 — M2, passo 2, respondido pelo testador: o script rodado uma segunda vez no banco de homologação devolveu "Comandos concluídos com êxito.". Print salvo como `P43-homolog-script-idempotente.png`. O CEN-35 fica CONFORME, e com ele o CV-1 e o CV-2.
- 2026-12-27 — decisões do testador (Matheus Nascimento), pedidas no encerramento: **CONF-01** ACEITO — só este card (sem teto para a margem própria); **OBS-01** corrigir a crase só nas três mensagens da Linha, sem varrer as outras telas; **CEN-33** preservar a "QA PERFIL CONTRAMARCO 3043", sem refazer a exclusão da matéria-prima; **CEN-34** fora do escopo da rodada.
- 2026-12-27 — CEN-34 retirado da tabela de cenários por essa decisão. Ele media a limpeza dos campos de esquadria no DTO quando a unidade não é do segmento (CV-5) e só se mede forjando um POST, que está fora do olhar do usuário por decisão do time. O efeito pelo usuário continua medido no CEN-11 (o cliente manda `"esquadrias":null` fora do segmento) e no CEN-12 (o dado gravado sobrevive à saída e ao retorno do segmento). Os demais cenários mantiveram os números, como manda a skill.
- 2026-12-27 — rodada encerrada: **CONFORME**. 0 falhas · 0 itens a confirmar pendentes · 38 de 38 cenários verificados. Responsividade CONFORME, 15 de 15 itens. A FAL-01 da r1 está corrigida, a CONF-01 foi aceita e sobra a OBS-01, que não pesa no resultado.
- 2026-12-27 — conferência final dos prints citados nos itens (passo 5): P36, P37 e P39 mostram as três mensagens com a crase, como a OBS-01 afirma. O P05, porém, mostrava os campos de mm com "9999" e a "Margem própria (%)" **vazia** — não sustentava o que a CONF-01 diz. Capturei o `P44-homolog-margem-propria-999-99.png` (digitar "99999999" deixa "999,99"; `maxlength` 6), troquei o print do item e devolvi ao P05 a legenda do que ele de fato mostra. Nada foi gravado: o modal saiu por "CANCELAR" e a grid continua com "QA LINHA 3043" e "QA LINHA 3043 F".
- atrito: a legenda do P05 afirmava mais do que o print mostrava, e isso só apareceu no passo 5 do encerramento. O bloco de Evidências foi montado em lote, por script, a partir do texto do cenário, sem reabrir a imagem. Categoria: SKILL/SCRIPT.
- 2026-12-27 — catálogo `conhecimento/funcionalidades/aba-esquadrias-na-linha.md` atualizado: a máscara dos campos de mm corrigida, o mecanismo da trava do "SALVAR", a validação de nome único no servidor, a ordem em que as travas de exclusão disparam, a modelagem do complemento (`DECIMAL(5, 2)` na margem, `DECIMAL(6, 2)` nos mm), as 12 colunas de `Comercial_Linha`, a idempotência do script e a massa nova (QA LINHA 3043 F; a B foi excluída).
- atrito: no reteste, o `gerar_relatorio_dev.py` só escreve o "O que foi corrigido" quando **nada** ficou a ajustar (função `card_aprovado`). Com um item em aberto — aqui, uma OBS que nem reprova — ele vai pela via normal, com "@dev Favor ajustar" e sem o checklist da rodada anterior, contra o que o `references/reteste.md` manda. Escrevi o bloco à mão. Categoria: SCRIPT.
- atrito: o CEN-39 (duas abas do navegador salvando o mesmo nome ao mesmo tempo) foi o único jeito de provar que a unicidade é do servidor, e não está em modelo nenhum — o transversal T13 só cobre o duplo clique na mesma página, que a tela resolve desabilitando o botão. Categoria: MODELO.
- 2026-12-27 — comentário de resultado publicado no card 3043 pelo MCP do Azure: **id 3420070** (APROVADO). Sem PDF nesta rodada: o `preparar_entrega_dev.py` não o gera em card aprovado, por regra própria (C46), e o comentário coube inteiro em texto.
- 2026-12-27 — o teto de 999,99% da "Margem própria (%)" (CONF-01) vem do tipo da coluna, `MargemLucro DECIMAL(5, 2)`: não é regra de negócio escrita em lugar nenhum, é o que cabe no campo. Pôr teto menor exige trava na tela e no servidor, como o dev ofereceu.

- 2026-12-27 — validação aberta por Matheus Nascimento (reteste da r1, encerrada NÃO CONFORME em 2026-12-23).
- 2026-12-27 — card relido no Azure (rev 17): nenhum critério novo e nenhum escopo mexido desde a r1, então a
  triagem da r1 (NOVA, 14 partes, nenhuma troca de tela) foi copiada e continua valendo.
- 2026-12-27 — relato de correção do dev lido no card (comentário 3415876, 24/12): só o `c01a` do checklist (trava
  do botão "SALVAR"); o `c01b` (validação de nome único no servidor) não foi citado, e as perguntas do `c02a`
  (teto da margem) e do `c03a/b/c` (crase) voltaram para o testador.
- 2026-12-27 — 39 cenários: os 36 da r1 reconferidos e 3 novos, vizinhos da correção — CEN-37 (o botão volta a
  funcionar depois de um "SALVAR" barrado), CEN-38 (duplo clique na edição, que a r1 não mediu) e CEN-39 (duas abas
  com o mesmo nome, para o `c01b`).
- 2026-12-27 — OK do testador para os testes que gravam, pela tabela da montagem: criar e excluir registros com
  prefixo `QA` e trocar o segmento da unidade 149 de ida e volta.
- 2026-12-27 — Playwright, homolog (`admin44`, unidade REPUBLICA INDUSTRIA DE ESQUADRIAS, 1920×1080, `dpr` 1).
  Gravou: "QA LINHA 3043 C", "D", "E", "F" e "G" (criadas) e "QA LINHA 3043 B" (da r1) — todas excluídas no fim,
  menos a "QA LINHA 3043 F"; "QA BANHO 3043 R2" (criado e excluído); o segmento da unidade 149 (ESQUADRIAS → GERAL
  → ESQUADRIAS); os campos de "QA LINHA 3043 F"; os vínculos de linha do "QA GRUPO 3043", do "QA CATALOGO 3043" e
  do "QA CLIENTE 3043" (feitos e desfeitos); e a cor da "QA PERFIL CONTRAMARCO 3043" (trocada e devolvida). Não
  gravou: os cliques que a tela barra antes de enviar (CEN-23, CEN-25) e o CEN-06/CEN-07, encerrados em "CANCELAR".
- 2026-12-27 — a r1 FAL-01 foi medida pelo número de requisições, não só pela grid: o duplo clique dispara **um só**
  POST. O código do botão confirma o mecanismo — flag de reentrância, `.prop("disabled", true)` no
  `.gcpro-button-salvar` e liberação no `.always()`, que cobre também o caminho de erro.
- 2026-12-27 — o `c01b` (nome único no servidor) está atendido na prática: a validação é do servidor (a mensagem
  chega pelo `.fail` do POST) e segurou mesmo com duas abas salvando juntas (CEN-39).
- 2026-12-27 — atrito: o CEN-30 não mediu o que devia de primeira. A massa do card 3045 (QA ETAPA 3045 A/B/C) ligou
  uma etapa ao "QA BANHO 3043", e a trava da etapa dispara antes da trava da matéria-prima — a mensagem veio
  "Existe uma etapa vinculada a este banho, verifique.". Isolei criando o "QA BANHO 3043 R2" só para o teste, sem
  tocar na massa do 3045. Categoria MODELO/MASSA: massa compartilhada entre cards da mesma entrega esconde a trava
  que se quer medir.
- 2026-12-27 — previsão errada: eu esperava, pelo catálogo da funcionalidade, que os três campos de mm usassem a
  máscara de percentual ("2250" → "22,50"). Eles não usam: "2250" fica "2250", com teto de 4 dígitos, e só a
  margem tem a máscara. A r1 já tinha medido isso certo no CEN-06 ("12,5" fica "12,5"); foi o texto do catálogo
  que generalizou a máscara da margem para os campos de medida. Catálogo corrigido no encerramento.
- 2026-12-27 — cada trava do CV-7 foi medida sozinha, numa linha livre ("QA LINHA 3043 B"), tirando o vínculo
  anterior antes de testar a seguinte: a trava da matéria-prima da "QA LINHA 3043" dispara antes de todas e
  esconderia as três.
