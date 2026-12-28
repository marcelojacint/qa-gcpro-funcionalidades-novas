# Funcionalidade — aba Esquadrias na Etapa

O que a funcionalidade faz na homolog, confirmado em validações. É o ponto de partida do reteste e de todo card
que mexer na mesma área. Cada item traz a fonte: `(card NNNN rN, AAAA-MM-DD, testador)`.

Só entra o que foi visto (print, ação testada, relato do testador) e o que o testador decidiu. O que admite mais
de uma leitura entra com "(a confirmar)". Fato novo que contradiz um item: corrija o item e mantenha as duas
fontes. Seção sem fato fica vazia.

## Onde fica

- **PCP > Produção > Etapa** (`https://homolog.gcpro.com.br/PCP/Etapa`), no "+ Novo" e no "Editar" da linha: a
  janela ganhou a barra de abas **"Dados" | "Esquadrias"**, com "Esquadrias" em último lugar nas duas
  (card 3045 r1, 2026-12-24, Matheus Nascimento).
- A aba só é renderizada quando a **unidade do login** está no segmento ESQUADRIAS. Fora do segmento a janela não
  tem a barra de abas nem nenhum campo do bloco, no "+ Novo" e no "Editar" (card 3045 r1, 2026-12-24, relato do
  testador). A barra volta **na reabertura da janela**, sem relogar e sem F5, assim que o segmento é devolvido à
  unidade.
- A grid de Etapa **não** ganhou coluna de ordem nem de peso: continua com Etapa, Posto, Custo, Descrição,
  Situação e Ações (card 3045 r1, 2026-12-24, Matheus Nascimento).
- A tela não tem "Visualizar": as ações da linha são `abrirEditar(id)` e `excluir(id)`.

## Correlação com a legado

- **NOVA**, sem nenhuma parte de troca de tela: a tela de Etapa já era a nova antes deste card, e a paridade dela
  nunca foi validada no qa-gcpro; não existe `padroes-legado/etapa.md` (card 3045 r1, 2026-12-24, triagem
  confirmada). Três partes têm correlação **de contexto**, registrada e não usada como oráculo: a ordenação das
  etapas da ficha técnica, a própria tela de Etapa e os combos de etapa das telas vizinhas.

## Regras confirmadas

- Os três campos da aba, com o texto literal: **"Ordem no acompanhamento"** (`maxlength=3`, só dígitos),
  **"Peso no acompanhamento (%)"** (`data-rules="percentual"`, duas casas, teto em 999,99) e a caixa
  **"Marcada na obra"**.
- A frase cinza do topo: "Preencha quando esta etapa tiver de aparecer no painel de andamento da gerência. Etapa
  sem peso não entra no painel."
- Dois ícones de ajuda, à direita do rótulo. No peso: "Quanto esta etapa vale no percentual do item. A soma dos
  pesos de todas as etapas tem de fechar 100%." Na caixa: "Desmarcada, a etapa é marcada sozinha pela Baixa da
  Ficha de Produção, com a data da baixa. Marcada, ela é preenchida à mão na tela de Acompanhamento, que grava
  data, hora e usuário."
- A frase cinza abaixo da caixa troca com ela: marcada → "Vai ser marcada à mão na tela de Acompanhamento.";
  desmarcada → "Vai ser marcada pela Baixa da Ficha de Produção."
- **Medidor da soma**, que recalcula ao vivo enquanto se digita: "Soma dos pesos: 100%" em verde com ícone de
  check quando fecha; "Soma dos pesos: 110% (sobram 10%)" ou "(faltam 40%)" quando não. O atributo
  `data-soma-outras` traz a soma das demais etapas.
- **Formato dos campos:** a ordem só aceita dígitos ("ab-7c9" → "79") e corta em 3 ("12345" → "123"); o peso
  tem teto em 999,99 ("9999999" → "999,99"); peso 0 e peso 100 são aceitos.
