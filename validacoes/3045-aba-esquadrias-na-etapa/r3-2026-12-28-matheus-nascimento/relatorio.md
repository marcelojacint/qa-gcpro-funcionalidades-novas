# Funcionalidade nova — card 3045 · aba Esquadrias na Etapa

| Campo | Valor |
|---|---|
| Card | 3045 |
| Funcionalidade | aba Esquadrias na Etapa |
| Tela | PCP > Produção > Etapa |
| Correlação com a legado | NOVA |
| Testador | Matheus Nascimento |
| Data | 2026-12-28 |
| Rodada | r3 (anterior: `validacoes/3045-aba-esquadrias-na-etapa/r2-2026-12-27-matheus-nascimento`) |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | CONFORME |

## Resumo

**Resultado:** CONFORME — a entrega faz o que o card pede, a falha que estava aberta desde a r1 foi corrigida e
o CV-1 fechou inteiro, com a conferência no banco.

**Contagem:** 0 falhas (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 itens a confirmar pendentes · 67 de 67 cenários verificados

- Nenhuma falha.
- Nenhum item a confirmar.
- Nenhum item de padronização.
- Nenhuma observação.
- Corrigidos da rodada anterior: **r2 FAL-02** — o "Salvar" sem resposta com o botão travado. A tela ganhou limite
  de espera de 30 s, com o aviso literal, o botão devolvido, a janela aberta, um pedido só e o clique seguinte
  gravando.
- Fechados nesta rodada, depois de três rodadas sem medir: **CEN-52** (estrutura da tabela), **CEN-68** (os vazios
  gravados como `NULL`) e **CEN-69** (idempotência do script) — com isso o **CV-1 do card está inteiro**.
- Nada ficou sem verificar. **CEN-50** e **CEN-53** saíram do escopo desta rodada por decisão do testador
  (2026-12-28), por limitação do ambiente e não da entrega — detalhe e o que seria preciso para medi-los na seção
  "Fora do escopo desta rodada".
- Responsividade: CONFORME — 0 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 ajuste(s) visual(is) · 21 de 21 itens verificados

## Falhas

<!-- A entrega não faz o que o card (ou um padrão já decidido pelo time) diz que deve fazer. Falha precisa de
fonte: sem critério do card nem padrão decidido que diga o esperado, é CONF. Aqui não há comparação com a legado:
o esperado nunca vem dela. -->

Nenhuma falha nesta rodada.

## A confirmar

Nenhum item a confirmar nesta rodada.

## Padronização

Nenhum item de padronização nesta rodada.

## Observações

Nenhuma observação nesta rodada.

## Fora do escopo desta rodada

Decisão do testador (Matheus Nascimento, 2026-12-28), no encerramento da r3: dois cenários saem do escopo desta
rodada, por limitação do ambiente e não da entrega. Nenhum dos dois depende de ajuste do dev. Ficam registrados
aqui, com o que seria preciso para medi-los, caso o time queira retomá-los.

| Cenário | Por que sai | O que seria preciso para medir |
|---|---|---|
| **CEN-50** — Excluir etapa vinculada a passo de execução (Card, CV-6 e CT-29) | A trava é **inalcançável por desenho**, o que está medido: o combo de etapa do passo (`pe-etapa`, em Referência → "Ficha Técnica" → "Passos de execução") só oferece as etapas já vinculadas à referência pela aba "Etapas", de modo que toda etapa com passo tem também referência — e a trava da referência, essa sim conferida, dispara primeiro. A trava existe no código; não há caminho de usuário que a exerça | Um caminho que vincule um passo de execução sem passar pela aba "Etapas" da referência, ou a confirmação do dev de que a trava é redundante por desenho — nesse caso o cenário deixa de existir |
| **CEN-53** — A mesma etapa vista de outra unidade do mesmo grupo econômico (Card, item 6) | Não há massa na base: o grupo da REPUBLICA tem **uma unidade só** ("Total: 1 registro(s)" em Administração > Unidade de Negócio com o `admin44`), e o `admin1` fica em outro grupo (MN VARIEDADES, 4 unidades, nenhuma com o segmento ESQUADRIAS). Sem massa desde a r1. O lado oposto **está medido**: vista do grupo MN VARIEDADES, a grid de Etapa traz 147 etapas e nenhuma "QA ETAPA 3045", ou seja, a listagem respeita o grupo econômico | Uma segunda unidade de negócio no grupo da REPUBLICA, com o segmento ESQUADRIAS, para abrir a mesma etapa pelas duas |

## Rodada anterior

Reteste de [`r2-2026-12-27-matheus-nascimento`](../r2-2026-12-27-matheus-nascimento/relatorio.md). Cada falha de lá é conferida nesta rodada.

| Item anterior | Situação nesta rodada | Evidência |
|---|---|---|
| r2 FAL-02 — um salvamento da aba ficou sem resposta, com o botão travado (persiste da r1) (MÉDIA) | CORRIGIDA — a tela ganhou limite de espera de 30 s: passado ele, sai o aviso "O sistema não respondeu em 30 segundos. Feche a janela, clique em Buscar e confira se a etapa foi gravada antes de salvar de novo.", o " Salvar" volta a funcionar e a janela continua aberta. Medido aos 30,04 s na edição e aos 30,07 s no cadastro; um pedido só, sem reenvio; e, liberado o servidor, o clique seguinte gravou em 1,68 s | P02, P03, P04 |

## Cenários

<!-- Os cenários nascem da triagem (triagem.md): os critérios do card, os padrões das telas novas e os modelos de
teste (modelos-de-teste/) — nenhum compara com a legado. Uma tabela por parte da funcionalidade (### <parte>), a
primeira sempre a do discriminante. O ID (CEN-NN) não muda entre rodadas. O Esperado é escrito ANTES de executar.
Barra vertical dentro do texto de uma célula se escreve "\|". -->

### Discriminante

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-01 | Barra de abas na janela de Etapa, com "Esquadrias" em último, na unidade do segmento ESQUADRIAS | Card (CV-2) | janela "Editar Etapa" com a barra de abas "Dados" \| "Esquadrias", "Esquadrias" por último | janela "EDITAR ETAPA" com "DADOS \| ESQUADRIAS", "ESQUADRIAS" em último | P01 | CONFORME | CONFORME |

### A aba e o conteúdo do bloco

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-02 | Os três campos de RF-05 na aba "Esquadrias" | Card (RF-05) | "Ordem no acompanhamento", "Peso no acompanhamento (%)" e a caixa "Marcada na obra" | os três, com esses rótulos literais (`esq-ordem`, `esq-peso`, `esq-marcada-obra`) | P01 + página | CONFORME | CONFORME |
| CEN-03 | Texto de abertura do bloco, verbatim | Card (CV-8) | "Preencha quando esta etapa tiver de aparecer no painel de andamento da gerência. Etapa sem peso não entra no painel." | idêntico, caractere a caractere | P01 + página | CONFORME | CONFORME |
| CEN-04 | Os dois ícones de ajuda, à direita do rótulo, com o `title` verbatim | Card (CV-8) | `<i class="fas fa-circle-info">` com `uk-tooltip` à direita dos rótulos "Peso no acompanhamento (%)" e "Marcada na obra", com os dois textos do card no `title` | os dois, com `class="fas fa-circle-info"` e `uk-tooltip`, e os dois `title` idênticos aos do card | P01 + página | CONFORME | CONFORME |
| CEN-05 | Nenhum ícone de ajuda em "Ordem no acompanhamento" nem nos campos da aba "Dados" | Card (CV-8: "Dois campos do bloco levam ícone de ajuda") | só os dois ícones acima em toda a janela | 2 ícones na janela inteira (as duas abas juntas); nenhum em "Ordem" nem nos 5 campos da aba "Dados" | página | CONFORME | CONFORME |
| CEN-06 | A frase cinza abaixo da caixa troca com o estado de "Marcada na obra" | Card ("a frase cinza abaixo da caixa, que troca com o estado, continua onde está") | marcada: fala da tela de Acompanhamento; desmarcada: fala da Baixa da Ficha de Produção | marcada: "Vai ser marcada à mão na tela de Acompanhamento."; desmarcada: "Vai ser marcada pela Baixa da Ficha de Produção." | P01, P09 + página | CONFORME | CONFORME |
| CEN-07 | A aba "Esquadrias" também no "+ Novo" | Card (CT-24: "abrir cadastro e edição de etapa") | janela "Adicionar Etapa" com a mesma barra de abas e a aba "Esquadrias" em último | janela "ADICIONAR ETAPA" com "DADOS \| ESQUADRIAS", "ESQUADRIAS" em último | P03 | CONFORME | CONFORME |
| CEN-08 | O ícone não muda a altura do campo nem desalinha o rótulo, em 1920×1080 | Card ("não pode mudar a altura do campo nem desalinhar o rótulo") | rótulo e campo alinhados com os da coluna ao lado, sem texto quebrado no meio da palavra | "Ordem no acompanhamento" e "Peso no acompanhamento (%) ⓘ" na mesma linha de base, campos da mesma altura | P01 | CONFORME | CONFORME |

### Gravar, reler e campos opcionais

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-09 | Preencher ordem, peso e marcar a caixa; "Salvar"; reabrir (grava) | Card (CT-23) | aviso de sucesso e, ao reabrir, os três valores relidos iguais aos digitados | "A etapa foi editada com sucesso."; ao reabrir, ordem 5, peso 25,00 e a caixa marcada — iguais | P05 | CONFORME | CONFORME |
| CEN-10 | A caixa desmarcada grava e relê como desmarcada (grava) | Card (CT-23, par espelho) | ao reabrir, "Marcada na obra" continua desmarcada | releu desmarcada, com a frase cinza da Baixa da Ficha de Produção | página | CONFORME | CONFORME |
| CEN-11 | Apagar ordem e peso de uma etapa preenchida e salvar (grava) | Modelo (cadastro C10) | grava vazio e relê vazio, sem mensagem de obrigatório | gravou e releu os dois vazios; nenhuma mensagem de obrigatório | página | CONFORME | CONFORME |
| CEN-12 | Cadastrar etapa nova sem tocar na aba "Esquadrias" (grava) | Card (CV-5, RN-05) | grava normalmente, sem mensagem de obrigatório da aba | "A etapa foi cadastrada com sucesso.", sem mensagem da aba | P04 | CONFORME | CONFORME |
| CEN-13 | Editar etapa e salvar sem tocar na aba (grava) | Card (CV-5) | grava e os valores da aba continuam os de antes | mudada só a "Descrição" na aba "DADOS": ordem 2, peso vazio e a caixa marcada continuaram os de antes | página | CONFORME | CONFORME |
| CEN-14 | Editar, mudar um campo da aba e sair pelo "Fechar" / "×" | Modelo (cadastro C13) + Padrão (sair sem salvar) | sai sem perguntar e nada é gravado | saiu sem perguntar; reabrindo, ordem e peso vazios (o digitado "123" e "50" não foi gravado) | página | CONFORME | CONFORME |
| CEN-15 | Duplo clique em " Salvar" (grava) | Modelo (transversal T13) | grava uma vez só, sem criar etapa duplicada | 1 `POST /PCP/Etapa/Inserir` e 1 linha na grid | página | CONFORME | CONFORME |
| CEN-16 | Ordem e peso na grid de Etapa | Card (`_Grid.cshtml`, "só se as colunas forem exibidas") | ou as colunas não aparecem, ou aparecem só dentro do segmento | não aparecem: ETAPA, POSTO, CUSTO, DESCRIÇÃO, SITUAÇÃO, AÇÕES — dentro e fora do segmento | página | CONFORME | CONFORME |
| CEN-62 | Coluna "Custo" da grid de Etapa numa linha só | Dev (comentário 3415878: "A coluna Custo do grid quebrava \"R$\" e o valor em duas linhas. Agora fica numa linha só.") + Padrão (decisão do time: moeda numa linha) | "R$ 150,00" inteiro na mesma linha, em todas as linhas da grid | uma linha em todas as 5 linhas da grid, célula de 45 px | página | CONFORME | CONFORME |
| CEN-61 | A tela responde o "Salvar" da aba (grava) | Modelo (sem erro do sistema; o usuário sabe se gravou) | toast de sucesso ou mensagem de erro, sempre | respondeu nas 24 gravações desta rodada; e o caminho sem resposta agora tem limite (CEN-64 a CEN-67) | P02, P03 | FALHA (r2 FAL-02) | CONFORME |

### Limite de espera do "Salvar" (ajuste da r3)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-64 | O servidor não responde: o "Salvar" da **edição** devolve o controle ao usuário | Dev (comentário 3420541: "Se o sistema não responder em 30 segundos, o SALVAR volta a funcionar e aparece o aviso") + Modelo (o usuário nunca fica sem saber se gravou) | aos 30 s, o aviso "O sistema não respondeu em 30 segundos. Feche a janela, clique em Buscar e confira se a etapa foi gravada antes de salvar de novo.", o " Salvar" habilitado de novo e a janela ainda aberta | aos **30,04 s** o aviso saiu, com esse texto literal, tipo `warning`; o botão voltou a `disabled=false`; a janela continuou aberta. Antes disso, aos 1,5 s, o botão estava travado e não havia aviso | P02 | — | CONFORME |
| CEN-65 | O mesmo no **cadastro** ("+ Novo") | Dev (comentário 3420541: "Vale para o cadastro e para a edição da Etapa") | o mesmo aviso, o mesmo desbloqueio e a janela "Adicionar Etapa" ainda aberta com o que foi digitado | aos **30,07 s**, o mesmo aviso literal; botão liberado; "ADICIONAR ETAPA" aberta com "QA ETAPA 3045 TIMEOUT" ainda no campo | P03 | — | CONFORME |
| CEN-66 | O limite não reenvia o pedido | Dev (comentário 3420541: "o servidor recebeu uma chamada só") | um pedido só por clique; nenhuma etapa duplicada | 1 pedido retido por clique (1 em `Atualizar`, 1 em `Inserir`); a grid ficou com **uma** "QA ETAPA 3045 TIMEOUT" | página | — | CONFORME |
| CEN-67 | Depois do aviso, o "Salvar" volta a gravar de verdade | Modelo (o usuário tem de conseguir terminar o que começou) | o clique seguinte grava normalmente, com o toast de sucesso | liberado o servidor, o clique seguinte gravou em **1,68 s**: "A etapa foi cadastrada com sucesso." e a janela fechou | P04 | — | CONFORME |

### Formato dos campos novos

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-17 | Digitar tecla por tecla em "Ordem no acompanhamento" e em "Peso no acompanhamento (%)" | Padrão ("Campo se digita tecla por tecla") | a máscara age ao digitar; o peso com duas casas, como o padrão decimal da casa | age ao digitar: "225"→"2,25", "2500"→"25,00", "10000"→"100,00". De 1 e 2 dígitos o valor fica inteiro ("12"→12%, "50"→50%), pela regra `percentual` compartilhada da plataforma, não deste card | página | CONFORME | CONFORME |
| CEN-18 | Letras e o sinal "-" nos dois campos | Modelo (cadastro C04) | não entram no campo | "ab-7c9"→"79" na ordem; "ab-12x"→"12" no peso | página | CONFORME | CONFORME |
| CEN-19 | "Ordem" no limite de 3 caracteres e "Peso" no de 6 | Modelo (cadastro C05) | aceita o máximo; o excedente não entra | ordem "12345"→"123" (`maxlength=3`); peso "9999999"→"999,99" (teto) | página | CONFORME | CONFORME |
| CEN-20 | Peso "0" e peso "100" | Modelo (cálculo K05) | aceita os dois limites | os dois aceitos; 0 não soma nada ao medidor, 100 soma 100% | página | CONFORME | CONFORME |

### Soma dos pesos

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-21 | Pesos das etapas somando 96% e "Salvar" (grava) | Card (CT-26, RN-07, CV-4) | aviso informando a soma e a diferença, e o salvamento acontece | medidor "Soma dos pesos: 96% (faltam 4%)"; ao salvar, "A etapa foi editada com sucesso." + "A soma dos pesos está em 96%. O painel só mostra o percentual certo com a soma em 100%." | página | CONFORME | CONFORME |
| CEN-22 | Pesos somando exatamente 100% (grava) | Card (RN-07, par espelho) | sem aviso de divergência; salva | só "A etapa foi editada com sucesso." — nenhum aviso de soma | página | CONFORME | CONFORME |
| CEN-23 | Pesos somando acima de 100% (ex.: 110%) e "Salvar" (grava) | Card (RN-07: "diferente disso, avisa e deixa salvar") | aviso da soma e da diferença, e o salvamento acontece | medido em 125%: sucesso + "A soma dos pesos está em 125%. O painel só mostra o percentual certo com a soma em 100%." | P05 | CONFORME | CONFORME |
| CEN-24 | Etapa sem peso preenchido não entra na soma | Card (RN-08: "Etapa sem peso de acompanhamento não participa do painel de andamento") | a soma mostrada ignora a etapa sem peso | com a etapa sem peso, o medidor mostrou "Soma dos pesos: 75% (faltam 25%)" e `data-soma-outras` = 75.00 — ela não entrou | P06 | CONFORME | CONFORME |
| CEN-60 | Salvar uma etapa **sem peso** com a soma das outras fora de 100% (grava) | Card (RN-07, CV-4) + Testador (2026-12-24: avisar sempre) | aviso da soma, junto do toast de sucesso | sucesso + "A soma dos pesos está em 75%. O painel só mostra o percentual certo com a soma em 100%." — a correção da r2 continua de pé | P06 | CONFORME | CONFORME |

### Regra de exibição pelo segmento da unidade

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-25 | Unidade fora do segmento: abrir "Editar" de uma etapa | Card (RN-01, RN-02, CT-24) | janela sem barra de abas e sem nenhum elemento `esq-` no HTML — a aba não é renderizada | "EDITAR ETAPA" sem barra de abas; 0 elementos `esq-`; a palavra "esquadrias" não aparece no HTML da janela | P08 | CONFORME | CONFORME |
| CEN-26 | Unidade fora do segmento: grid, filtros, colunas e mensagens da tela de Etapa | Card (RN-02: "idênticas às de hoje") | nenhuma coluna, filtro ou mensagem nova em relação à unidade sem segmento | as mesmas 6 colunas, os mesmos 5 filtros (`filtro-nome`, `filtro-posto`, `filtro-ativo-*`), "Total: N registro(s)"; 0 elementos `esq-` na página | página | CONFORME | CONFORME |
| CEN-27 | Trocar o segmento da unidade e reabrir a tela, sem relogar | Card (RN-01) | a janela passa a ter (ou a não ter) a aba já na reabertura | devolvido o ESQUADRIAS, a barra "DADOS \| ESQUADRIAS" voltou na reabertura seguinte, sem relogar e sem F5 | P09 | CONFORME | CONFORME |
| CEN-28 | Unidade fora do segmento: "+ Novo" | Card (CT-24: "cadastro e edição") | janela "Adicionar Etapa" sem barra de abas e sem campo novo | "ADICIONAR ETAPA" sem abas, só os 5 campos de sempre; 0 elementos `esq-` | página | CONFORME | CONFORME |
| CEN-63 | Fora do segmento, salvar uma etapa com a soma dos pesos fora de 100% (grava) | Card (RN-02: a tela fora do segmento é "idêntica à de hoje") + Dev (comentário 3419072: "fora do segmento, sem aba e sem aviso") | sai só "A etapa foi editada com sucesso." — nenhum aviso de soma | com a **mesma** soma de 96%: dentro do segmento saiu o aviso (controle positivo), fora saiu só "A etapa foi editada com sucesso." | página | CONFORME | CONFORME |

### O dado sobrevive à saída do segmento

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-29 | Tirar o segmento da unidade, abrir a etapa e salvar sem mexer em nada; devolver o segmento e reabrir (grava) | Card (CT-25, RN-03) | ordem, peso e marcação permanecem os de antes | salva fora do segmento e devolvido o ESQUADRIAS: ordem 7, peso 25,00 e a caixa marcada continuaram lá | P09 | CONFORME | CONFORME |

### Os combos de etapa das telas vizinhas (CT-27)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-30 | Combo de etapa em Etapa Banho | Card (CT-27, RN-08) | a etapa de acompanhamento aparece como qualquer outra, e a tela se comporta como antes | lista de marcar com as 5 etapas do grupo, a nova entre elas, sem distinção | página | CONFORME | CONFORME |
| CEN-31 | Combo de etapa em Etapa Complemento | Card (CT-27, RN-08) | idem | idem — as 5 do grupo, a nova entre elas | página | CONFORME | CONFORME |
| CEN-32 | Combo de etapa em Serviço | Card (CT-27, RN-08) | idem | `form-etapa` com 6 opções, 1 "CORTE" e as 4 QA — filtra pelo grupo | página | CONFORME | CONFORME |
| CEN-33 | Combo de etapa em Referência (aba Etapas) | Card (CT-27, RN-08) | idem | `form-etapas` com 176 opções, a nova entre elas. As 176 e os 4 "CORTE" são o **AC-01** (combo que não filtra o grupo), anterior à entrega | página | CONFORME | CONFORME |
| CEN-34 | Combo de etapa em Acompanhamento de Produção | Card (CT-27, RN-08) | idem | `filtro-etapa` com 6 opções, 1 "CORTE" e as 4 QA | página | CONFORME | CONFORME |
| CEN-35 | Combo de etapa em Relatório de Ocorrência | Card (CT-27, RN-08) | idem | `filtro-etapa` com 6 opções, 1 "CORTE" e as 4 QA | página | CONFORME | CONFORME |
| CEN-36 | Combo de etapa em Produto de Terceiro (combo do formulário) | Card (CT-27, RN-08) | idem | `form-etapa` com 177 opções, a nova entre elas. As 177 e os 4 "CORTE" são o **AC-01** | página | CONFORME | CONFORME |
| CEN-37 | Combo de etapa em Relatório de Ficha Técnica | Card (CT-27, RN-08) | idem | `ddlEtapa` com 177 opções, a nova entre elas. As 177 e os 4 "CORTE" são o **AC-01** | página | CONFORME | CONFORME |
| CEN-38 | Combo "Etapa Final" em Parâmetros da Unidade de Negócio (aba PCP) | Card (CT-27, RN-08) | idem | `pcp-etapa` com 6 opções, 1 "CORTE" e as 4 QA — filtra pelo grupo | página | CONFORME | CONFORME |

### A gravação de vínculo continua passando (CT-28)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-39 | Em Etapa Banho, vincular uma etapa a um banho e salvar (grava) | Card (CT-28) | grava normalmente — a allowlist do anti-tamper não foi estreitada | "As etapas do banho foram salvas com sucesso." com a etapa nova marcada; desfeito depois | página | CONFORME | CONFORME |
| CEN-40 | Em Etapa Complemento, vincular uma etapa a um complemento e salvar (grava) | Card (CT-28) | grava normalmente | "As etapas do complemento foram salvas com sucesso."; desfeito depois | página | CONFORME | CONFORME |

### Não regressão do cadastro de Etapa (CT-29)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-41 | "Salvar" com "Nome da Etapa" vazio | Card (CT-29, RN-06: "as mesmas mensagens de antes") | barra, com a mensagem de obrigatório da tela | "O preenchimento do campo “Nome da Etapa” é obrigatório." — a mesma do catálogo | página | CONFORME | CONFORME |
| CEN-42 | "Nome da Etapa" acima de 50 caracteres | Card (CT-29) | o excedente não entra, ou é avisado | 75 caracteres digitados, 50 no campo (`maxlength=50`) | página | CONFORME | CONFORME |
| CEN-43 | "Salvar" com "Posto" em "Selecione" | Card (CT-29) | barra, com a mensagem de obrigatório do posto | "O preenchimento do campo “Posto” é obrigatório." | página | CONFORME | CONFORME |
| CEN-44 | Posto de outro grupo econômico | Card (CT-29) | a lista de "Posto" só traz os postos do grupo da unidade | 2 opções: "Selecione" e "CORTE" — o único posto do grupo | página | CONFORME | CONFORME |
| CEN-45 | Nome de etapa duplicado (grava) | Card (CT-29) | barra, com a mensagem de nome já cadastrado | "Já existe uma etapa cadastrado com a descrição informada, verifique."; a janela continuou aberta e não criou segunda linha | página | CONFORME | CONFORME |
| CEN-46 | "Salvar" com "Custo" vazio (o campo tem "*" na tela) | Modelo (cadastro C02) | barra, com a mensagem de obrigatório — ou grava, se a tela já era assim antes da entrega | "O preenchimento do campo “Custo” é obrigatório." | página | CONFORME | CONFORME |

### As quatro travas de exclusão de etapa (CV-6)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-47 | Excluir etapa vinculada a banho (grava) | Card (CV-6, CT-29) | barra, com a mesma mensagem de antes | confirmação "Deseja realmente excluir esta etapa?" (CANCELAR \| EXCLUIR) e, confirmada, "Existe um banho vinculado à esta etapa, verifique." | página | CONFORME | CONFORME |
| CEN-48 | Excluir etapa vinculada a complemento (grava) | Card (CV-6, CT-29) | barra, com a mesma mensagem de antes | "Existe um complemento vinculado à esta etapa, verifique." | página | CONFORME | CONFORME |
| CEN-49 | Excluir etapa vinculada a referência (grava) | Card (CV-6, CT-29) | barra, com a mesma mensagem de antes | "Existe uma referência vinculado à esta etapa, verifique." | P07 | CONFORME | CONFORME |
| CEN-51 | Excluir etapa de teste sem vínculo (grava) | Padrão (confirmação de ação destrutiva) + Modelo (cadastro C15) | confirmação antes e, confirmada, a etapa some da grid | confirmação com CANCELAR \| EXCLUIR; confirmada, "A etapa foi excluída com sucesso." e a linha saiu da grid | página | CONFORME | CONFORME |

### Banco e registro no card

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-52 | A estrutura da tabela `Producao_EtapaEsquadrias`: colunas anuláveis, sem trigger, FK em cascata | Card (CV-1, lido contra a entrega) + Dev (comentário 3419072) | a tabela existe; "Ordem" e "Peso" aceitam NULL e "Marcada na obra" não; nenhum trigger na tabela; a FK para a etapa com exclusão em cascata | a tabela existe no esquema `dbo`, criada em **2026-12-23 14:17:06**; `OrdemAcompanhamento` (`smallint`) e `PesoAcompanhamento` (`decimal(5,2)`) com **AceitaNulo = SIM**, `MarcadaObra` (`bit`) e `IdEtapa` (`int`) com **NAO**; **nenhum trigger**; a FK `Producao_Etapa_Producao_EtapaEsquadrias_FK1` liga `IdEtapa` a `Producao_Etapa.IdEtapa` com **AoExcluir = CASCADE**; e a PK `Producao_EtapaEsquadrias_PK` é **única por `IdEtapa`**, o que prova o 1 para 1 | P10 (testador, M4) | NÃO VERIFICADO | CONFORME |
| CEN-68 | Os valores vazios da aba ficam no banco como `NULL`, não como zero | Card (CV-1: "três campos anuláveis") + Modelo (persistência: sem dado perdido nem trocado) | ordem e peso vazios gravados como `NULL`; a marcação como `0` ou `1` | bate campo a campo com o que foi lido na tela: **252 CORTE** ordem 1, peso 100.00, marcada 1; **253 A** ordem 2, peso **NULL**, marcada 1; **254 B** ordem 3, peso **NULL**, marcada 1; **255 C** ordem **NULL**, peso **NULL**, marcada 0. Nenhum vazio virou zero | P11 (testador, M4) | — | CONFORME |
| CEN-69 | O `20261223_EtapaAcompanhamentoEsquadrias.sql` roda duas vezes sem quebrar | Card (CV-1) + Dev (comentário 3419072) | a segunda execução termina sem erro e sem mexer no que já existe (proteções `IF NOT EXISTS` / `IF OBJECT_ID(...) IS NULL`) | rodado pelo testador na homolog às **2026-12-28 11:35:31**: "Comandos concluídos com êxito.", sem erro. Confere com a leitura do arquivo: as quatro instruções estão guardadas — três `DROP COLUMN` sob `IF COL_LENGTH('dbo.Producao_Etapa', ...) IS NOT NULL` e o `CREATE TABLE` sob `IF OBJECT_ID('dbo.Producao_EtapaEsquadrias', 'U') IS NULL`, com a PK e a FK dentro dele; não há DDL solta | P12 (testador, M4) | NÃO VERIFICADO | CONFORME |
| CEN-54 | Registro no card de que os três campos são por grupo econômico, não por unidade | Card (CV-7) | comentário ou texto no card dizendo isso | comentário de entrega do dev (id 3415878): "Como a Etapa não tem unidade (o cliente vem pelo Posto), os três campos valem por grupo econômico. A aba aparece pela unidade do login." | — | CONFORME | CONFORME |

### Padrões das telas novas

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Antes | Status |
|---|---|---|---|---|---|---|---|
| CEN-55 | Abrir a tela pelo menu, sem mexer | Modelo (transversal T01) | abre sem erro, com o título "Etapa" e o caminho "PCP > Produção > Etapa" | título "Etapa" e caminho "PCP > Produção > Etapa"; sem erro | P02 | CONFORME | CONFORME |
| CEN-56 | "Buscar" sem nenhum filtro preenchido | Padrão (T24 do repertório do qa-gcpro) | traz o resultado sem erro e sem demora anormal | trouxe o grupo inteiro em ~2 s, sem erro | página | CONFORME | CONFORME |
| CEN-57 | Depois de buscar: contador e filtros | Padrão ("Filtros sempre visíveis e Total: N registro(s)") | "Total: N registro(s)" abaixo da grid e os filtros visíveis acima do resultado | "Total: 4 registro(s)" abaixo da grid; os 5 filtros visíveis acima | P02 | CONFORME | CONFORME |
| CEN-58 | Mensagem de sucesso ao salvar | Modelo (transversal T10) | aviso da tela nova, com texto que diz o que aconteceu | `gcproToast` com "A etapa foi cadastrada com sucesso." / "A etapa foi editada com sucesso." / "A etapa foi excluída com sucesso." | P04 | CONFORME | CONFORME |
| CEN-59 | F5 no meio do formulário preenchido | Modelo (transversal T14) | nada gravado pela metade; a tela reabre coerente | com "QA ETAPA F5" e ordem 9 digitados, o F5 fechou a janela e nada foi gravado: a grid continuou com as mesmas etapas | página | CONFORME | CONFORME |

## Evidências

### P01 — a aba "Esquadrias" na edição, com o bloco inteiro

| Homolog |
|---|
| ![P01 homolog — a aba "ESQUADRIAS" da etapa "QA ETAPA 3045 A", com os três campos, os dois ícones de ajuda, a frase cinza e o medidor da soma](prints/P01-homolog-aba-esquadrias-qa-a.png) |

### P02 — o limite de espera na edição

| Homolog |
|---|
| ![P02 homolog — aos 30 s sem resposta do servidor, o aviso "O sistema não respondeu em 30 segundos…", com a janela "EDITAR ETAPA" aberta e o "SALVAR" de novo habilitado](prints/P02-homolog-aviso-limite-30s-edicao.png) |

### P03 — o limite de espera no cadastro

| Homolog |
|---|
| ![P03 homolog — o mesmo aviso aos 30 s na janela "ADICIONAR ETAPA", com o nome digitado ainda no campo e o "SALVAR" habilitado](prints/P03-homolog-aviso-limite-30s-cadastro.png) |

### P04 — o "Salvar" volta a gravar depois do limite

| Homolog |
|---|
| ![P04 homolog — liberado o servidor, o clique seguinte gravou: "A etapa foi cadastrada com sucesso." e a janela fechou](prints/P04-homolog-salvar-volta-a-gravar-apos-limite.png) |

### P05 — gravou com o aviso da soma em 125%

| Homolog |
|---|
| ![P05 homolog — o toast de sucesso e, junto, o aviso "A soma dos pesos está em 125%. O painel só mostra o percentual certo com a soma em 100%."](prints/P05-homolog-gravou-com-aviso-soma-125.png) |

### P06 — o aviso da soma com a etapa salva sem peso

| Homolog |
|---|
| ![P06 homolog — etapa salva sem peso, com a soma das outras em 75%: o aviso sai junto do sucesso (a correção da r2 de pé)](prints/P06-homolog-aviso-soma-75-etapa-sem-peso.png) |

### P07 — a trava de exclusão por referência

| Homolog |
|---|
| ![P07 homolog — "Existe uma referência vinculado à esta etapa, verifique." depois de confirmar no botão EXCLUIR](prints/P07-homolog-trava-exclusao-referencia.png) |

### P08 — a tela fora do segmento

| Homolog |
|---|
| ![P08 homolog — "EDITAR ETAPA" na unidade fora do segmento: sem barra de abas e sem nenhum campo novo](prints/P08-homolog-editar-fora-do-segmento-sem-abas.png) |

### P09 — a aba volta e o dado sobrevive

| Homolog |
|---|
| ![P09 homolog — devolvido o segmento, a aba volta na reabertura e ordem 7, peso 25,00 e a marcação continuam gravados](prints/P09-homolog-aba-volta-e-dado-sobrevive.png) |

### P10 — a estrutura da tabela no banco da homolog (M4, testador)

| Homolog |
|---|
| ![P10 homolog — Producao_EtapaEsquadrias: OrdemAcompanhamento e PesoAcompanhamento anuláveis, MarcadaObra não; nenhum trigger; FK com CASCADE; PK única por IdEtapa](prints/P10-homolog-banco-estrutura-tabela.png) |

### P11 — o que está gravado nas quatro etapas (M4, testador)

| Homolog |
|---|
| ![P11 homolog — as etapas 252 a 255 com ordem e peso vazios gravados como NULL, não como zero](prints/P11-homolog-banco-dados-gravados.png) |

### P12 — o script rodando uma segunda vez (M4, testador)

| Homolog |
|---|
| ![P12 homolog — "Comandos concluídos com êxito." às 11:35:31, na segunda execução do 20261223_EtapaAcompanhamentoEsquadrias.sql](prints/P12-homolog-script-rodou-segunda-vez.png) |

## Histórico

- 2026-12-28 — validação aberta por Matheus Nascimento. `git fetch` nos dois repositórios: `main` daqui em dia com
  o remoto (0 à frente, 0 atrás), qa-gcpro em dia. Triagem copiada da r2 e revista contra o card: **o card não
  mudou** (nenhum critério novo; o dev só respondeu ao checklist da r2), então ela continua valendo — NOVA, 15
  partes.
- 2026-12-28 — retorno do dev lido no card (comentário **3420541**, 2026-12-28 11:56): (a) o `c01a` **não foi
  feito** — ele não tem acesso ao Application Insights e não pôde dizer o que segurou o `Atualizar` de 24/12, e
  reconheceu que a explicação da publicação não estava provada; (b) o `c01b` **foi feito** — limite de espera de
  30 s no "Salvar" da Etapa, no cadastro e na edição, em qualquer segmento. Commit `f142b79a` (2026-12-28 11:15);
  card em State `Resolved`.
- 2026-12-28 — **decisão do testador sobre o instrumento:** o limite só dispara se o servidor não responder em
  30 s, e a homolog responde em ~3 s. O testador autorizou segurar o `POST` dentro do navegador por 30 s
  (Playwright `route`, o pedido não sai da máquina) como extensão da regra C35 do `navegador.md` ("bloqueie o
  envio"): não muda o que o usuário vê antes do clique e nada chega ao servidor. **Limite declarado:** isso mede
  a metade do cliente — o aviso, o botão e a janela —, não o caso de 24/12, em que o servidor recebeu e gravou.
- 2026-12-28 — testes que gravam liberados de uma vez, pela tabela inteira (mesmo procedimento da r2).
- 2026-12-28 — Playwright: homolog (`admin44`, ADM_PROD_44, REPUBLICA INDUSTRIA DE ESQUADRIAS, 1920×1080,
  `devicePixelRatio` 1). Prints P01 a P09.
- 2026-12-28 — leitura do código publicado (`dist/js/areas/pcp.js`, antes do primeiro clique que grava, como pede
  o `navegador.md`): o `$.ajax` do "Salvar" tem `timeout: 3e4`; o `.fail` trata `"timeout"` com o aviso literal e
  **retorna** sem cair no "Erro ao salvar."; o `.always` reabilita **o mesmo** elemento que foi desabilitado
  (`w`) e zera a guarda de duplo clique (`la`); o `Ro()` que fecha a janela só está no `.done`. É um caminho só
  para cadastro (`Inserir`) e edição (`Atualizar`). A leitura orientou os cenários; o veredito saiu dos testes.
- 2026-12-28 — **o que foi gravado e desfeito na homolog:** criada a etapa "QA ETAPA 3045 TIMEOUT" (id 259) e
  "QA ETAPA 3045 DC" (id 260), as duas **excluídas** ao fim; o peso da "CORTE" (id 252) foi a 75,00 e **voltou a
  100,00**; a "QA ETAPA 3045 TIMEOUT" foi vinculada e **desvinculada** do banho "QA BANHO 3043" e do complemento
  "RETOQUE"; o segmento da unidade 149 foi a GERAL e **voltou a ESQUADRIAS** (duas idas e voltas). Ficou
  alterada só a "Descrição" da "QA ETAPA 3045 A", de "CEN-13" para "CEN-13 R3" — registro de teste do QA. Estado
  final conferido: 4 etapas, CORTE com ordem 1, peso 100,00 e marcada, soma 100%.
- 2026-12-28 — **previsão errada (CEN-63):** o primeiro salvamento fora do segmento foi feito com a soma já em
  100%, então o "nenhum aviso" não provava nada — o instrumento não media. Refeito com a soma em 96% e com
  controle positivo dentro do segmento: dentro avisa, fora não. O erro foi de premissa (a massa tinha mudado nos
  testes anteriores), não defeito.
- 2026-12-28 — **previsão errada (máscara do peso):** o catálogo dizia "o peso formata sozinho (225 → 2,25)", o
  que fez esperar máscara da direita para a esquerda em qualquer tamanho. Com 1 ou 2 dígitos o valor fica inteiro
  ("12" = 12%, medido pelo medidor da soma). A regra `percentual` é da plataforma (classe de regras do
  `pcp.js`, usada por `data-rules`), não deste card: não é achado daqui, mas o catálogo estava incompleto.
- 2026-12-28 — **AC-01 reapareceu** em três telas (Referência aba "Etapas", Produto de Terceiro e Relatório de
  Ficha Técnica): 176/177 opções e quatro "CORTE". Ocorrência do achado conhecido, não falha deste card.
- 2026-12-28 — atrito: a Referência "QA REFERENCIA 3045 R2", que a r2 deixou de propósito na base, **não aparece
  no "BUSCAR" padrão** da tela de Referência, porque o filtro "Comercializável" nasce em "Sim" e ela é "Não".
  Custou uma volta até desconfiar do filtro. O catálogo registra a referência como massa útil, mas não como
  chegar a ela.
- 2026-12-28 — responsividade medida e encerrada: CONFORME, 21 de 21 itens (7 estados × 3 tamanhos), 0 problema
  e 0 ajuste visual. Entrou o estado novo — o aviso do limite de 30 s sobre a janela aberta —, medido nos três
  tamanhos. Detalhe em `responsividade.md`.
- 2026-12-28 — **M4 executado pelo testador** (consultas de leitura do `M4-banco.sql`, na pasta da rodada). Fecha o
  **CEN-52**, que estava sem medir desde a r1, e abre dois cenários a partir do Esperado composto dele: o
  **CEN-68** (os vazios gravados como `NULL`) e o **CEN-69** (idempotência do script), porque são coisas
  diferentes e só duas delas foram medidas. Prints P10 e P11 recebidos e salvos.
- 2026-12-28 — o banco **corrobora três coisas** que só tinham sido lidas pela tela: (a) o `decimal(5,2)` da
  coluna do peso explica o teto de 999,99 visto no campo; (b) a `DataUltimaAlteracao` da etapa 253 é
  **2026-12-28 10:09:36**, anterior aos cliques de "Salvar" das 10:30–10:33 feitos com o `POST` retido na medição
  do limite de 30 s — prova, do lado do servidor, que **nada daquelas medições chegou ao banco**; (c) a `CORTE`
  (252) está com peso **100.00**, a massa devolvida ao valor de antes da rodada.
- 2026-12-28 — o **CEN-69 fica NÃO VERIFICADO**: rodar o script uma segunda vez é execução de DDL na homolog, não
  consulta, e não estava na tabela de testes que gravam liberada nesta rodada. Tentada a conferência por leitura
  pelo MCP do Azure DevOps (`search_code` por `EtapaAcompanhamentoEsquadrias` e por `Producao_EtapaEsquadrias`,
  com e sem projeto): devolve `count: 0` com `infoCode` 15 e 17 — a busca de código não está habilitada aqui.
- 2026-12-28 — o script foi localizado no Azure pelo MCP, **fora da `main`**: a pasta `scripts/Modelagem/` da main
  para no `20261207`, e o arquivo vem dos commits do card (PR 755). Lido no commit `f142b79a` e guardado em
  `anexos-dev/20261223_EtapaAcompanhamentoEsquadrias.sql`.
- 2026-12-28 — **CEN-69 fechado**: o testador rodou o script uma segunda vez na homolog às 11:35:31 e veio
  "Comandos concluídos com êxito.". Com isso o CV-1 está inteiro — estrutura, persistência e idempotência.
- 2026-12-28 — **decisão do testador no encerramento**: o CEN-50 e o CEN-53 saem do escopo desta rodada. Os dois
  são limitação do ambiente, não da entrega, e nenhum depende de ajuste do dev — o CEN-50 porque a trava é
  inalcançável por desenho (medido na r2 e reconfirmado aqui) e o CEN-53 porque não há segunda unidade no grupo.
  As duas linhas saíram das tabelas de cenários e ficaram na seção "Fora do escopo desta rodada", com o que seria
  preciso para medi-las. O relatório passou de 69 para 67 cenários.
- 2026-12-28 — rodada encerrada: **CONFORME**, 0 falhas, 67 de 67 cenários; responsividade CONFORME, 21 de 21.
  O card **não volta**: não há falha a corrigir.
- 2026-12-28 — artefatos refeitos para o resultado CONFORME: `relatorio-dev.md` ("Card aprovado, não há nada a
  ajustar.") e `comentario-card.md` (APROVADO, 3.145 caracteres, cabe num comentário só). O PDF
  `card-3045-20261228-R3.pdf`, gerado às 11:37 com o texto INCONCLUSIVO, foi **apagado**: o
  `preparar_entrega_dev.py` não gera PDF em rodada aprovada (ele é artefato de rodada reprovada ou inconclusiva),
  e deixá-lo na pasta seria guardar um artefato que contradiz o relatório.
- 2026-12-28 — atrito: o `gerar_relatorio_dev.py` contou 4 cenários NÃO VERIFICADO quando eram 2. O filtro dele,
  `^\| (CEN-\d+) \|.*\| NÃO VERIFICADO \|`, casa com a coluna "Antes", então pegou o CEN-52 e o CEN-69, que
  vinham NÃO VERIFICADO da r2 e fecharam CONFORME nesta rodada. O `conferir_relatorio.py` lê a coluna certa. Custou
  reescrever o retorno ao dev à mão.
- 2026-12-28 — atrito: o mesmo script resume o "O que foi corrigido" por item do relatório, não por ponto do
  checklist do dev — saiu "rodada r2, 1 ponto" quando o checklist de 27/12 tinha dois (`c01a` e `c01b`), e o
  `c01a` não foi feito. Sem a correção à mão, o retorno daria a entender que o dev cumpriu os dois.
- 2026-12-28 — comentário de resultado publicado no card: **id 3421240** (APROVADO), 14:44. Confirmado pelo
  testador, antes de publicar, que o `20261223_EtapaAcompanhamentoEsquadrias.sql` foi executado sozinho na
  segunda rodagem — a dúvida vinha da numeração do print do SSMS, que ia até a linha 246.
