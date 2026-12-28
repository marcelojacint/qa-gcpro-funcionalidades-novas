# Funcionalidade — Aba Esquadrias nos Parâmetros da Unidade de Negócio

O que a funcionalidade faz na homolog, confirmado em validações. É o ponto de partida do reteste e de todo card
que mexer na mesma área. Cada item traz a fonte: `(card NNNN rN, AAAA-MM-DD, testador)`.

Só entra o que foi visto (print, ação testada, relato do testador) e o que o testador decidiu. O que admite mais
de uma leitura entra com "(a confirmar)". Fato novo que contradiz um item: corrija o item e mantenha as duas
fontes. Seção sem fato fica vazia.

## Onde fica

- **Administração > Parâmetros > Parâmetros - Unidade de Negócio** → combo "Unidade de Negócio" → "BUSCAR" →
  o formulário abre com a barra de abas; a aba **"ESQUADRIAS" é a nona e última** *(card 3044 r1, 2026-12-27,
  Matheus Nascimento)*.
- A aba só existe quando a **unidade buscada é do segmento ESQUADRIAS**. Fora dele a tela mostra as **8 abas de
  sempre** — PEDIDO, COMPRAS, FATURAMENTO, FINANCEIRO, E-MAIL, PCP, MARKETPLACE, APLICATIVO — e o HTML não traz
  nenhum elemento `esq-` nem a palavra "esquadria" *(card 3044 r1)*.
- A tela em si **já era a versão nova** antes deste card: a paridade dela foi encerrada no card 201 do qa-gcpro.
  Esta entrega só acrescentou a nona aba *(card 3044 r1, triagem)*.
- Ambiente do teste: unidade REPUBLICA INDUSTRIA DE ESQUADRIAS (id 149), segmento ESQUADRIAS, login `admin44`
  *(card 3044 r1)*.

## Correlação com a legado

- **NOVA, sem troca de tela.** O catálogo `padroes-legado/parametros-unidade-negocio.md` do qa-gcpro inventaria as
  **8 abas** da legado e **nenhum campo de esquadria**; a busca com 13 termos em `padroes-legado/` não devolveu
  nada *(card 3044 r1, triagem)*.

## Regras confirmadas

- A aba tem **três blocos**, nesta ordem: "MARGENS PADRÃO", "PLANO DE CORTE" e "CÁLCULO" *(card 3044 r1)*.
- São **13 campos**, todos com o prefixo `esq-` no `id` (ou no `name`, nos rádios), aninhados em `<label>`:
  - **MARGENS PADRÃO** — "Margem de lucro — Alumínio (%)", "Margem de lucro — Acessórios (%)",
    "Margem de lucro — Vidros (%)" e "Reserva técnica (%)";
  - **PLANO DE CORTE** — "Espessura da serra (mm)", "Medida mínima de sobra (mm)", "Perda do perfil por barra (mm)"
    e "Tamanho padrão da barra (m)";
  - **CÁLCULO** — "Folga padrão (mm)", "Arredondamento de quantidade" (rádios `esq-arredondamento`:
    "Inteiro mais próximo" = `P` e "Sempre para cima" = `C`) e "A medida digitada no orçamento é do"
    (rádios `esq-medida-referencia`: "Contramarco" = `C` e "Esquadria" = `E`) *(card 3044 r1)*.
- **Todos os campos são opcionais.** O "SALVAR" com a aba inteira vazia grava sem pedir obrigatório, e o payload
  manda `esquadrias` com 9 nulos *(card 3044 r1, CT-22)*.
- Os campos de **percentual** usam a máscara da casa, da direita para a esquerda, com 2 casas — a mesma de "Juros"
  e "Multa": digitar "7777" deixa "77,77". Eles aceitam até **999,99%**, sem trava em 100 *(card 3044 r1; o limite
  virou o CONF-04, aceito só para aquele card)*.