- **A máscara do peso só age com 3 dígitos ou mais**, não da direita para a esquerda em qualquer tamanho:
  "12" fica 12% e "50" fica 50% (comprovado pelo medidor da soma), enquanto "225" → "2,25", "2500" → "25,00" e
  "10000" → "100,00". A regra é a `percentual` da classe de regras compartilhada do `pcp.js`
  (`hi.formatar` → `(+C).toFixed(2).replace(".", ",")` ao carregar valor sem vírgula), da plataforma — **não é
  deste card** (card 3045 r3, 2026-12-28; na r1 e na r2 o catálogo dizia só "o peso formata sozinho", o que fez a
  previsão da r3 errar).
- **Os três campos são opcionais:** salvar sem tocar na aba grava a etapa normalmente, e apagar ordem e peso de
  uma etapa preenchida grava vazio, sem mensagem de obrigatório.
- **Os valores valem por grupo econômico, não por unidade** — a Etapa não tem unidade, o cliente vem pelo Posto
  (comentário de entrega do dev no card 3045, id 3415878, 2026-12-24).
- **O aviso da soma depende do peso da etapa que está sendo salva**, não da soma: salvando uma etapa **com** peso,
  sai "A soma dos pesos está em NN%. O painel só mostra o percentual certo com a soma em 100%." junto do toast de
  sucesso, mesmo sem abrir a aba; salvando uma etapa **sem** peso, o aviso não sai, ainda que a soma esteja fora
  de 100%. O testador decidiu que **deve avisar sempre** (card 3045 r1, 2026-12-24) — é a FAL-01 da rodada.
- A soma fora de 100% **nunca impede** o salvamento, em nenhum dos casos medidos (60%, 110%, 135%).
- **Mensagens da tela, literais:** "A etapa foi cadastrada com sucesso.", "A etapa foi editada com sucesso.",
  "A etapa foi excluída com sucesso.", "O preenchimento do campo “Nome da Etapa” é obrigatório.", o mesmo para
  "Posto" e "Custo", "Já existe uma etapa cadastrado com a descrição informada, verifique." (o `POST
  /PCP/Etapa/Inserir` responde 400 e a tela trata no toast), "Deseja realmente excluir esta etapa?" na
  confirmação, "Existe um banho vinculado à esta etapa, verifique." e "Existe um complemento vinculado à esta
  etapa, verifique." nas travas de exclusão. As quatro mensagens de trava têm **crase indevida** em "à esta",
  vinda de antes da entrega; o card manda preservá-las (RN-06), então não é achado deste card.
- O nome da etapa corta em **50 caracteres**.
- **Duplo clique em "Salvar" grava uma vez só** — um `POST` e uma linha na grid. O dev corrigiu isso antes da
  entrega; no card irmão 3043 o mesmo duplo clique criava duas linhas (FAL-01 de lá).
- O **dado sobrevive à saída do segmento**: tirando o segmento da unidade, salvando a etapa sem mexer em nada e
  devolvendo o segmento, ordem, peso e marcação continuam os mesmos (card 3045 r1, 2026-12-24, relato do
  testador).
- Os **combos de etapa das telas vizinhas não mudaram**: a etapa com peso e marcada aparece neles como qualquer
  outra, em Etapa Banho, Etapa Complemento, Serviço, Acompanhamento de Produção, Relatório de Ocorrência, Produto
  de Terceiro, Relatório de Ficha Técnica, Parâmetros da Unidade de Negócio (campo "Etapa final") e Referência.
- O `POST /PCP/Etapa/Atualizar` ficou **pendente por mais de 40 s** uma vez em sete gravações, com o "Salvar"
  desabilitado e sem mensagem, embora os valores tivessem sido gravados; não se reproduziu (FAL-02 do card 3045
  r1, registrada para o dev revisar).
