# Achados conhecidos — defeitos fora da funcionalidade do card

Defeito que aparece durante a validação de uma funcionalidade nova, mas **não é dela**: já existia em outra tela, ou
é da plataforma. Cada card é tratado isoladamente — o achado não entra no relatório do card nem no retorno ao dev
dele. Fica aqui, com o OK do testador, até alguém levá-lo ao gestor como card próprio.

Antes de cada validação, leia as entradas da área do card: se uma reaparecer, registre a nova ocorrência na entrada —
não é falha nova do card.

## Como registrar

```
### AC-NN — <o defeito, em poucas palavras>

- **Situação:** ABERTO | VIROU CARD <número> | CORRIGIDO (visto em <card rN>, <data>)
- **Onde:** <tela → caminho>
- **Como reproduzir:** <passos, com o registro>
- **Observado:** <o que acontece>
- **Esperado:** <o que deveria, e de onde vem>
- **Por que não é do card:** <ex.: acontece também sem a funcionalidade; tela que o card não toca>
- **Ocorrências:** <card rN, data, testador — e as seguintes>
- **Prints:** <caminho do print na pasta da validação onde foi visto>
```

Numere `AC-01`, `AC-02`… em sequência; não renumere nem apague (o resolvido muda a Situação).

## Índice

| AC | Área | Defeito | Situação |
|---|---|---|---|
| AC-01 | PCP / Comercial / Estoque — combos de etapa | Relatório de Ficha Técnica, Produto de Terceiro e a aba "Etapas" da Referência listam as etapas de toda a base, sem filtrar o grupo econômico | ABERTO |
| AC-02 | Faturamento — DANFE da NF-e | O quadro "INFORMAÇÕES COMPLEMENTARES" corta o texto no fim ("… / FONTE"), enquanto o XML traz o `infCpl` inteiro ("… / FONTE IBPT.") | ABERTO |

## Entradas

### AC-01 — combos de etapa que não filtram o grupo econômico

- **Situação:** ABERTO
- **Onde:** Comercial > Desenv. de Produtos > Relatório de Ficha Técnica → filtro "Etapa" (`ddlEtapa`); e
  Estoque > Cadastros > Produto de Terceiro → "+ Novo" → aba "Dados Adicionais" → combo "Utilizado Etapa"
  (`form-etapa`); e Comercial > Desenv. de Produtos > Referência → "Editar" → aba "Etapas" → a lista
  "ETAPAS DA REFERÊNCIA" (`form-etapas`)
- **Como reproduzir:** logar com `admin44` (unidade REPUBLICA INDUSTRIA DE ESQUADRIAS, grupo próprio) → abrir
  PCP > Produção > Etapa → "Buscar" sem filtro: a grid traz **"Total: 1 registro(s)"** (só "CORTE", id 252) →
  abrir Comercial > Desenv. de Produtos > Relatório de Ficha Técnica → abrir o combo "Etapa": vêm **173 opções**,
  entre elas quatro chamadas "CORTE" (ids 252, 209, 167 e 84) e nomes de outros ramos ("1 REMANCHE",
  "10 REMANCHES", "COLAGEM DE STRASS") → o mesmo em Produto de Terceiro, aba "Dados Adicionais", "Utilizado Etapa"
- **Observado:** os dois combos oferecem as etapas de **todos os grupos econômicos** da base. O usuário da
  REPUBLICA, que tem uma etapa só, pode escolher no relatório e no cadastro de produto de terceiro etapas que não
  são do grupo dele. Na aba "Etapas" da Referência o efeito é pior: a etapa escolhida ali vira passo de execução
  da ficha técnica, então uma etapa de outro grupo entra na produção do item.

  **O contraste está medido** (card 3045 r2, 2026-12-27): a **grid** de Etapa filtra certo — vista do grupo
  MN VARIEDADES (`admin1`), traz "Total: 147 registro(s)" e nenhuma "QA ETAPA 3045", que são do grupo da
  REPUBLICA; vista da REPUBLICA (`admin44`), traz 4. Os **combos**, na mesma base, trazem 175 ou 176 opções, com
  as etapas dos dois grupos e quatro "CORTE". O defeito está nos métodos de combo, não na listagem.
- **Esperado:** só as etapas do grupo econômico da unidade ativa, como faz o combo "Etapa final" da aba PCP dos
  Parâmetros - Unidade de Negócio, que na mesma sessão trouxe apenas "-- Selecione --" e "CORTE".