- Os campos de **milímetro** recusam letras, ignoram o sinal "-" e param em **4 dígitos** *(card 3044 r1)*.
- **Atenção: os campos de milímetro NÃO usam a máscara da direita para a esquerda.** Ao contrário dos percentuais,
  digitar "500" em "Folga padrão (mm)" deixa **"500,00"**, não "5,00"; "777" deixa "777,00". Quem restaura um valor
  de mm digita o número como ele é. É o mesmo comportamento visto no card 3043 r2 *(card 3044 r1, 2026-12-28,
  Matheus Nascimento — previsão errada ao restaurar a base)*.
- **O botão "SALVAR" não aceita dois cliques**: duplo clique dispara **1** POST *(card 3044 r1)*.
- Gravação bem-sucedida: aviso `data-tipo="success"` com o texto **"Parâmetros salvos com sucesso."** e resposta
  200 *(card 3044 r1)*.
- **O "FECHAR" com campo alterado pergunta** "As alterações serão perdidas. Deseja continuar?", com "CANCELAR" e
  "OK" *(card 3044 r1)*.
- **As 9 abas abrem cada uma o seu painel** — o risco das abas UIkit casadas por posição não se materializou — e as
  8 anteriores ficaram na mesma ordem, com o mesmo número de campos: Pedido 32 + 1 grade, Compras 11, Faturamento
  45 + 4 grades, Financeiro 21, E-mail 1 grade, PCP 2, Marketplace 1 grade, Aplicativo 4 *(card 3044 r1)*.
- **RN-04 / CT-19 cumprida:** gravar os valores, tirar a unidade do segmento, salvar a tela fora do segmento (o
  payload vai com `esquadrias: null`) e devolver o segmento traz os **11 valores intactos**. Salvar fora do
  segmento não apaga dado de esquadria *(card 3044 r1)*.
- **Nada do resto da tela se perde ao gravar a aba nova:** depois de 6 gravações, o payload tinha as mesmas 98
  chaves do capturado antes da primeira, com só as alterações intencionais. O e-mail de NF-e e o autorizado de XML
  cadastrados sobreviveram às duas passagens pelo segmento *(card 3044 r1, CT-20)*.
- São **10 ícones** `fas fa-circle-info` com `uk-tooltip`, 3 deles no bloco das margens, sempre **dentro do
  `<label>`, à direita do texto**. Dos 10 textos, **9 batem letra por letra** com o card; o do arredondamento veio
  "Inteiro mais próximo" no lugar do "Como o AlumiCalc" que o card pede verbatim *(card 3044 r1; virou o CONF-02,
  aceito só para aquele card)*.
- Cada bloco tem **uma frase cinza** de apoio, abaixo dos campos *(card 3044 r1)*.
- **Responsividade:** a aba fica inteira e usável em 1366×768, 768×1024, 390×844 e **360×800** — os 10 ícones
  dentro da tela, todos os campos com 30 px de altura e o rótulo que quebra em duas linhas levando o ícone colado
  ao fim do texto *(card 3044 r1, responsividade CONFORME)*.

### No banco *(card 3044 r1, 2026-12-28, consultas do testador)*

- Os dados **não** foram para `Administracao_ParametrosUnidadeNegocio`, como o card pedia: estão na tabela própria
  **`Administracao_ParametrosUnidadeNegocioEsquadrias`**, 1 para 1 com o parâmetro da unidade. O dev declarou o
  desvio no comentário de 24/12 ("foi pedido do Diogo no PR: dado de um cliente só vai em tabela própria"), e a
  busca por coluna `esq` na tabela antiga volta **vazia**. Ela fica ao lado das irmãs dos cards 3042, 3043 e 3045:
  `Almoxarifado_MateriaPrimaEsquadrias`, `Comercial_LinhaEsquadrias`, `Producao_EtapaEsquadrias`.