- **Limite de espera de 30 s no "Salvar" da Etapa**, entregue na r3 (commit `f142b79a`, 2026-12-28) e a correção
  da r1/r2 FAL-02. O `$.ajax` do "Salvar" leva `timeout: 3e4`; estourado, o `.fail` trata o `"timeout"` **antes**
  do "Erro ao salvar." e devolve, com o texto literal: "O sistema não respondeu em 30 segundos. Feche a janela,
  clique em Buscar e confira se a etapa foi gravada antes de salvar de novo." (toast `warning`). Medido na r3:
  aviso aos 30,04 s na edição e aos 30,07 s no cadastro; o `.always` reabilita o mesmo botão e zera a guarda do
  duplo clique, de modo que o "Salvar" volta a funcionar; a janela **fica aberta** com o que foi digitado (só o
  `.done` a fecha); um clique retém **um** pedido só; e, liberado o caminho, o clique seguinte gravou em 1,68 s.
  Vale no cadastro e na edição, em qualquer segmento — é um caminho só para `Inserir` e `Atualizar`.
- **Como medir o limite sem envolver o servidor:** a homolog responde em ~3 s, então o limite não dispara
  sozinho. Segurar o `POST` dentro do navegador (`page.route` que nunca resolve) mede a metade do cliente sem que
  nada saia da máquina — foi o método aprovado pelo testador na r3. Ele **não** cobre o caso da r1, em que o
  servidor recebeu e gravou; isso continua por medir.

- **Aviso da soma ao salvar**, corrigido na r2: salvar uma etapa com a soma do grupo diferente de 100% devolve,
  junto do toast de sucesso, "A soma dos pesos está em NN%. O painel só mostra o percentual certo com a soma em
  100%." Sai também quando a etapa salva fica **sem peso** — o gatilho é a soma do grupo, não o peso da própria
  etapa. Com a soma em exatamente 100%, com peso ou sem peso, **não** sai (card 3045 r2, 2026-12-27, medido nas
  quatro condições).
- **Fora do segmento o aviso não vaza:** salvar uma etapa com a unidade em outro segmento, com a soma do grupo em
  96%, devolve só "A etapa foi editada com sucesso." (card 3045 r2, 2026-12-27).
- **A aba acompanha o segmento na mesma sessão:** tirado o segmento, a reabertura de "Editar" já vem sem a barra
  de abas e sem nenhum elemento `esq-` no HTML; devolvido, a barra "DADOS | ESQUADRIAS" volta na reabertura
  seguinte — sem relogar e sem F5 (card 3045 r2, 2026-12-27).
- **Travas de exclusão da etapa**, com os textos literais (a concordância é do produto, não erro de transcrição):
  "Existe uma referência vinculado à esta etapa, verifique." e "Existe um complemento vinculado à esta etapa,
  verifique." A confirmação que vem antes é "Deseja realmente excluir esta etapa?", com os botões **"CANCELAR"** e
  **"EXCLUIR"** — não "OK" (card 3045 r1 e r2).
- **A trava por passo de execução não é alcançável pela tela:** o combo de etapa do passo (`pe-etapa`, em
  Referência → "Ficha Técnica" → "Passos de execução") só oferece as etapas já vinculadas à referência pela aba
  "Etapas", de modo que toda etapa com passo tem também referência e a trava da referência dispara primeiro
  (card 3045 r2, 2026-12-27).
- **Vincular uma etapa pela aba "Etapas" da referência cria sozinho um passo de execução** com essa etapa, ordem 1
  (card 3045 r2, 2026-12-27).
- **A grid de Etapa filtra pelo grupo econômico; os combos de etapa de outras telas, não.** Vista do grupo
  MN VARIEDADES, a grid traz 147 etapas e nenhuma "QA ETAPA 3045"; os combos de Relatório de Ficha Técnica,
  Produto de Terceiro e da aba "Etapas" da Referência trazem 175 ou 176, com as etapas de toda a base e quatro
  "CORTE" — é o AC-01, não é deste card (card 3045 r2, 2026-12-27).
