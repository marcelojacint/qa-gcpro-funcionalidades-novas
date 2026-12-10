# Funcionalidade nova — card {{card}} · {{funcionalidade}}

| Campo | Valor |
|---|---|
| Card | {{card}} |
| Funcionalidade | {{funcionalidade}} |
| Tela | {{tela}} |
| Correlação com a legado | {{correlacao}} |
| Testador | {{testador}} |
| Data | {{data}} |
| Rodada | {{rodada}} |
| Homolog | {{homolog}} |
| Legado | {{legado}} |
| Status | EM ANDAMENTO |
| Resultado | A PREENCHER |

## Resumo

**Resultado:** A PREENCHER

**Contagem:** A PREENCHER

<!-- No encerramento: o resultado em uma frase (a entrega faz ou não o que o card pediu, no padrão das telas novas
e, nas partes com par, como a legado), a linha de contagem exatamente como o conferir_relatorio.py imprime e uma
lista com:
- uma linha por falha, da mais grave para a mais leve: "- FAL-01 (ALTA) — título";
- uma linha por divergência da legado: "- DIV-01 (MÉDIA) — título";
- uma linha por item a confirmar pendente: "- Pendente de decisão: CONF-01 — título";
- os PAD: "- Padrão do card 2078, cobrado neste card: PAD-01 — título";
- o que ficou sem verificar, com o motivo: "- Não verificados: CEN-07, CEN-09 (sem pedido faturado na base)";
- a correlação que ficou em aberto: "- Correlação com a legado não confirmada: <parte> (CEN-NN) — testada só pelo card";
- a correlação que mudou durante a validação: "- Triagem corrigida: <parte>, SEM PAR → PARECIDA NA LEGADO";
- no reteste, as corrigidas: "- Corrigidas da rodada anterior: r1 FAL-02, r1 DIV-01";
- por último, a responsividade: "- Responsividade: <RESULTADO> — <contagem do conferir_responsividade.py>". -->

## Falhas

<!-- A entrega não faz o que o card (ou um padrão já decidido pelo time) diz que deve fazer. Uma seção por falha, da
mais grave para a mais leve. Falha precisa de fonte: sem critério do card nem padrão decidido que diga o esperado,
é CONF. Diferença em relação à legado, numa parte com par, é DIV (seção abaixo), não FAL. Modelo:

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

## Divergências

<!-- Só nas partes que a triagem deu como MESMA ou PARECIDA NA LEGADO: a homolog sem algo que a legado tem ou faz,
ou (PARECIDA) com outro resultado para o mesmo registro. Mesmo formato da qa-paridade-legado (qa-gcpro). Modelo:

### DIV-NN — <o quê e onde>

- **Severidade:** ALTA | MÉDIA | BAIXA
- **Tipo:** AUSENTE | DIFERENTE | EXTRA
- **Cenário:** CEN-NN
- **Onde:** <elemento e área da tela> (evidência P02)
- **Como reproduzir:** <caminho e passos, iguais nas duas telas, com o registro usado>
- **Legado (padrão esperado):** <o que a legado tem/faz, com os textos literais entre aspas>
- **Homolog (observado):** <o que a homolog tem/faz>
- **Outras ocorrências na tela:** <todo lugar com o mesmo desvio, ou "nenhuma">
- **Para considerar corrigido:** <critério verificável>

| Legado | Homolog |
|---|---|
| ![P02 legado](prints/P02-legado-estado.png) | ![P02 homolog](prints/P02-homolog-estado.png) |
-->

<!-- Apague a frase abaixo ao registrar a primeira divergência. -->
Nenhuma divergência registrada.

## A confirmar

<!-- O que o card não diz e pode ter mais de um jeito certo, o que pode ser intencional (a homolog faz diferente
da legado e pode ser melhoria) e o que o card e a legado dizem de jeitos opostos. Quem decide é o testador (que
pode perguntar ao dev ou ao gestor). Modelo:

### CONF-NN — <a questão>

- **Cenário:** CEN-NN
- **Onde:** <tela → área → elemento> (evidência P05)
- **Esperado:** <o que se esperava e de onde — ou "o card não diz">
- **Homolog:** <o que a homolog faz>
- **Por que pode ser intencional:** <opcional>
- **Pergunta:** <pergunta objetiva; quando a homolog acrescenta ou troca algo da legado, "é melhoria?">
- **Aguardando:** <opcional: de quem depende a resposta>
- **Melhoria:** <só se o testador disse que é melhoria: sim — quem decidiu, data>
- **Decisão:** PENDENTE | ACEITO — só este card | ACEITO — todas as funcionalidades | VIROU FAL-NN | VIROU DIV-NN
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
{{secao_rodada_anterior}}
## Cenários

<!-- Os cenários nascem da triagem (triagem.md): os critérios do card, as partes com par na legado e os modelos de
teste (modelos-de-teste/). Uma tabela por parte da funcionalidade (### <parte>), a primeira sempre a do
discriminante. Uma linha por cenário; o ID (CEN-NN) não muda entre rodadas.

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-01 | (exemplo) Menu "Comercial > Pedido > Aprovação" aparece | Card (crit. 1) | item "Aprovação" no menu | — | | NÃO VERIFICADO |
| CEN-02 | (exemplo) "SALVAR" sem "Vendedor" (grava) | Card (crit. 3) | barra com "Informe o vendedor." | salvou sem aviso | P04 | FALHA (FAL-01) |
| CEN-03 | (exemplo) Data de emissão na grid | Legado (Pedido) | dd/mm/aaaa | dd/mm/aaaa | P02 | CONFORME |

Fonte: Card (crit. N) · Card (descrição) · Legado (<tela>) · Padrão (<decisão>) · Modelo (<arquivo>) · Testador ·
Sem fonte. O Esperado é escrito ANTES de executar, um desfecho só, com o texto literal da tela; sem fonte, é a
hipótese, marcada "(hipótese)" — e o que a contrariar vira CONF, não falha.
Cenário que grava leva "(grava)" no texto.
Status: CONFORME · FALHA (FAL-NN) · DIVERGENTE (DIV-NN) · A CONFIRMAR (CONF-NN) · ACEITO (CONF-NN) ·
PADRONIZAÇÃO (PAD-NN) · NÃO VERIFICADO (motivo na coluna Homolog).
Barra vertical dentro do texto de uma célula se escreve "\|". -->
{{cenarios}}
## Evidências

<!-- Um bloco por estado ou ação, com os prints dele. Prints: PNN-homolog-<estado>.png; numa parte com par na
legado, o par PNN-legado-<estado>.png; o padrão a seguir (outra tela nova), PNN-padrao-<estado>.png. Modelo:

### P04 — <estado ou ação: ex. salvar sem vendedor>

| Homolog |
|---|
| ![P04 homolog](prints/P04-homolog-salvar-sem-vendedor.png) |
-->

## Histórico

- {{data}} — validação aberta por {{testador}}.
