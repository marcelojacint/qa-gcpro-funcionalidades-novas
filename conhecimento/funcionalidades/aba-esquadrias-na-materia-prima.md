# Funcionalidade — aba Esquadrias no cadastro de Matéria-Prima

O que a funcionalidade faz na homolog, confirmado em validações. É o ponto de partida do reteste e de todo card
que mexer na mesma área. Cada item traz a fonte: `(card NNNN rN, AAAA-MM-DD, testador)`.

## Onde fica

- Estoque > Cadastros > Matéria-Prima. A janela "CADASTRAR / EDITAR / VISUALIZAR MATÉRIA-PRIMA" ganhou barra de
  abas: "DADOS" (ativa ao abrir) e "ESQUADRIAS" (sempre em último) *(card 3042 r1, 2026-12-21, Matheus Nascimento)*.
- A aba só aparece em unidade de negócio do segmento **ESQUADRIAS** (Administração > Unidade de Negócio, campo
  "Segmento", `ddlSegmento`). Fora dele a janela não tem barra de abas nenhuma *(card 3042 r1)*.
- Unidades usadas no teste: **REPUBLICA INDUSTRIA DE ESQUADRIAS** (id 149, alcançada pelo `admin44`, menu completo)
  e **MN VARIEDADES** (grupo MetalVale, `admin1` — nessa o menu lateral fica vazio, "Nenhum item encontrado", e a
  tela só se alcança pela URL `/Estoque/MateriaPrima`) *(card 3042 r1)*.
- Grid, filtros e mensagens da tela não mudaram: "DESCRIÇÃO · TIPO MATÉRIA-PRIMA · SITUAÇÃO · AÇÕES", com
  "Total: N registro(s)" *(card 3042 r1)*.

## Correlação com a legado

- Funcionalidade **NOVA**: nenhuma parte é troca de tela. Três partes ficaram `COM CORRELAÇÃO` apenas como
  contexto (o cadastro de matéria-prima em si, a regra por unidade e a não regressão da tela) *(card 3042 r1)*.
- O `qa-gcpro` **não tem** `padroes-legado/materia-prima.md` — o catálogo da legado não cobre esta tela. O
  `tipo-de-materia-prima.md` de lá é outra tela (card 296) *(card 3042 r1)*.

## Regras confirmadas

- **Quais campos aparecem** depende de "Usa no módulo de esquadrias" (`esq-tipo-item`): "Não usa" → nenhum campo,
  só o texto cinza "Este item não entra no cálculo de esquadrias."; "Perfil" → Código, Linha, Peso (kg/m),
  Método de preço, Tamanho da barra (m), Preço da barra (R$), Cor; "Acessório" → Código, Linha, Preço unitário,
  Cor; "Vidro" → Espessura, Preço por m² *(card 3042 r1)*.
- **Método de preço** são dois rádios, "Kilo" (marcado ao abrir) e "Barra". Com "Kilo" aparece o auxiliar
  "Equivale a R$ … por kg" embaixo do preço; com "Barra" o auxiliar some. "Tamanho da barra" e "Preço da barra"
  seguem visíveis e editáveis nos dois *(card 3042 r1)*.
- **A conversão por kg** é exata: 1,5 kg/m × 6 m e R$ 90,00 dão "Equivale a R$ 10,00 por kg" *(card 3042 r1)*.
- **Fora do segmento a aba não é renderizada**, não é escondida: a modal não traz `.uk-tab` nenhuma nem vestígio
  dos campos no HTML, e por isso os combos de linha e de cor nem são carregados *(card 3042 r1)*.
- **Tirar e recolocar o segmento não perde dado:** com a unidade em GERAL a aba some na hora, **sem relogar**;
  salvar a matéria-prima nesse estado devolve "Matéria-prima atualizada com sucesso." e, devolvido o segmento,
  os oito valores continuam lá *(card 3042 r1)*.
- **A aba é opcional:** cadastrar sem tocar nela grava normalmente ("Matéria-prima cadastrada com sucesso."), sem
  nenhum obrigatório vindo da aba *(card 3042 r1)*.
- **Código**: `maxlength=50`; aceita acentos, "ç" e apóstrofo; grava em maiúsculas — convenção da própria tela, já
  que `form-nome` (aba Dados) e `esq-codigo` têm os dois `text-transform: uppercase` *(card 3042 r1)*.
- **Mesmo Código + mesma Linha em duas matérias-primas é aceito** por enquanto, sem aviso de duplicidade
  *(card 3042 r1, declarado pelo dev no card)*.
- **Numéricos**: peso e tamanho da barra são campos livres (aceitam vírgula, sem máscara) e voltam reformatados com
  três casas ("1,5" → "1,500"); preço tem máscara de moeda ("123456" → "1.234,56"); letras não entram; o sinal "-"
  é ignorado; o peso corta em "9999999" *(card 3042 r1)*.