- **O banco, medido na r3** (card 3045 r3, 2026-12-28, consultas rodadas pelo testador): a entrega **não** pôs
  três colunas em `Producao_Etapa`, como o CV-1 dizia; criou a tabela `dbo.Producao_EtapaEsquadrias`, 1 para 1 com
  a etapa, em 2026-12-23 14:17:06. Colunas: `IdEtapa` INT NOT NULL, `OrdemAcompanhamento` SMALLINT **NULL**,
  `PesoAcompanhamento` DECIMAL(5,2) **NULL**, `MarcadaObra` BIT NOT NULL, mais a auditoria
  (`IdUsuarioCadastro`, `DataCadastro` obrigatórios; `IdUsuarioUltimaAlteracao`, `DataUltimaAlteracao` anuláveis).
  **Nenhum trigger.** PK `Producao_EtapaEsquadrias_PK`, clusterizada e única por `IdEtapa` — é o que garante o
  1 para 1. FK `Producao_Etapa_Producao_EtapaEsquadrias_FK1` para `Producao_Etapa.IdEtapa` com
  **ON DELETE CASCADE** e `NO_ACTION` no update.
- O `DECIMAL(5,2)` da coluna do peso é o que explica o teto de **999,99** visto no campo da tela.
- **Os vazios da aba vão ao banco como `NULL`, nunca como zero** (card 3045 r3, 2026-12-28): a etapa salva sem peso
  fica com `PesoAcompanhamento` NULL, e a salva sem ordem nem peso fica com os dois NULL.
- O script `20261223_EtapaAcompanhamentoEsquadrias.sql` está em **`scripts/Modelagem/`, fora da `main`** (a pasta
  da main para no `20261207`): ele vem dos commits do card, PR 755, e foi lido no commit `f142b79a`. É
  **idempotente** — três `DROP COLUMN` guardados por `IF COL_LENGTH('dbo.Producao_Etapa', ...) IS NOT NULL` (resto
  da primeira versão, que criava as colunas em `Producao_Etapa`) e o `CREATE TABLE` guardado por
  `IF OBJECT_ID('dbo.Producao_EtapaEsquadrias', 'U') IS NULL`, com a PK e a FK dentro dele; não há DDL solta.
  Rodado uma segunda vez na homolog em 2026-12-28 11:35:31: "Comandos concluídos com êxito.". Cópia em
  `validacoes/3045-aba-esquadrias-na-etapa/r3-2026-12-28-matheus-nascimento/anexos-dev/`.
- Funções da tela, úteis ao próximo reteste: `abrirEditar(<id>)`, `excluir(<id>)` nas ações da linha, e o
  "BUSCAR" sem filtro traz o grupo inteiro.

## Parâmetros que mudam o comportamento

- O **segmento da unidade de negócio** (Administração > Cadastros > Unidade de Negócio → "Editar" → aba "DADOS" →
  combo "Segmento"): só com **ESQUADRIAS** (id 7) a aba aparece. É o único parâmetro que muda esta tela. Ver
  [segmento-esquadrias-e-regra-de-exibicao-da-aba.md](segmento-esquadrias-e-regra-de-exibicao-da-aba.md).

## Decisões do testador

- O aviso da soma **deve sair sempre** que a soma diferir de 100%, inclusive quando a etapa salva fica sem peso
  (card 3045 r1, 2026-12-24, Matheus Nascimento) — virou a FAL-01.
- O salvamento que ficou sem resposta, mesmo sem reprodução, **vai como falha para o dev revisar** (card 3045 r1,
  2026-12-24, Matheus Nascimento) — virou a FAL-02.
- A r1 FAL-02 **persiste na r2, sem reprodução** (card 3045 r2, 2026-12-27, Matheus Nascimento): o dev não mexeu no
  código e a publicação da homolog que ele aponta (10:20–10:31 de 24/12) não bate com a janela do travamento, que
  os prints da r1 põem entre 09:49:30 e 10:22:50, perto do começo dessa faixa.
- Os testes que gravam foram liberados de uma vez, pela tabela inteira (card 3045 r2, 2026-12-27).
- A r1/r2 **FAL-02 está corrigida** na r3 (card 3045 r3, 2026-12-28): o limite de 30 s dispara, avisa com o texto
  literal, devolve o botão, mantém a janela aberta, não reenvia o pedido e o clique seguinte grava.
