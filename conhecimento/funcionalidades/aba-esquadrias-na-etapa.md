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
- **Formato dos campos:** o peso formata sozinho ("225" → "2,25"; "10000" → "100,00"); a ordem só aceita dígitos
  ("ab-7c9" → "79") e corta em 3 ("12345" → "123"); o peso tem teto em 999,99 ("9999999" → "999,99"); peso 0 e
  peso 100 são aceitos.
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
- O grupo econômico da REPUBLICA tem **uma unidade só** ("Total: 1 registro(s)" em Administração > Unidade de
  Negócio com o `admin44`). O `admin1` / `ADM_PROD_1` fica em outro grupo, **MN VARIEDADES** (BIJU, FÁBRICA,
  LOJA), nenhuma com o segmento ESQUADRIAS — por isso não há como comparar a mesma etapa em duas unidades do
  mesmo grupo.

## Ainda não visto

- O **banco**: o CV-1 do card falava em três colunas anuláveis em `Producao_Etapa`, mas o dev entregou a tabela
  própria **`Producao_EtapaEsquadrias`**, 1 para 1 com a etapa, pelo script
  `20261223_EtapaAcompanhamentoEsquadrias.sql` — aplicado em homologação e **ainda não em produção**. A conferência
  das colunas anuláveis, do trigger e da idempotência precisa ser refeita contra essa tabela (fez falta: card 3045
  r1 e r2 — na homolog quem roda consulta é o testador).
- A **mesma etapa vista de duas unidades do mesmo grupo econômico**: não há massa para isso (ver "Massa útil").
  Medir exigiria criar uma segunda unidade com o segmento ESQUADRIAS (fez falta: card 3045 r1 e r2).
- O **celular físico**: só a emulação foi medida (fez falta: card 3045 r1 e r2).
- O **painel de andamento da gerência** em si, que consome ordem, peso e a marcação: não há tela dele nesta
  entrega, então o efeito dos três campos ainda não foi visto (fez falta: card 3045 r1).