- **O vínculo é `IdParametroUnidadeNegocio`**, chave primária e FK para `Administracao_ParametrosUnidadeNegocio`
  com `ON DELETE CASCADE` — **não existe coluna `IdUnidadeNegocio` nesta tabela**. Consultar por unidade exige o
  join com `Administracao_ParametrosUnidadeNegocio`. (Errar isso custou uma ida e volta ao testador na r1.)
- **Os 11 campos de valor são anuláveis** (`IS_NULLABLE = YES`); só `IdParametroUnidadeNegocio`,
  `IdUsuarioCadastro` e `DataCadastro` são `NO`. Tela e banco concordam com o CT-22.
- Precisões: margens e `ReservaTecnica` `decimal(5,2)`; `EspessuraSerra`, `MedidaMinimaSobra`, `PerdaPerfilBarra` e
  `FolgaPadrao` `decimal(6,2)`; `TamanhoPadraoBarra` `decimal(5,3)`; `ArredondamentoQuantidade` e
  `MedidaReferencia` `char(1)`. **O `decimal(5,2)` das margens é o teto de 999,99% do CONF-04** — a trava é da
  estrutura, não da tela.
- **Abrir a aba sem salvar não cria linha:** a L A MASO ME (id 2) foi aberta na aba e fechada sem gravar, e a
  tabela não tem nenhuma linha para ela. É a prova em banco do CEN-09.
- **Salvar a aba vazia cria a linha com todos os valores nulos:** a unidade 147 (ALUMINIO TESTE RODRIGO LTDA) tem
  o parâmetro 119 com os 11 campos `NULL`. É a prova em banco do CT-22.
- **O script de migração** `20261222_ParametrosUnidadeNegocioEsquadrias.sql` fica em **`scripts/Modelagem/`**, na
  branch `feat/3040-Esquadrias-Cadastro` (o repositório do GCPro **não tem `main`**). Não confundir com
  `Database/Tables/Administracao/Administracao_ParametrosUnidadeNegocioEsquadrias.sql`, que é a definição espelho
  do projeto de banco. **É idempotente**, confirmado por execução: doze blocos, todos com guarda — onze
  `IF COL_LENGTH(...) IS NOT NULL → DROP COLUMN` (removem as colunas `Esquadria*` que a primeira versão criava na
  tabela antiga) e um `IF OBJECT_ID(...) IS NULL → CREATE TABLE`. Rodado uma segunda vez na homolog, devolve
  "Comandos concluídos com êxito." e não muda uma linha sequer. **Falta aplicar em produção.**

## Parâmetros que mudam o comportamento

- **O segmento da unidade de negócio** (Administração > Cadastros > Unidade de Negócio → aba "DADOS" → combo
  "Segmento") decide se a aba existe: em **ESQUADRIAS** (id 7) aparece a nona aba; em qualquer outro valor, a tela
  fica com as 8 de sempre. A troca vale **sem relogar** *(card 3044 r1)*. Ver
  `segmento-esquadrias-e-regra-de-exibicao-da-aba.md`.
- Os 13 campos da aba são, eles próprios, parâmetros do orçamento de esquadria. **O efeito deles nas telas que os
  consomem não foi medido nesta rodada** — aqui só se confirmou que gravam e releem.

## Decisões do testador

- **CONF-01 — ACEITO, só este card** (Matheus Nascimento, 2026-12-27): o campo "Tamanho padrão da barra (m)"
  (`esq-tamanho-padrao-barra`) existe na tela e **não está na RF-04** do card.
- **CONF-02 — ACEITO, só este card** (idem): o texto do ícone do arredondamento veio trocado, contra o "verbatim"
  do CV-9.
- **CONF-03 — ACEITO, só este card** (idem): o card cobra "nenhum ícone no bloco Proposta" e **esse bloco não
  existe** na aba.
- **CONF-04 — ACEITO, só este card** (idem): os percentuais aceitam até 999,99%, sem trava em 100.
- **Achado 18 — descartado** (idem): no celular, a lista "Unidade de Negócio" da tela de filtro corta o nome da
  unidade. O filtro não é desta entrega; o nome completo aparece no cabeçalho depois do "BUSCAR".