- O limite de 30 s pode ser medido **segurando o `POST` dentro do navegador**, já que a homolog responde em ~3 s
  (card 3045 r3, 2026-12-28, Matheus Nascimento) — extensão da regra C35 do `navegador.md`.

## Massa útil

- Unidade **REPUBLICA INDUSTRIA DE ESQUADRIAS**, login `admin44` / `123`, usuário `ADM_PROD_44`. É a única
  unidade que esse login enxerga, e o único posto do grupo é **CORTE**.
- Etapas na homolog ao fim da rodada: **CORTE** (id 252, ordem 1, peso 100,00, marcada na obra — restaurada ao
  valor de antes da rodada), **QA ETAPA 3045 A** (id 253, ordem 2, sem peso, marcada; vinculada ao banho "QA BANHO
  3043"), **QA ETAPA 3045 B** (ordem 3, sem peso, marcada; vinculada ao complemento "RETOQUE") e
  **QA ETAPA 3045 C** (sem ordem nem peso, desmarcada).
- Banho **QA BANHO 3043** e complemento **RETOQUE** servem para exercer as travas de exclusão.
- Referência **QA REFERENCIA 3045 R2** (id 46291), criada na r2 e **mantida na base de propósito**: ela serve ao
  combo da aba "Etapas", à trava de exclusão por referência e aos passos de execução. Está vinculada à
  **QA ETAPA 3045 C** e tem a ficha técnica id 60068 (sem cor, sem complemento), com um passo de execução. A
  "QA REFERENCIA 3045" da r1 tinha sido apagada e precisou ser refeita na r2, o que custou boa parte da rodada —
  por isso esta fica.
- Categoria **QA CATEGORIA 3045** (catálogo QA CATALOGO 3043), também mantida: o campo "Categoria" da referência é
  obrigatório e a base não tinha nenhuma.
- **Antes de excluir a QA ETAPA 3045 C**, desvincule-a da referência 46291, senão a trava barra.
- **Para achar a QA REFERENCIA 3045 R2 no "BUSCAR" da Referência, ponha "Comercializável" em "Todos".** O filtro
  nasce em "Sim" e a referência de teste é "Não", então a busca devolve "Nenhum registro encontrado." e parece
  que a massa sumiu (card 3045 r3, 2026-12-28 — custou tempo da rodada). A linha usa
  `onclick="abrirEdicao(46291)"`; a Unidade de Negócio usa `button[data-action="editar"][data-id="149"]`.
- O grupo econômico da REPUBLICA tem **uma unidade só** ("Total: 1 registro(s)" em Administração > Unidade de
  Negócio com o `admin44`). O `admin1` / `ADM_PROD_1` fica em outro grupo, **MN VARIEDADES** (BIJU, FÁBRICA,
  LOJA), nenhuma com o segmento ESQUADRIAS — por isso não há como comparar a mesma etapa em duas unidades do
  mesmo grupo.

## Ainda não visto

- A **mesma etapa vista de duas unidades do mesmo grupo econômico**: não há massa para isso (ver "Massa útil").
  Medir exigiria criar uma segunda unidade com o segmento ESQUADRIAS (fez falta: card 3045 r1, r2 e r3).
- O **celular físico**: só a emulação foi medida (fez falta: card 3045 r1, r2 e r3). A emulação da r3 cobriu
  7 estados × 3 tamanhos (1366×768, 768×1024 e 390×844), inclusive o aviso de 30 s sobre a janela aberta, tudo
  CONFORME.
- O **caso da r1 FAL-02 pelo lado do servidor**: na r1 o `POST` ficou pendente mais de 40 s e **os valores foram
  gravados**. O limite de 30 s só trata o cliente — a janela do servidor que recebeu e gravou sem responder segue
  sem medir, e o `c01a` (ler o log do Application Insights) não foi feito pelo dev, por falta de acesso
  (card 3045 r3, 2026-12-28).
- O **painel de andamento da gerência** em si, que consome ordem, peso e a marcação: não há tela dele nesta
  entrega, então o efeito dos três campos ainda não foi visto (fez falta: card 3045 r1).
