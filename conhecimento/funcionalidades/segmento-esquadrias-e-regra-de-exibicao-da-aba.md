# Funcionalidade — Segmento Esquadrias e regra de exibição da aba

O que a funcionalidade faz na homolog, confirmado em validações. É o ponto de partida do reteste e de todo card
que mexer na mesma área. Cada item traz a fonte: `(card NNNN rN, AAAA-MM-DD, testador)`.

Só entra o que foi visto (print, ação testada, relato do testador) e o que o testador decidiu. O que admite mais
de uma leitura entra com "(a confirmar)". Fato novo que contradiz um item: corrija o item e mantenha as duas
fontes. Seção sem fato fica vazia.

## Onde fica

- O segmento é um campo do cadastro da unidade de negócio: **Administração > Cadastros > Unidade de Negócio**,
  "+ NOVO" ou "Editar" → modal "EDITAR UNIDADE DE NEGOCIO", aba "DADOS", combo **"Segmento"**, logo abaixo de
  "Sigla" / "CPF" / "Data de Nascimento" (card 3041 r1, 2026-12-21, Matheus Nascimento).
- A tela abre pelo menu lateral; como há "Cadastros" em Administração e em Estoque, o caminho confiável é a caixa
  "Pesquisar menu…" (card 3041 r1, 2026-12-21, Matheus Nascimento).
- A regra de segmento é de back-end e, **quando o 3041 foi validado, nenhuma tela a consumia**: não havia aba
  "Esquadrias" em Matéria-Prima, Linha, Etapa nem Parâmetros - Unidade de Negócio (card 3041 r1, 2026-12-21,
  Matheus Nascimento). **Isso mudou:** as quatro telas já têm a aba, cada uma entregue no seu card — Matéria-Prima
  (3042), Linha (3043), Etapa (3045) e Parâmetros - Unidade de Negócio (3044 r1, 2026-12-27, Matheus Nascimento).
  Em todas, a aba aparece só no segmento ESQUADRIAS e a troca de segmento vale sem relogar.

## Correlação com a legado

- **SEM CORRELAÇÃO**, com o catálogo e o relato do testador: não há nenhuma ocorrência de "segmento" em
  `padroes-legado/` do qa-gcpro, nem arquivo do cadastro de Unidade de Negócio (card 3041 r1, 2026-12-21,
  Matheus Nascimento).
- A Unidade de Negócio **já existia na versão nova** antes deste card: nenhuma parte foi para a paridade.
- Legado e homolog **usam o mesmo banco**, então a linha nova de `Administracao_Segmento` passa a existir também
  para a legado. A User Story põe a legado fora do escopo e o testador decidiu não conferir lá (card 3041 r1,
  2026-12-21, Matheus Nascimento).

## Regras confirmadas

- A lista do combo "Segmento" tem, nesta ordem: `Selecione`, `GERAL` (1), `METALURGICA` (2), `VEÍCULOS` (3),
  `ALIMENTOS` (4), `JOIAS` (5), `QUÍMICA` (6) e **`ESQUADRIAS` (7)** — uma ocorrência de cada, no "+ NOVO" e no
  "Editar" (card 3041 r1, 2026-12-21, Matheus Nascimento).
- No "+ NOVO" o combo abre em **"GERAL"**; no "Editar", no segmento gravado da unidade.
- Gravar o segmento: "SALVAR" → aviso **"Atualizado com sucesso."**, `POST /Administracao/UnidadeNegocio/Atualizar`
  com resposta 200. Reabrindo, o segmento permanece e **nenhum outro campo das 4 abas muda**; a imagem da unidade
  sobrevive (card 3041 r1, 2026-12-21, Matheus Nascimento).
- "CANCELAR" com o segmento trocado não grava: ao reabrir, o valor anterior continua lá.
- O "SALVAR" da unidade manda o cadastro inteiro num `FormData` (`Nome`, `NomeFantasia`, `Sigla`, `CpfCnpj`,
  `DataNascimento`, `InscricaoEstadualRg`, `InscricaoMunicipal`, `Ativo`, endereço completo, `CodigoIbge`, `IdPais`,
  `IdSegmento`, `Emails[]`, `Telefones[]`, `imagem`) — tudo vindo de campos que a própria modal carrega do registro,
  sem campo escondido que se perca (leitura de `dist/js/areas/administracao.js`, card 3041 r1, 2026-12-21).
- O id do segmento no código é a constante `SegmentoUnidadeNegocio.Esquadrias = 7`, e a regra é
  `SegmentoUnidadeNegocioService.EhEsquadriasAsync(int idUnidadeNegocio)` — **recebe a unidade por parâmetro, não lê
  a sessão** (leitura do commit `01e42f4d`, card 3041 r1, 2026-12-21).
- O segmento "VEÍCULOS" continua com a regra própria em `ProdutoTerceiroLegendaService`
  (`IdSegmentoVeiculos = 3`, `SegmentoVeiculosAsync`): a entrega **não** a refatorou (mesma leitura).

## Parâmetros que mudam o comportamento

- Nenhum. O segmento é campo do cadastro da unidade, não parâmetro; e nenhuma tela muda de comportamento com ele
  ainda (card 3041 r1, 2026-12-21, Matheus Nascimento).

## Decisões do testador

- Responsividade dispensada neste card: ele não criou nem mudou tela, só acrescentou um valor a uma lista que já
  existia (card 3041 r1, 2026-12-21, Matheus Nascimento).
- Não conferir o reflexo do segmento novo na legado, que compartilha o banco: a User Story a põe fora do escopo
  (card 3041 r1, 2026-12-21, Matheus Nascimento).

## Massa útil

- Grupo econômico **MetalVale**, login `admin1`: alcança 4 unidades — "MN VARIEDADES" (id 146, FÁBRICA, sigla MNV),
  "BIJU", "FÁBRICA" e "LOJA".
- A **"MN VARIEDADES"** foi a unidade usada para gravar e desfazer o segmento; terminou a rodada em "GERAL", como
  estava. **Atenção:** com a sessão nela o menu lateral fica vazio ("Nenhum item encontrado") — é configuração da
  unidade, anterior a este card, e não efeito do segmento (card 3041 r1, 2026-12-21, Matheus Nascimento).
- A unidade **"ALUMINIO TESTE"**, citada no comentário de entrega do dev, é do grupo "GCPro Demonstração" e **não é
  alcançável** pelo `admin1`.

## Ainda não visto

- ~~O comportamento de uma unidade **dentro do segmento Esquadrias** nas telas de Matéria-Prima, Linha, Etapa e
  Parâmetros~~ — **visto**: a REPUBLICA INDUSTRIA DE ESQUADRIAS (id 149), pelo login `admin44`, serviu às quatro
  telas (cards 3042, 3043, 3044 e 3045). A "MN VARIEDADES", que o 3041 usou, continua sem menu liberado e o combo
  dos Parâmetros não a oferece (card 3044 r1, 2026-12-27, Matheus Nascimento).
- A **idempotência do script** `20261221_SegmentoEsquadrias.sql` rodado duas vezes: depende de acesso ao banco
  (fez falta: card 3041 r1). Por leitura, ele tem guarda de nome/id e só insere se o id 7 não existir.
- Regressão do segmento **"VEÍCULOS"** na tela de legenda de produto de terceiro: não há unidade nesse segmento na
  base alcançável (fez falta: card 3041 r1).
- Se o id 7 está livre em **produção** — é a falha FAL-01 deste card.
