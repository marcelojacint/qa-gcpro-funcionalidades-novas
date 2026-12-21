# Funcionalidade nova — card 3042 · aba Esquadrias na Matéria-Prima

| Campo | Valor |
|---|---|
| Card | 3042 |
| Funcionalidade | aba Esquadrias na Matéria-Prima |
| Tela | Estoque > Cadastros > Matéria-Prima |
| Correlação com a legado | NOVA |
| Testador | Matheus Nascimento |
| Data | 2026-12-21 |
| Rodada | r1 |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | CONFORME |

## Resumo

**Resultado:** CONFORME — a aba "Esquadrias" faz o que o card pediu, no padrão das telas novas: aparece só nas unidades do segmento ESQUADRIAS e não é sequer renderizada fora dele, grava e relê os oito campos de RF-02 sem perder nada, sobrevive a tirar e recolocar o segmento, não atrapalha nenhum caminho antigo do cadastro de Matéria-Prima e traz os nove ícones de ajuda com o texto do card palavra por palavra.

**Contagem:** 0 falhas (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 itens a confirmar pendentes · 39 de 39 cenários verificados

- Nenhuma falha.
- Aceito nesta rodada: CONF-02 — três campos entregues além dos oito que o card pede (ACEITO — só este card, Matheus Nascimento, 2026-12-21). O card deve ser atualizado para descrevê-los.
- Observação para o dev, sem peso no resultado: OBS-01 — crase indevida em "Existe uma Matéria-Prima vinculada à esta linha, verifique.".
- Fora do escopo desta rodada, por decisão do testador (2026-12-21): CEN-34 (banco — tabela complementar, FKs, procedures e idempotência do script, passo a passo M1) e CEN-33 (POST forjado fora do segmento, passo a passo M2). Os dois voltam com o mesmo ID se a rodada for reaberta.
- Melhor do que o declarado: o dev avisou no card que excluir uma Linha ou um Banho em uso seria barrado "com erro genérico"; as duas mensagens são específicas (CEN-31).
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

### CONF-02 — Três campos entregues além dos oito que o card pede

- **Cenário:** CEN-36, CEN-35
- **Onde:** Estoque > Cadastros > Matéria-Prima → "Editar" → aba "ESQUADRIAS" (evidência P05, P06)
- **Esperado:** RF-02 lista **oito** campos: "código do fabricante, linha, peso em kg/m, método de preço (Kilo ou Barra), tamanho da barra, preço da barra, cor e espessura".
- **Homolog:** a aba tem, além desses oito, mais três: **"Usa no módulo de esquadrias"** (`esq-tipo-item`), **preço unitário do acessório** (`esq-valor-unitario`) e **preço por m² do vidro** (`esq-valor-m2`). O "Usa no módulo" ainda governa quais campos aparecem, de modo que os oito de RF-02 nunca aparecem juntos: "Perfil" mostra sete deles e "Vidro" mostra a espessura.
- **Por que pode ser intencional:** o dev declarou os três no comentário de entrega ("estão no protótipo e o cálculo vai usar"), e o **próprio card** já contava com o "Usa no módulo": ele é o primeiro dos nove ícones de ajuda, com o texto "Define se o item entra no cálculo de esquadrias **e quais campos aparecem aqui**". Nesse sentido a distribuição por tipo de item é do card, não uma invenção da entrega.
- **Pergunta:** os três campos a mais ficam como estão (e o card é atualizado para descrevê-los), ou o cálculo das tipologias espera outro desenho? E, em particular: um item do tipo "Perfil" deveria poder guardar **espessura** — hoje ela só aparece em "Vidro"?
- **Quem decidiu:** Matheus Nascimento, 2026-12-21 — os três campos ficam como estão e o card é atualizado para descrevê-los; a espessura continua só em "Vidro". Nada aqui volta para o dev como correção.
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

### OBS-01 — Crase indevida na mensagem que barra a exclusão da Linha

- **Onde:** Comercial > Desenv. de Produtos > Linha → "Excluir" numa linha em uso na aba Esquadrias (evidência P13)
- **Como reproduzir:** entrar numa unidade do segmento ESQUADRIAS → Estoque > Cadastros > Matéria-Prima → "Editar" → aba "ESQUADRIAS" → escolher uma "Linha" e salvar → Comercial > Desenv. de Produtos > Linha → "BUSCAR" → "Excluir" nessa linha → "EXCLUIR" na confirmação.
- **Observado:** a trava funciona e a mensagem é específica, mas está escrita "Existe uma Matéria-Prima vinculada **à** esta linha, verifique." — com crase antes de pronome demonstrativo. A mensagem irmã, do Banho, está correta: "Existe uma matéria-prima vinculada **a** este banho, verifique." As duas também divergem na grafia do substantivo ("Matéria-Prima" x "matéria-prima").
- **Atenção:** é só o texto; o comportamento está certo nas duas telas e é melhor do que o dev declarou no card (ele avisou que a exclusão seria barrada "com erro genérico", e as duas mensagens são específicas). Não pesa no resultado.
- **Sugestão ao dev:** trocar por "Existe uma matéria-prima vinculada a esta linha, verifique.", deixando as duas mensagens na mesma forma.

| Homolog |
|---|
| ![P13 homolog — mensagem ao tentar excluir a linha em uso](prints/P13-homolog-excluir-linha-em-uso.png) |


## Cenários

<!-- Os cenários nascem da triagem (triagem.md): os critérios do card, os padrões das telas novas e os modelos de
teste (modelos-de-teste/) — nenhum compara com a legado; a parte que é troca de tela foi para a qa-paridade-legado.
Uma tabela por parte da funcionalidade (### <parte>), a primeira sempre a do discriminante. Uma linha por cenário; o ID (CEN-NN) não muda entre rodadas.

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-01 | (exemplo) Menu "Comercial > Pedido > Aprovação" aparece | Card (crit. 1) | item "Aprovação" no menu | não aparece | P01 | FALHA (FAL-02) |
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
| CEN-01 | Abrir "Estoque > Cadastros > Matéria-Prima" numa unidade do segmento ESQUADRIAS e editar um registro | Card (descrição: a tela "não tem abas hoje") + Card (comentário do dev 21/12: "a janela ganhou as abas Dados e Esquadrias") | a janela abre com barra de abas e a aba "Esquadrias" em **último** lugar; a tela tem título e caminho no topo | na REPUBLICA INDUSTRIA DE ESQUADRIAS e na MN VARIEDADES a janela "EDITAR MATÉRIA-PRIMA" abre com a barra de abas "DADOS" (ativa) e "ESQUADRIAS" (em último); a tela tem o título "Matéria-Prima" e o caminho no topo | P04, P08 | CONFORME |

### Parte 1 — Aba Esquadrias: os oito campos, gravar e reler

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-02 | Os oito campos de RF-02 existem na aba | Card (RF-02) | estão lá os oito: código do fabricante, linha, peso em kg/m, método de preço, tamanho da barra, preço da barra, cor e espessura | os oito de RF-02 existem na aba, distribuídos por "Usa no módulo": Perfil mostra Código, Linha, Peso, Kilo/Barra, Tamanho e Preço da barra, Cor; Vidro mostra Espessura. A distribuição é a do próprio card (ícone 1: "define … quais campos aparecem aqui") | P05, P06 + página | CONFORME |
| CEN-03 | Opções de "Método de preço" | Card (RF-02: "método de preço (Kilo ou Barra)") | a lista tem "Kilo" e "Barra" | "Método de preço": dois rádios, "Kilo" (marcado ao abrir) e "Barra" | P05 + página | CONFORME |
| CEN-04 | Combos "Linha" e "Cor" trazem as opções do grupo | Card (item 5: combos "linha e cor") | cada combo lista as linhas/cores ativas do grupo, sem vir vazio | "Linha" com "Selecione" + "METALVALE"; "Cor" com "Selecione" + 88 banhos — nenhum veio vazio | P05 + página | CONFORME |
| CEN-05 | Preencher os oito campos, "SALVAR" e reabrir pelo "Editar" (grava) | Card (CT-05) | aviso de sucesso e, ao reabrir, os oito valores iguais aos digitados | "Matéria-prima atualizada com sucesso." e, reaberta pelo "Editar", a aba trouxe os mesmos valores: Perfil, "QA-SU-001", "QA LINHA 3042", peso "1,500", "Barra", tamanho "6,000", preço "90,00", cor "QA COR 3042" — nenhum valor mudou (o peso digitado "1,5" e o tamanho "6" voltam com três casas, mesmo valor) | P11, P16 | CONFORME |
| CEN-06 | Digitar tecla por tecla nos numéricos (peso, tamanho da barra, preço da barra, espessura) e sair com Tab | Padrão ("Campo se digita tecla por tecla") | máscara e trava agem ao digitar; o valor lido depois do Tab é o que a tela mostra | "abc" no peso e no preço não entra (fica vazio); "-5" vira "5" e "-10" vira "0,10" (o "-" é ignorado); "1,5" aceito; "123456" no preço vira "1.234,56" | página | CONFORME |
| CEN-07 | "Preço da barra (R$)" na tela | Padrão ("Valor em moeda fica numa linha só") | "R$" e o número na mesma linha | "Preço da barra (R$)" com a unidade no rótulo e o auxiliar "Equivale a R$ 10,00 por kg" com "R$" e número na mesma linha | P07 | CONFORME |
| CEN-08 | Valores inválidos nos numéricos: negativo, texto ("abc"), e acima do máximo | Modelo (cadastro C04) | não grava valor inválido nem dá erro do sistema | não grava inválido: letras não entram, negativo perde o "-"; "999999999" no peso é cortado em "9999999" | página | CONFORME |
| CEN-09 | "Código" no tamanho máximo (50) e um caractere a mais | Card (comentário do dev 21/12: "o código aceita 50 caracteres") | aceita 50; o 51º não entra | 50 "A" entram inteiros; 51 "B" param em 50 (`maxlength=50`) | página | CONFORME |
| CEN-10 | Acentos, "ç" e apóstrofo no "Código" e espaços nas pontas | Modelo (cadastro C06) | grava e exibe igual ao digitado, sem lixo de codificação | digitado `QA-Ç-D'Ávila-ãõ`, releu `QA-Ç-D'ÁVILA-ÃÕ`: acentos, "ç" e apóstrofo intactos, sem lixo de codificação. As maiúsculas são convenção da própria tela — o campo antigo "Nome" (aba Dados) e o "Código" novo têm os dois `text-transform: uppercase` e gravam em maiúsculas | página | CONFORME |
| CEN-11 | Mesmo "Código" + "Linha" em duas matérias-primas (grava) | Card (comentário do dev 21/12: "Código + linha repetidos são aceitos por enquanto") | aceita, sem aviso de duplicidade | aceita: com o mesmo "Código" ("QA-SU-001") e a mesma "Linha" de outra matéria-prima, "Matéria-prima cadastrada com sucesso.", sem aviso de duplicidade — como o dev declarou | página | CONFORME |
| CEN-12 | "Preço da barra" conforme o "Método de preço" | Sem fonte (o card cita o comportamento no `materiaPrima.ts`, mas não diz qual) | o campo reage ao método escolhido — habilita/desabilita ou limpa (hipótese) | o "Método de preço" muda a tela: com "Kilo" aparece o auxiliar "Equivale a R$ 10,00 por kg"; com "Barra" o auxiliar some (`esq-valor-kg` invisível e sem texto). "Tamanho da barra" e "Preço da barra" seguem visíveis e editáveis nos dois | P07 + página | CONFORME |

### Parte 2 — Regra de exibição da aba pelo segmento

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-13 | Unidade do segmento ESQUADRIAS: a aba aparece no "+ NOVO", no "Editar" e no "Visualizar" | Card (RN-01) | a aba "Esquadrias" aparece nos três | aparece nos três: "CADASTRAR MATÉRIA-PRIMA" (P08), "EDITAR MATÉRIA-PRIMA" (P04) e "VISUALIZAR MATÉRIA-PRIMA" — conferido na MN VARIEDADES e na REPUBLICA INDUSTRIA DE ESQUADRIAS | P04, P05, P08 | CONFORME |
| CEN-14 | Unidade de outro segmento (ou sem segmento): a aba não é **renderizada** (não só escondida) | Card (RN-02, CT-06: "Conferir no inspetor que a aba não está apenas escondida") | nenhuma aba "Esquadrias" e nenhum campo de esquadria no HTML da página | na LOJA (GERAL) a janela "EDITAR MATÉRIA-PRIMA" não tem nenhuma barra de abas (`.uk-tab` = 0) e o HTML da modal não traz nenhum vestígio dos campos de esquadria — não é renderizada, não está escondida | P02 + página | CONFORME |
| CEN-15 | Fora do segmento: grid, filtros e mensagens da tela | Card (RN-02, CV-8: grid e filtros "não alterar") | nenhuma coluna, filtro ou mensagem nova; a tela como antes da entrega | grid igual nas duas unidades: "DESCRIÇÃO", "TIPO MATÉRIA-PRIMA", "SITUAÇÃO", "AÇÕES", "Total: 14 registro(s)"; filtros "Tipo matéria-prima", "Descrição" e "Situação"; nenhuma mensagem nova | P01, P04 | CONFORME |

### Parte 3 — Reestruturação da janela em abas

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-16 | A aba "Dados" traz todos os campos que a tela já tinha | Card (item 2: "a aba de dados atuais (todos os campos de hoje, sem mudar nada)") | nenhum campo de hoje sumiu nem mudou de rótulo | a aba "DADOS" traz os mesmos 10 campos da LOJA: "Tipo Matéria-Prima", "Nome", "Unidade de Compra", "Unidade de Utilização", "Custo Informado", "Custo Médio", "Código NCM", "Exceção Fiscal", "Origem Mercadoria", "Ativa" | P02, P04 + página | CONFORME |
| CEN-17 | Clicar em cada aba abre o painel correspondente | Card (item 3: "o UIkit casa a aba e o painel por posição: … abre a aba errada") | "Dados" abre o painel de dados e "Esquadrias" o de esquadrias — nunca o painel trocado | "DADOS" abre o painel de dados e "ESQUADRIAS" o de esquadrias; nenhuma troca de painel | P04, P05 | CONFORME |
| CEN-18 | Ícone de ajuda na aba "Dados" | Card (CV-11: "Nenhum ícone de ajuda na aba Dados") | nenhum campo da aba "Dados" tem ícone de ajuda | a aba "DADOS" tem só os dois ícones que já existiam antes da entrega ("Código NCM" e "Origem Mercadoria", `fa-info-circle`); nenhum ícone novo | P02, P04 + página | CONFORME |

### Parte 4 — O dado sobrevive à saída do segmento

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-19 | Tirar o segmento da unidade, abrir a matéria-prima e "SALVAR" sem mexer em nada; remarcar o segmento e reabrir (grava) | Card (RN-03, CT-07) | no passo sem segmento a aba não aparece; remarcado o segmento, os mesmos valores estão lá | com o segmento da unidade devolvido a GERAL a janela abre sem nenhuma aba (`.uk-tab` = 0) e sem nenhum campo de esquadria, já na primeira vez e **sem relogar**; "SALVAR" sem mexer em nada devolveu "Matéria-prima atualizada com sucesso."; remarcado ESQUADRIAS, a aba voltou com os mesmos oito valores (Perfil, "QA-SU-001", "QA LINHA 3042", "1,500", "Barra", "6,000", "90,00", "QA COR 3042") | P15, P16 | CONFORME |

### Parte 5 — Somente leitura no "Visualizar"

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-20 | Abrir a matéria-prima pelo "Visualizar" | Card (CT-09, CV-4) | os oito campos aparecem preenchidos e **nenhum** aceita edição | no "VISUALIZAR MATÉRIA-PRIMA" da "QA MP ESQUADRIAS 3042" os oito campos aparecem **preenchidos** e todos travados (inputs `readonly`, selects e rádios `disabled`); único botão: "FECHAR" | P12 | CONFORME |

### Parte 6 — Os nove ícones de ajuda

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-21 | Os nove ícones existem, à direita do rótulo | Card (CV-10; padrão do ajuste #295) | nove ícones `fa-circle-info` com `uk-tooltip`, à direita do rótulo — nunca dentro nem depois do campo | nove ícones `fas fa-circle-info` com `uk-tooltip`, um por campo, todos à direita do rótulo | P05, P06 + página | CONFORME |
| CEN-22 | O texto de cada um dos nove, palavra por palavra | Card (CV-10: "com o texto verbatim") | cada `title` igual ao texto do card, em português e sem HTML | os nove `title` conferidos caractere a caractere contra o card: idênticos, em português e sem HTML | página | CONFORME |
| CEN-23 | O texto cinza de "Código", "Linha", "Cor" e "Espessura" | Card (CV-10: "o texto cinza … é removido") | não há texto cinza de explicação nesses quatro campos | nenhum texto cinza em "Código", "Linha", "Cor" e "Espessura" — a explicação só no tooltip | P05, P06 | CONFORME |
| CEN-24 | O ícone e a altura do campo em 1920×1080 | Padrão ("Defeito visual da tela nova vira observação") | o ícone não muda a altura do campo nem desalinha o rótulo | em 1920×1080 o ícone fica na mesma linha do rótulo, sem mudar a altura do campo nem desalinhar | P05, P06 | CONFORME |

### Parte 7 — Não regressão do cadastro de Matéria-Prima

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-41 | "SALVAR" com o cadastro inteiro vazio e com cada obrigatório faltando sozinho | Modelo (cadastro C02, C03) | barra sem enviar nada ao servidor, dizendo qual campo falta | barra antes de enviar (nenhuma requisição não-GET saiu, com o envio bloqueado): vazio → "O preenchimento do campo “Descrição” é obrigatório."; com o nome → "O preenchimento do campo “Tipo de matéria-prima” é obrigatório.\nO preenchimento do campo “Unidade de compra” é obrigatório.\nO preenchimento do campo “Unidade de utilização” é obrigatório."; preenchendo um a um, a mensagem some campo a campo. Aviso `data-tipo="warning"` | página | CONFORME |
| CEN-25 | Cadastrar matéria-prima nova sem tocar na aba "Esquadrias" (grava) | Card (RN-05, CT-08) | grava normalmente, sem mensagem de obrigatório | criado o tipo "QA ESQUADRIAS 3042" para o teste, cadastrou sem tocar na aba: "Matéria-prima cadastrada com sucesso.", sem nenhuma mensagem de obrigatório vinda da aba | P10 | CONFORME |
| CEN-26 | Cadastrar com nome duplicado | Card (CT-10; comentário do dev 21/12: "nome duplicado recusado, ok") | recusa, com a mesma mensagem de antes | recusa sem gravar: "Ja existe uma materia prima cadastrada com a descricao informada, verifique." (`data-tipo="error"`) — a mesma mensagem de antes da entrega, sem acentos (pré-existente, fora do escopo deste card) | página | CONFORME |
| CEN-27 | Editar, mudar um campo da aba e "CANCELAR" | Modelo (cadastro C13) | nada gravado: ao reabrir, o valor anterior continua lá | mudei o "Código" da aba para "NAO-DEVE-GRAVAR" e saí no "FECHAR"; reaberta, a aba continua com "QA-SU-001" — nada gravado | página | CONFORME |
| CEN-28 | Excluir matéria-prima **com dados na aba**, criada para o teste (grava) | Card (comentário do dev 21/12: "Exclusão de matéria-prima com dados na aba: ok") | exclui com confirmação antes, sem erro do sistema e sem deixar registro pela metade | a confirmação vem antes ("Deseja realmente excluir esta matéria-prima?") e a exclusão da "QA MP ESQUADRIAS 3042 B", que tinha "Código" e "Linha" gravados na aba, devolveu "Matéria-prima excluída com sucesso."; o registro saiu da grid, sem erro do sistema. **Indicador de que a linha complementar saiu junto:** excluída também a última matéria-prima que usava a "QA LINHA 3042" e o "QA COR 3042", os dois passaram a excluir sem reclamar ("A linha foi excluída com sucesso.", "O banho foi excluído com sucesso.") — antes a trava barrava. A ausência da linha no banco, em si, só por consulta (M1) | P20 | CONFORME |
| CEN-29 | Excluir matéria-prima com movimentação de estoque | Card (CT-10) | barra com a mesma mensagem de antes da entrega | barra, com a mesma mensagem de antes da entrega: dada uma movimentação avulsa de entrada de 5 na "QA MP DUPLO MINÚSCULO" ("A movimentação avulsa foi salva com sucesso!"), a exclusão devolveu "Existe um estoque vinculado a esta materia prima, verifique." (`data-tipo="error"`) e o registro seguiu na grid. A mensagem também vem sem acentos, como a de nome duplicado — pré-existente | P18, P19 | CONFORME |
| CEN-30 | Cadastrar matéria-prima nova e conferir a criação dos estoques por unidade (grava) | Card (CT-10) | os estoques por unidade são criados como antes da entrega | as três matérias-primas criadas para o teste aparecem em Estoque > Estoque com o filtro "Tipo" = "MATÉRIA PRIMA" ("Total: 3 registro(s)"), cada uma com MÍNIMO, MÁXIMO, ESTOQUE, RESERVA e DISPONÍVEL zerados e a ação "POR LOCAL" — o estoque é criado junto com o cadastro, como antes da entrega. Medido numa unidade só: o `admin44` alcança apenas a REPUBLICA, e o filtro "Unidade de Negócio" da tela só lista essa | P17 | CONFORME |
| CEN-31 | Excluir uma "Linha" ou um "Banho" em uso na aba | Card (comentário do dev 21/12: "é barrado, mas com erro genérico. A mensagem será feita na 3043") | é barrado; a mensagem genérica **não reprova aqui**, por declaração do dev | a confirmação vem antes ("Deseja realmente excluir esta Linha?" / "Deseja realmente excluir este Banho?") e a exclusão é barrada com mensagem **própria**, não genérica: "Existe uma Matéria-Prima vinculada à esta linha, verifique." e "Existe uma matéria-prima vinculada a este banho, verifique." (`data-tipo="error"`), com os dois registros intactos na grid. Melhor do que o dev declarou; a crase da primeira está em OBS-01 | P13, P14 | CONFORME |

### Parte 8 — Combos carregados só quando a aba aparece

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-32 | Abrir o formulário fora do segmento e ver os pedidos da tela | Card (CV-5: "Combos de linha e de cor carregados só quando a aba aparece"; item 5: "Fora do segmento, nenhuma consulta a mais") | fora do segmento não há pedido de linha nem de cor | fora do segmento o HTML da modal não traz os combos de linha nem de cor (nenhum vestígio), então não há o que carregar | P02 + página | CONFORME |

### Parte 9 — Limpeza dos campos no servidor

**Fora do escopo desta rodada** *(Matheus Nascimento, 2026-12-21)*. O CEN-33 (POST forjado com campos de esquadria
numa unidade fora do segmento, CV-6 do card) fica fora do olhar do usuário por decisão do time ("nada aberto pelo
console, por chamada direta"), então o agente não o executa. Foi entregue ao testador como passo a passo **M2** e
volta com o mesmo ID se a rodada for reaberta.


### Parte 10 — Banco: tabela complementar e procedures

**Fora do escopo desta rodada** *(Matheus Nascimento, 2026-12-21)*. O CEN-34 (tabela complementar 1:1 com FKs para
`Comercial_Linha` e `Comercial_Banho`, `Almoxarifado_MateriaPrima` e as três procedures intactas, script
idempotente — CV-1 e CV-2 do card) depende de acesso ao banco, que o agente não tem. Foi entregue ao testador
como passo a passo **M1** e volta com o mesmo ID se a rodada for reaberta.


### Parte 11 — Campos entregues além do card

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-35 | "Usa no módulo de esquadrias": as opções e o efeito nos campos da aba | Card (comentário do dev 21/12: "define o que aparece: Perfil, Acessório ou Vidro") + Card (ícone 1: "Item marcado como 'Não usa' continua normal no estoque") | o campo tem as opções de não usar, Perfil, Acessório e Vidro, e troca os campos mostrados conforme a escolha | "Usa no módulo de esquadrias" com "Não usa", "Perfil", "Acessório" e "Vidro"; cada escolha troca os campos: Não usa → nenhum; Perfil → Código, Linha, Peso, Kilo/Barra, Tamanho, Preço, Cor; Acessório → Código, Linha, Preço unitário, Cor; Vidro → Espessura, Preço por m² | P05, P06 + página | CONFORME |
| CEN-36 | Preço unitário do acessório e preço por m² do vidro | Card (comentário do dev 21/12) — além dos oito de RF-02 | existem na aba; como o card não os pede, a decisão sobre mantê-los é do testador (CONF) | existem `esq-valor-unitario` (Acessório) e `esq-valor-m2` (Vidro), além dos oito de RF-02 | página | ACEITO (CONF-02) |

### Transversal das telas novas

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-37 | Clicar duas vezes seguidas em "SALVAR" (grava) | Modelo (transversal T13) | grava uma vez só | dois cliques seguidos em "SALVAR" criaram **um** registro só na grid | página | CONFORME |
| CEN-38 | F5 no meio do formulário preenchido | Modelo (transversal T14) | nada gravado pela metade; a tela reabre coerente | F5 no meio do formulário preenchido: nada gravado (a grid seguiu com os mesmos três registros) e a tela reabriu na listagem, sem janela pela metade | página | CONFORME |
| CEN-39 | Fechar a janela no "×" com dados digitados na aba | Padrão ("Sair sem salvar não precisa da confirmação") | sai sem perguntar e sem gravar — não é falha | com dado digitado na aba, o "×" fecha sem perguntar e sem gravar — como manda a decisão do time | página | CONFORME |
| CEN-40 | Aviso de sucesso e de erro da tela | Modelo (transversal T10) | aviso da tela nova (toast), com texto que diz o que aconteceu | avisos em toast da tela nova, dizendo o que aconteceu: "Matéria-prima cadastrada com sucesso." e "Matéria-prima atualizada com sucesso." (`success`), "O preenchimento do campo “Descrição” é obrigatório." (`warning`) e "Existe uma Matéria-Prima vinculada à esta linha, verifique." (`error`) | P10, P11 + página | CONFORME |

## Evidências

<!-- Um bloco por estado ou ação, com os prints dele. Prints: PNN-homolog-<estado>.png; o padrão a seguir (outra tela
nova que já o segue), PNN-padrao-<estado>.png. O print da triagem (TNN-legado-…) é citado na triagem.md. Modelo:

### P04 — <estado ou ação: ex. salvar sem vendedor>

| Homolog |
|---|
| ![P04 homolog](prints/P04-homolog-salvar-sem-vendedor.png) |
-->

### P01 — Grid da Matéria-Prima na LOJA (fora do segmento)

| Homolog |
|---|
| ![P01 homolog — grid na LOJA, colunas e total iguais aos de antes da entrega](prints/P01-homolog-grid-loja-fora-do-segmento.png) |

### P02 — "Editar" na LOJA: janela sem nenhuma aba

| Homolog |
|---|
| ![P02 homolog — EDITAR MATÉRIA-PRIMA na LOJA, corpo linear, sem barra de abas](prints/P02-homolog-editar-loja-sem-abas.png) |

### P03 — Menu lateral vazio com a sessão na MN VARIEDADES

| Homolog |
|---|
| ![P03 homolog — menu lateral com "Nenhum item encontrado" na MN VARIEDADES](prints/P03-homolog-mn-variedades-menu-vazio.png) |

### P04 — Discriminante: as abas "DADOS" e "ESQUADRIAS"

| Homolog |
|---|
| ![P04 homolog — janela de edição com as abas DADOS e ESQUADRIAS, Esquadrias em último](prints/P04-homolog-editar-abas-dados-esquadrias.png) |

### P05 — Aba "ESQUADRIAS" com "Usa no módulo" = "Perfil"

| Homolog |
|---|
| ![P05 homolog — aba Esquadrias no tipo Perfil, com os sete campos e os ícones de ajuda à direita do rótulo](prints/P05-homolog-aba-esquadrias-perfil.png) |

### P06 — Aba "ESQUADRIAS" com "Usa no módulo" = "Vidro"

| Homolog |
|---|
| ![P06 homolog — aba Esquadrias no tipo Vidro, com Espessura e Preço por m²](prints/P06-homolog-aba-esquadrias-vidro.png) |

### P07 — Conversão "Equivale a R$ … por kg"

| Homolog |
|---|
| ![P07 homolog — auxiliar sob o Preço da barra mostrando "Equivale a R$ 10,00 por kg", contornado em vermelho](prints/P07-homolog-conversao-reais-por-kg.png) |

### P08 — "+ NOVO" na REPUBLICA INDUSTRIA DE ESQUADRIAS: abas no cadastro

| Homolog |
|---|
| ![P08 homolog — CADASTRAR MATÉRIA-PRIMA com as abas DADOS e ESQUADRIAS, na unidade do segmento](prints/P08-homolog-cadastrar-abas-republica.png) |

### P09 — Massa: tipo de matéria-prima "QA ESQUADRIAS 3042" criado na REPUBLICA

![P09 homolog — aviso "Tipo de materia prima cadastrado com sucesso." na tela Tipo de Matéria Prima](prints/P09-homolog-massa-tipo-materia-prima-criado.png)

### P10 — CEN-25: cadastro gravado sem tocar na aba "Esquadrias"

![P10 homolog — aviso "Matéria-prima cadastrada com sucesso." depois de salvar sem abrir a aba](prints/P10-homolog-salvar-sem-tocar-na-aba.png)

### P11 — CEN-05: a aba preenchida, antes de salvar

![P11 homolog — aba "ESQUADRIAS" com Perfil, QA-SU-001, QA LINHA 3042, peso 1,5, "Barra", tamanho 6, preço 90,00 e QA COR 3042](prints/P11-homolog-aba-preenchida-antes-de-salvar.png)

### P12 — CEN-20: "Visualizar" com os campos preenchidos e travados

![P12 homolog — "VISUALIZAR MATÉRIA-PRIMA" com a aba Esquadrias preenchida, tudo travado e só o botão FECHAR](prints/P12-homolog-visualizar-somente-leitura.png)

### P14 — CEN-31: exclusão do Banho em uso barrada

![P14 homolog — aviso "Existe uma matéria-prima vinculada a este banho, verifique." na tela Banho](prints/P14-homolog-excluir-banho-em-uso.png)

### P15 — CEN-19: fora do segmento, a janela abre sem nenhuma aba

![P15 homolog — "EDITAR MATÉRIA-PRIMA" da QA MP ESQUADRIAS 3042 com o segmento em GERAL, sem barra de abas](prints/P15-homolog-sem-segmento-aba-ausente.png)

### P16 — CEN-19: o dado intacto depois de tirar e recolocar o segmento

![P16 homolog — aba "ESQUADRIAS" com os mesmos oito valores depois do segmento voltar a ESQUADRIAS](prints/P16-homolog-dado-apos-tirar-e-recolocar-segmento.png)

### P17 — CEN-30: estoque criado para as matérias-primas do teste

![P17 homolog — Estoque > Estoque com as três matérias-primas QA e os saldos zerados](prints/P17-homolog-estoque-por-unidade.png)

### P18 — CEN-29: movimentação avulsa de entrada criada para o teste

![P18 homolog — aviso "A movimentação avulsa foi salva com sucesso!" na Movimentação Avulsa](prints/P18-homolog-movimentacao-avulsa.png)

### P19 — CEN-29: exclusão barrada pela movimentação

![P19 homolog — aviso "Existe um estoque vinculado a esta materia prima, verifique."](prints/P19-homolog-excluir-mp-com-movimentacao.png)

### P20 — CEN-28: exclusão da matéria-prima com dados na aba

![P20 homolog — aviso "Matéria-prima excluída com sucesso." depois de excluir a QA MP ESQUADRIAS 3042 B](prints/P20-homolog-excluir-mp-com-dados-na-aba.png)

## Histórico

- 2026-12-21 — validação aberta por Matheus Nascimento.
- 2026-12-21 — triagem NOVA (11 partes, nenhuma A CONFIRMAR); 40 cenários montados antes de abrir o navegador.
- 2026-12-21 — Playwright, homolog, `admin1`, 1920×1080 (conferido, `devicePixelRatio` 1). Sessão em **LOJA** (segmento GERAL) para a linha de base fora do segmento e em **MN VARIEDADES** (segmento ESQUADRIAS) para a aba. Nada gravado nesta leva: toda janela saiu pelo "FECHAR".
- 2026-12-21 — a MN VARIEDADES **já estava em ESQUADRIAS** ao abrir a rodada, ao contrário do que o 3041 r1 registrou (ele a devolveu a "GERAL"); provavelmente o dev a marcou para testar. Nenhuma gravação minha foi precisa para entrar no segmento.
- 2026-12-21 — **limitação de acesso:** com a sessão na MN VARIEDADES o menu lateral fica vazio ("Nenhum item encontrado", P03), defeito de configuração da unidade anterior ao card (3041 r1). A tela foi alcançada pela URL `/Estoque/MateriaPrima`, não pelo menu. A medição da aba vale; o que **não** se mediu nessa unidade é o caminho de menu até a tela.
- 2026-12-21 — atrito: o navegador do Playwright ficou preso por um Chrome da sessão do card 3041, já encerrada, e o `browser_close` não o solta (o lock não é da conexão). Custou a abertura da rodada; resolvido quando aquela sessão fechou o navegador.
- 2026-12-21 — previsão errada: eu esperava que "peso" e "tamanho da barra" tivessem máscara de decimais como a de moeda ("600" → "6,00"). São campos livres, que aceitam vírgula mas não mascaram: "600" fica "600". A primeira leitura da conversão ("R$ 0,01 por kg") parecia errada e estava certa — a premissa é que estava errada. Refeito com "1,5" e "6", a conversão deu "R$ 10,00 por kg", exata.
- 2026-12-21 — Playwright, homolog, **`admin44`** (ADM_PROD_44), unidade **REPUBLICA INDUSTRIA DE ESQUADRIAS** (id 149), 1920×1080, a pedido do testador. Menu completo: a tela abre **pelo menu**, o que faltou com o `admin1`. Nada gravado nesta leva (o "SALVAR" do cadastro vazio foi testado com o envio bloqueado, C35, e nenhuma requisição não-GET saiu).
- 2026-12-21 — a REPUBLICA **já estava no segmento ESQUADRIAS** ao abrir a tela da unidade, então não foi preciso alterar o segmento, como o testador tinha autorizado. Saí da modal pelo "CANCELAR".
- 2026-12-21 — **bloqueio de massa:** a REPUBLICA não tem nenhum "Tipo de Matéria-Prima" (Total: 0), nenhuma "Linha" e nenhum "Banho" (os dois combos da aba ficaram só com "Selecione" depois de 15 s de espera). Sem Tipo não se cria matéria-prima, porque ele é obrigatório — os cenários que gravam ficaram parados aí.
- 2026-12-21 — atrito: os cenários do modelo `cadastro.md` C02/C03 (salvar tudo vazio, cada obrigatório sozinho) não entraram na montagem e só apareceram ao tentar criar a massa; entraram depois como CEN-41. A montagem começou pelos critérios do card e pela aba, e o cadastro em si ficou coberto só pela não regressão.
- 2026-12-21 — a mensagem de obrigatório chama o campo de **"Descrição"**, enquanto o formulário o rotula **"Nome"** (a grid e o filtro também usam "Descrição"). A divergência é anterior a este card (a aba "Dados" não foi alterada) — candidata a achado conhecido, a decidir com o testador.
- 2026-12-21 — previsão errada, e **leitura minha corrigida**: o esperado do CEN-12 supunha que o "Método de preço" mexeria em "Preço da barra". Não mexe nesse campo, mas mexe na tela: com "Kilo" aparece o auxiliar "Equivale a R$ … por kg" e com "Barra" ele some. Eu tinha escrito no CONF-01 que o auxiliar "também continua aparecendo" com "Barra" — sem ter medido esse ponto. Remedido, o CONF-01 foi RETIRADO e o CEN-12 ficou CONFORME. Lição: afirmação lateral dentro de um item também precisa de medição própria.
- 2026-12-21 — **massa criada na REPUBLICA**, com o OK do testador, só para esta rodada: tipo de matéria-prima "QA ESQUADRIAS 3042" ("Tipo de materia prima cadastrado com sucesso.", P09), linha "QA LINHA 3042" ("Linha salva com sucesso.") e banho "QA COR 3042", custo 10% ("Banho salvo com sucesso."). A limpar no encerramento, junto das matérias-primas "QA MP ESQUADRIAS 3042", "QA MP ESQUADRIAS 3042 B" e "QA MP DUPLO MINÚSCULO".
- 2026-12-21 — **fora do escopo, avisado ao testador:** o cadastro de **Linha** (Comercial > Desenv. de Produtos > Linha) já tem a aba "ESQUADRIAS" na homolog, com `esq-perfil-contramarco`, `esq-desconto-largura`, `esq-desconto-altura`, `esq-acrescimo-arremate`, rádios de margem e `esq-margem-lucro` — isso é a Task 3 (#3043), que no Azure está como *Active*. Não foi testado nesta rodada.
- 2026-12-21 — suspeita descartada por medição: o "Código" da aba grava em maiúsculas, o que parecia defeito. Medido o CSS, o campo antigo "Nome" (aba Dados, `form-nome`) e o "Código" novo (`esq-codigo`) têm os dois `text-transform: uppercase` e os dois gravam em maiúsculas: a aba nova segue a convenção que a tela já tinha. Não é achado.
- 2026-12-21 — leva dos cenários que gravam, com o OK do testador, toda na REPUBLICA e só em registros `QA`: CEN-05, CEN-10, CEN-11, CEN-19, CEN-20, CEN-25, CEN-26, CEN-27, CEN-31, CEN-37, CEN-38, CEN-39 e CEN-40 — todos CONFORME.
- 2026-12-21 — CEN-31: a exclusão da "Linha" e do "Banho" em uso é barrada com mensagem **específica**, não genérica; o pendente que o dev declarou no card não se confirmou. Sobrou só a crase da mensagem da Linha, em OBS-01.
- 2026-12-21 — CEN-19 (RN-03) medido inteiro: tirei o segmento da REPUBLICA (ESQUADRIAS → GERAL), a aba sumiu **sem relogar**, salvei a matéria-prima sem mexer em nada, devolvi o segmento a ESQUADRIAS e os oito valores estavam lá, idênticos. A unidade ficou como estava antes da rodada.
- 2026-12-21 — atrito: a medição do CEN-01 foi gravada por engano na **linha de exemplo** do comentário-modelo da seção Cenários (que usa os IDs reais CEN-01, CEN-02 e CEN-03), e a linha verdadeira do CEN-01 ficou vazia; só apareceu na conferência. O exemplo do modelo deveria usar IDs impossíveis (CEN-NN) para não colidir com os reais.
- 2026-12-21 — CEN-29: para ter movimentação, criei uma **movimentação avulsa de entrada de 5** na "QA MP DUPLO MINÚSCULO" (Estoque > Movimentação > Movimentação Avulsa, tipo "MOVIMENTAÇÃO AVULSA", local "Principal"). Consequência a avisar ao testador: **essa matéria-prima não pode mais ser excluída**, então o registro `QA` fica na homolog depois da rodada.
- 2026-12-21 — CEN-28/CEN-29: as duas travas de exclusão fazem o que o dev declarou. A parte "sem deixar registro pela metade" do CEN-28 não se vê pela tela; um indicador indireto fica para a limpeza — excluída a última matéria-prima que usa a "QA LINHA 3042", a trava da Linha tem de deixar de barrar.
- 2026-12-21 — **limpeza da massa QA**, com o OK do testador: excluídas as matérias-primas "QA MP ESQUADRIAS 3042 B" e "QA MP ESQUADRIAS 3042", a linha "QA LINHA 3042" ("A linha foi excluída com sucesso.") e o banho "QA COR 3042" ("O banho foi excluído com sucesso.").
- 2026-12-21 — **fica na homolog, avisado ao testador:** a matéria-prima "QA MP DUPLO MINÚSCULO" e o tipo "QA ESQUADRIAS 3042". A movimentação do CEN-29 a prende: estornei a entrada (saída de 5, saldo de volta a 0) e a exclusão continua barrada com "Existe um estoque vinculado a esta materia prima, verifique." — a trava é pelo histórico de movimentação, não pelo saldo. Deixei a matéria-prima **inativa** ("Inativo" na grid) para não poluir; o tipo não sai enquanto ela existir ("Existe uma materia prima vinculada à este tipo de materia prima, verifique.").
- 2026-12-21 — responsividade conferida pela `qa-responsividade` na mesma pasta: CONFORME, 15 de 15 itens (`responsividade.md`).
- 2026-12-21 — CONF-02 decidida pelo testador: ACEITO — só este card. O CEN-36 ficou ACEITO (CONF-02).
- 2026-12-21 — por decisão do testador, CEN-33 e CEN-34 saíram do escopo desta rodada (banco e POST forjado); os passos a passo M1 e M2 ficaram entregues e os dois cenários voltam com o mesmo ID num reteste.
- 2026-12-21 — rodada encerrada: CONFORME (0 falhas, 39 de 39 cenários) + responsividade CONFORME (15 de 15).
- 2026-12-21 — comentário de resultado publicado no card 3042 pelo MCP do Azure: **APROVADO**, id **3410179**. O PDF `card-3042-20261221-R1.pdf` fica para o testador anexar.
- 2026-12-21 — candidatos gravados com o OK do testador: **CAND-004** (NAVEGADOR — Chrome preso por outra sessão) e **CAND-005** (MODELO — IDs reais na tabela de exemplo). O atrito dos cenários C02/C03 do modelo `cadastro.md`, que só entraram como CEN-41 depois de a massa travar, não passou no filtro: fica só aqui.