- **Por que não é do card:** o card 3045 proíbe explicitamente mexer nos combos de etapa — "Não alterar nenhum
  combo de etapa" (item 4 do "O que fazer") e "`IEtapaRepository` e a implementação — **não alterar nenhum método
  de combo**" (RN-08) —, e o cenário CT-27 existe justamente para provar que eles **não** mudaram. O desvio é
  anterior à entrega e o card não o toca. É o mesmo tipo de falha que o dev registrou no card 3043 (item 6: "a
  tela Linha carrega, atualiza e exclui a linha só pelo id, sem conferir o grupo econômico").
- **Ocorrências:** card 3045 r1, 2026-12-24, Matheus Nascimento (CEN-36 e CEN-37); e o **dev Rodrigo Diniz**, no
  comentário de entrega do card 3045 (id 3415878, 2026-12-24), chegou ao mesmo achado por conta própria: "no
  Produto de Terceiro, o combo 'Utilizado Etapa' lista etapas de todos os grupos econômicos, não só as do grupo
  logado (a CORTE aparece 4 vezes). É anterior a esta entrega. Vale um card próprio?" — a pergunta dele sobre
  abrir um card próprio está com o testador. **Terceira tela, card 3045 r2, 2026-12-27, Matheus Nascimento**
  (CEN-33): a aba "Etapas" da Referência, com 175 opções e quatro "CORTE" — as três etapas QA do grupo da
  REPUBLICA aparecem ali como quaisquer outras. **Card 3045 r3, 2026-12-28, Matheus Nascimento** (CEN-36, CEN-37
  e CEN-33): o defeito **segue aberto** nas três telas depois do ajuste do dev — Referência aba "Etapas" com 176
  opções, Produto de Terceiro e Relatório de Ficha Técnica com 177, e quatro "CORTE" em cada uma; a grid de Etapa
  da REPUBLICA continua com 4 registros. A entrega da r3 (limite de espera de 30 s) não toca os combos, como o
  card manda. A pergunta do dev sobre abrir um card próprio continua com o testador.
- **Prints:** `validacoes/3045-aba-esquadrias-na-etapa/r1-2026-12-24-matheus-nascimento/prints/P03-homolog-grid-etapa-sem-colunas-novas.png`
  (a grid da REPUBLICA com 1 registro) e `P07-homolog-combo-etapa-final-parametros.png` (o combo que filtra certo,
  para contraste)

### AC-02 — DANFE corta o texto das informações complementares

- **Situação:** ABERTO
- **Onde:** Faturamento → NF-e → DANFE → quadro "DADOS ADICIONAIS" → "INFORMAÇÕES COMPLEMENTARES"
- **Como reproduzir:** emitir e transmitir uma NF-e da FRAN PLUS (Simples Nacional) com o CFOP 5101 "VENDA DE
  PRODUÇÃO" → abrir o DANFE → ler o fim do texto das informações complementares e comparar com o `infCpl` do XML
- **Observado:** o DANFE para em "TOTAL APROXIMADO DE TRIBUTOS FEDERAIS, ESTADUAIS E MUNICIPAIS: R$ 44,98 / FONTE"
  (NF-e 22.176) e "… R$ 56,48 / FONTE" (NF-e 22.175); o XML das duas termina em "/ FONTE IBPT.". A última linha
  do texto não sai no DANFE.
- **Esperado:** o DANFE imprime o `infCpl` inteiro, como está no XML.
- **Por que não é do card:** acontece igual na nota **sem** reforma (22.176, CFOP desmarcado), e o texto cortado é
  o do Simples Nacional e do IBPT, que o card 2674 não toca. Decisão do testador, 2026-12-30.
- **Ocorrências:** card 2674 r2, 2026-12-29 e 2026-12-30, Matheus Nascimento (NF-e 22.175 e 22.176, homolog)
- **Prints:** `validacoes/2674-aba-ibs-cbs-is-na-configuracao-de-impostos/r2-2026-12-27-matheus-nascimento/prints/P53-homolog-danfe-nf22175-cfop5101-com-reforma.png`
  e `P55-homolog-danfe-nf22176-cfop5101-sem-reforma.png`; XMLs em `anexos-testador/` da mesma pasta
