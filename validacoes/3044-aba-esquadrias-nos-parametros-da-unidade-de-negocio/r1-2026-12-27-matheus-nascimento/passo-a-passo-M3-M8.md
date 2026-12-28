# Card 3044 — passo a passo para o testador (M3 a M8)

Fecha os 8 cenários que a r1 deixou NÃO VERIFICADO. Os esperados são os que já estavam escritos antes de executar;
nenhum critério novo foi inventado aqui.

A MN VARIEDADES (id 146) é massa de teste, livre para mexer *(Matheus Nascimento, 2026-12-28)*. Ela está ativa, no
grupo MetalVale e com o segmento **ESQUADRIAS** — e nunca teve a aba salva, o que é exatamente o que o CEN-09 pede.

Faça na ordem: **M3 primeiro** (os M4, M5 e M6 dependem dele). O M7 e o M8 são independentes.

---

## M3 — pôr a MN VARIEDADES no combo da tela (pré-requisito de M4, M5 e M6)

**Link:**            https://homolog.gcpro.com.br/Administracao/ParametrosUnidadeNegocio
**Acesso:**          o login que você preferir — o `admin1` (grupo MetalVale) ou outro que alcance
                     a MN VARIEDADES **e** uma unidade fora do segmento
**O que fazer:**     1. Abra a tela e olhe o combo "Unidade de Negócio". Hoje, com o `admin1`, ele
                        traz só METALVALE, L A MASO ME e FERNANDA AOUDE — as três em "GERAL".
                     2. Libere a MN VARIEDADES para esse login, pelo caminho que você usa para
                        vincular unidade a usuário. (Eu não cheguei a essa tela: diga qual é e eu
                        a registro no catálogo.)
                     3. Volte à tela de Parâmetros, recarregue e abra o combo → print da lista
**Saída esperada:**  o combo passa a oferecer a MN VARIEDADES **junto** com ao menos uma unidade
                     "GERAL" — é o que o CT-21 exige para o M5 fazer sentido
**Saída com erro:**  a unidade continua fora do combo mesmo depois de liberada; aí me diga, porque
                     deixa de ser massa e vira comportamento da tela
**O que ignorar:**   o menu lateral vazio da MN VARIEDADES ("Nenhum item encontrado") — é
                     configuração anterior a este card, registrada no catálogo do 3041

---

## M4 — CEN-09: os valores padrão da aba numa unidade que nunca a salvou

**Link:**            a mesma tela
**Acesso:**          o login do M3, unidade **MN VARIEDADES**
**O que fazer:**     1. No combo, escolha "MN VARIEDADES" → "BUSCAR"
                     2. Abra a aba "ESQUADRIAS" (a nona) → print da aba inteira, com os três
                        blocos; se não couber, dois prints
                     3. **Não toque em nada e não salve.** Saia pelo "FECHAR"
**Saída esperada:**  os 13 campos aparecem **vazios** — nenhum valor imposto que mude o cálculo
                     sem o usuário pedir. Os dois pares de rádios podem vir sem marcação ou com a
                     primeira opção marcada; o que importa é não haver percentual nem medida
                     preenchida
**Saída com erro:**  qualquer campo numérico já vem com valor (por exemplo "30,00" ou "6,000"):
                     aí a unidade herdou valor de algum lugar, e isso é falha a registrar
**O que ignorar:**   a aba existir é o esperado — a MN VARIEDADES é do segmento ESQUADRIAS

---

## M5 — CEN-27 e CEN-28 (CT-21 / RN-04): quem manda é a unidade editada, não a da sessão

Este é o mais importante dos seis: é regra escrita do card e ficou sem nenhuma evidência.

**Link:**            a mesma tela
**Acesso:**          o login do M3
**O que fazer:**     1. Entre com a sessão numa unidade **que não é de esquadrias** (METALVALE,
                        L A MASO ME ou FERNANDA AOUDE — todas "GERAL")
                     2. Na tela, escolha no combo a **MN VARIEDADES** → "BUSCAR" → print da barra
                        de abas
                     3. Agora o contrário: ponha a sessão na **MN VARIEDADES** e, no combo,
                        escolha uma unidade **"GERAL"** → "BUSCAR" → print da barra de abas
                     4. Saia pelo "FECHAR", sem salvar
**Saída esperada:**  no passo 2, a barra mostra **9 abas**, com "ESQUADRIAS" no fim — mesmo a
                     sessão estando fora do segmento. No passo 3, mostra **8 abas**, sem
                     "ESQUADRIAS" — mesmo a sessão estando dentro. Quem decide é a unidade
                     buscada *(CT-21, RN-04)*
**Saída com erro:**  a aba seguir a unidade **da sessão** em vez da buscada — em qualquer um dos
                     dois passos. É falha de isolamento, e é o que o CT-21 existe para pegar
**O que ignorar:**   a ordem e o conteúdo das 8 abas anteriores (já conferidos, CEN-24 e CEN-25)

---

## M6 — CEN-29: unidade **sem segmento** nenhum

Na r1 não deu para separar "sem segmento" de "outro segmento": as três unidades alcançáveis estão em "GERAL".
Como a MN VARIEDADES é massa de teste, dá para esvaziar o campo nela.

**Link:**            Administração > Cadastros > Unidade de Negócio
                     (pelo "Pesquisar menu…", que é o caminho confiável)