- **Visualizar** mostra os campos preenchidos e travados (inputs `readonly`, selects e rádios `disabled`), com
  "FECHAR" como único botão *(card 3042 r1)*.
- **Nove ícones de ajuda** `fas fa-circle-info` com `uk-tooltip`, um por campo, à direita do rótulo, com os textos
  do card palavra por palavra. O texto cinza de Código, Linha, Cor e Espessura foi removido *(card 3042 r1)*.
- **Travas de exclusão**, todas com confirmação antes e mensagem própria:
  - Linha em uso na aba: "Existe uma Matéria-Prima vinculada à esta linha, verifique." (a crase é indevida —
    OBS-01 do card 3042 r1);
  - Banho em uso na aba: "Existe uma matéria-prima vinculada a este banho, verifique.";
  - Matéria-prima com movimentação: "Existe um estoque vinculado a esta materia prima, verifique." — a trava é
    pelo **histórico de movimentação**, não pelo saldo: estornar a entrada não a solta;
  - Tipo de matéria-prima em uso: "Existe uma materia prima vinculada à este tipo de materia prima, verifique."
  *(card 3042 r1)*.
- **Excluir matéria-prima com dados na aba funciona** ("Matéria-prima excluída com sucesso."), e a linha
  complementar sai junto: depois disso a Linha e o Banho que ela usava passam a excluir sem reclamar
  *(card 3042 r1)*.
- **Nome duplicado** continua barrado: "Ja existe uma materia prima cadastrada com a descricao informada,
  verifique." — sem acentos, pré-existente *(card 3042 r1)*.
- **Obrigatórios do cadastro** (aba Dados, pré-existentes): "O preenchimento do campo “Descrição” é obrigatório.",
  depois "Tipo de matéria-prima", "Unidade de compra" e "Unidade de utilização". O formulário rotula o campo como
  **"Nome"** e a mensagem o chama de **"Descrição"** — divergência anterior a este card *(card 3042 r1)*.
- **O estoque por unidade é criado junto com o cadastro** (Estoque > Estoque, filtro "Tipo" = "MATÉRIA PRIMA"),
  zerado, com a ação "POR LOCAL" *(card 3042 r1)*.
- **Responsividade:** a janela com a aba é usável inteira em 1366×768, 768×1024 e 390×844. No tablet e no celular o
  modal fica mais alto que a janela e o rodapé ("FECHAR"/"SALVAR") se alcança rolando o próprio modal
  *(card 3042 r1)*.

## Parâmetros que mudam o comportamento

- **Segmento da unidade de negócio** (Administração > Unidade de Negócio → "Segmento"): "ESQUADRIAS" faz a aba
  aparecer; qualquer outro valor ("GERAL") faz a janela voltar a não ter abas. O efeito é imediato, sem relogar
  *(card 3042 r1)*.

## Decisões do testador

<!-- Nada decidido ainda nesta área: o CONF-02 do card 3042 r1 está pendente. -->

## Massa útil

- Unidade **REPUBLICA INDUSTRIA DE ESQUADRIAS** (id 149), alcançada pelo login `admin44`, segmento ESQUADRIAS,
  menu completo. Era a única unidade desse login *(card 3042 r1)*.
- A unidade começou **sem nenhum** tipo de matéria-prima, linha ou banho — sem isso não se cria matéria-prima,
  porque o tipo é obrigatório. A massa do teste foi criada na hora *(card 3042 r1)*.
- Ficaram na homolog, do teste: matéria-prima **"QA MP DUPLO MINÚSCULO"** (inativa, saldo 0, com duas
  movimentações avulsas de teste — não pode ser excluída) e o tipo **"QA ESQUADRIAS 3042"** (preso por ela).
  Servem de massa pronta para quem retestar *(card 3042 r1)*.

## Ainda não visto

- A tabela complementar no banco, as FKs para `Comercial_Linha` e `Comercial_Banho`, as três procedures e a
  idempotência do script (fez falta: card 3042 r1 — o agente não tem acesso ao banco).
- O POST forjado com campos de esquadria fora do segmento (fez falta: card 3042 r1 — fora do olhar do usuário, por
  decisão do time).
- O estoque **em mais de uma unidade**: o `admin44` alcança só a REPUBLICA, e o filtro "Unidade de Negócio" da tela
  de Estoque só lista essa (fez falta: card 3042 r1).
- A aba "ESQUADRIAS" do cadastro de **Linha** (Comercial > Desenv. de Produtos > Linha) já está na homolog, com
  `esq-perfil-contramarco`, `esq-desconto-largura`, `esq-desconto-altura`, `esq-acrescimo-arremate`, rádios de
  margem e `esq-margem-lucro`: é a Task 3 (#3043), ainda *Active* no Azure, e não foi testada *(card 3042 r1)*.