## Massa útil

- Unidade **REPUBLICA INDUSTRIA DE ESQUADRIAS DE ALUMINIOS E PVC LTDA** (id 149), segmento ESQUADRIAS, alcançável
  pelo login `admin44` — é a **única** que esse login enxerga. Terminou a rodada com os valores originais de volta,
  conferidos campo a campo: `30,00 / 25,00 / 20,00 / 5,00 / 4,00 / 300,00 / 2,00 / 6,000 / 5,00`, arredondamento
  "Sempre para cima" e medida "Contramarco" *(card 3044 r1)*.
- Pelo `admin1` chegam METALVALE (1), L A MASO ME (2) e FERNANDA AOUDE (10) — **todas "GERAL"**, boas para conferir
  a tela de quem está fora do segmento *(card 3044 r1)*.
- A **MN VARIEDADES (id 146)** está em ESQUADRIAS, ativa, no grupo MetalVale, **mas o combo da tela não a oferece a
  nenhum dos dois logins**. Não está em uso: foi só um teste *(relato do testador, card 3044 r1, 2026-12-28)*.
- **Para o CT-21 basta o `admin1`**, que alcança uma unidade de esquadrias e outras fora dele no mesmo combo: a
  **L A MASO ME (id 2)** foi posta em ESQUADRIAS e devolvida à "GERAL" na r1, com a fantasia "LOJA", o CNPJ
  11.412.278/0001-92 e a IE 310470838115 intactos *(card 3044 r1, 2026-12-28)*. **Atenção ao rótulo:** o seletor de
  unidade da barra lateral mostra as **siglas** (LOJA, FÁBRICA, BIJU) e o combo da tela mostra as **razões sociais**
  (L A MASO ME, METALVALE, FERNANDA AOUDE) — na r1 as duas foram lidas como listas diferentes, e foi isso que fez o
  CT-21 parecer impossível.
- Ficaram na base como massa de apoio, criadas na r1: a **série 944** na REPUBLICA, o local de estoque
  **"Principal"** e a administradora de cartão **"CIELO"**. A série de nota fiscal pede uma cadeia de três
  obrigatórios — vendedor, administradora de cartão e **transportadora** —, e o aviso que falta cada um é efêmero
  *(card 3044 r1)*.
- A unidade **ALUMINIO TESTE RODRIGO LTDA (id 147)** tem a aba salva inteira vazia (parâmetro 119, 11 campos nulos):
  serve para conferir como a tela lê uma linha só de nulos *(card 3044 r1)*.

## Ainda não visto

- **O efeito dos 13 parâmetros no orçamento de esquadria**: nenhuma tela que os consuma foi exercitada (fez falta:
  card 3044 r1).
- **Unidade sem segmento nenhum**: ficou fora do escopo — a regra é que não se salva unidade sem segmento *(decisão
  do testador, 2026-12-28)*. Vale saber que tentar salvar assim devolve **HTTP 500 sem nenhum aviso na tela**, com o
  registro preservado; reproduzido duas vezes e descartado por não ser caminho possível *(card 3044 r1)*.
- **A aba num celular físico**: tudo foi medido no modo dispositivo do navegador (fez falta: card 3044 r1 — sexta
  rodada seguida).
- **Se o cadastro de "Local de Estoque" com "Tipo Tabela" vazio é o que faz o combo da série não oferecer o
  "Principal"**: hipótese levantada na r1 e não testada, porque exigiria editar massa do testador. Não atrapalhou o
  CT-20 *(card 3044 r1)*.

### Fechado na r1, depois de reaberta *(2026-12-28)*

- CT-21 (isolamento entre unidades), valores padrão de unidade sem a aba salva, série de nota fiscal na REPUBLICA,
  estrutura no banco e idempotência do script: **todos medidos**. Ver "No banco" e "Massa útil".