**Acesso:**          o login do M3
**O que fazer:**     1. "Editar" na **MN VARIEDADES** → aba "DADOS" → combo "Segmento"
                     2. **Anote o valor atual** (deve estar "ESQUADRIAS") e troque para
                        **"Selecione"** → "SALVAR"  *(grava)*
                     3. Vá a Parâmetros - Unidade de Negócio → MN VARIEDADES → "BUSCAR"
                        → print da barra de abas
                     4. **Desfaça:** volte ao cadastro e devolva o segmento para "ESQUADRIAS"
                        → "SALVAR" → confira que a aba voltou  *(grava)*
**Saída esperada:**  no passo 3, **8 abas**, idêntica à de antes da entrega — nenhuma aba e nenhum
                     campo de esquadria *(RN-02: "para unidade sem segmento… nenhuma aba, nenhum
                     campo… nova")*
**Saída com erro:**  o combo "Segmento" **não aceita** ficar em "Selecione" e barra o salvamento —
                     isso também é resultado, e muda o cenário: diga qual mensagem apareceu.
                     Ou a aba continuar aparecendo com o segmento vazio
**O que ignorar:**   o aviso "Atualizado com sucesso." nos dois salvamentos — já conferido no 3041

---

## M7 — CEN-34 (terço final do CT-20): a série de nota fiscal sobrevive ao Salvar

Na r1 a série não se criou: o "ADICIONAR SERIE" barra em cadeia — "Informe o vendedor da série 944." e, com o
vendedor escolhido, "Informe a administradora de cartão da série 944." — e os combos "Administradora Cartão" e
"Local Estoque" da unidade só têm "Selecione". Faltam os dois cadastros de apoio.

**Link:**            Administração > Parâmetros > Parâmetros - Unidade de Negócio
**Acesso:**          `admin44`, unidade **REPUBLICA INDUSTRIA DE ESQUADRIAS**
**O que fazer:**     1. Cadastre para a REPUBLICA uma **administradora de cartão** e um
                        **local de estoque** — pode ser de teste, com "QA" no nome  *(grava)*
                     2. Na aba "FATURAMENTO", "ADICIONAR SERIE": série **944**, com o vendedor, a
                        administradora e o local recém-criados → print da grade com a série
                     3. Vá à aba "ESQUADRIAS", mude **um** valor qualquer (por exemplo a
                        "Folga padrão (mm)") e clique em "SALVAR"  *(grava)*
                     4. Recarregue (F5) → "BUSCAR" → aba "FATURAMENTO" → print da grade
                     5. **Desfaça:** devolva a "Folga padrão (mm)" para **5,00** e salve. A série
                        944 e os dois cadastros podem ficar, são de teste
**Saída esperada:**  no passo 4, **a mesma série 944**, com os mesmos Local Estoque e CFOP do passo
                     2 — intacta *(CT-20)*
**Saída com erro:**  a série sumir, vir em branco ou com outro local/CFOP depois do salvamento da
                     aba Esquadrias
**O que ignorar:**   o aviso "Parâmetros salvos com sucesso." (já conferido, CEN-22)

---

## M8 — CEN-39, CEN-35 e CEN-40: o banco

Só leitura nos dois primeiros. **Na homolog**, não em produção.

**Link:**            o seu cliente de banco, base da homolog
**Acesso:**          o seu usuário de consulta
**O que fazer:**     1. **CEN-39** — estrutura e nulos:
                        `SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE, NUMERIC_PRECISION, NUMERIC_SCALE`
                        `FROM INFORMATION_SCHEMA.COLUMNS`
                        `WHERE TABLE_NAME = 'Administracao_ParametrosUnidadeNegocioEsquadrias'`
                        `ORDER BY ORDINAL_POSITION;`
                        → print do resultado
                     2. **CEN-35** — os valores na base, depois de tudo o que a r1 gravou:
                        `SELECT * FROM Administracao_ParametrosUnidadeNegocioEsquadrias`
                        `WHERE IdUnidadeNegocio = 149;`
                        → print do resultado
                     3. **CEN-40** — idempotência: **só se você quiser rodar o script**
                        `20261222_ParametrosUnidadeNegocioEsquadrias.sql` uma segunda vez na
                        homolog. É escrita, é decisão sua, e não é obrigatório: se preferir, basta
                        abrir o script e me dizer se ele tem guarda de existência (um
                        `IF NOT EXISTS` ou equivalente) antes de cada `CREATE`/`ALTER`/`INSERT` —
                        eu registro como leitura de código, não como teste
**Saída esperada:**  1. a tabela existe e **todos** os campos novos aceitam nulo (`IS_NULLABLE =
                        YES`) *(CV-1; é desvio declarado do card, que pedia as colunas em
                        `Administracao_ParametrosUnidadeNegocio`)*
                     2. uma linha para a unidade 149, com os valores restaurados no fim da r1:
                        30,00 · 25,00 · 20,00 · 5,00 · 4,00 · 300,00 · 2,00 · 6,000 · 5,00,
                        arredondamento "C" e medida "C"
                     3. a segunda execução não falha nem duplica *(CV-1: "script idempotente")*
**Saída com erro:**  campo novo com `IS_NULLABLE = NO` (o CT-22 salvou a aba inteira vazia: se a
                     coluna não aceita nulo, há divergência entre tela e banco); nenhuma linha
                     para a 149, ou valores diferentes dos acima; o script falhando ou duplicando
**O que ignorar:**   o nome da tabela ser diferente do que o card pedia — já está registrado como
                     desvio declarado, não é falha nova
