---
name: qa-responsividade
description: >-
  QA de responsividade do GCPro, só na homolog: confere se a tela nova continua usável numa janela menor
  (1366×768), no tablet (768×1024) e no celular (390×844) — nada fora de alcance, coberto, cortado sem como
  ler, modal sem rolagem — e registra o defeito só visual (botões desalinhados, encostados, empilhados de
  jeito estranho) como ajuste visual, que também volta o card. Grava responsividade.md na pasta da validação, e os itens entram no
  relatorio-dev.md que vai para o comentário do Azure. Use SEMPRE no encerramento da qa-funcionalidade-nova (ela
  chama esta skill), e também quando alguém neste repositório pedir para conferir, testar ou retestar a
  responsividade, o modo celular, tablet ou dispositivo, uma janela menor ou "como a tela fica no celular" de um
  card ou tela do GCPro — mesmo sem usar a palavra "responsividade".
---

# Responsividade — GCPro, só na homolog

A pergunta é uma só: **quem usa a tela nova num notebook, num tablet ou no celular consegue fazer tudo o que faz
na tela grande?** A legado não entra: ela também quebra no celular e não serve de referência. Por isso a
responsividade saiu da paridade e virou esta skill (VictorMsL com o gestor, 2026-10-29; marcelojacint avisado).
Esta cópia vem do qa-gcpro e serve às funcionalidades novas: quem chama é a `qa-funcionalidade-nova`, no
encerramento, para as telas que a funcionalidade criou ou mudou.

O que a skill entrega: o `responsividade.md` na pasta da rodada, com os **problemas** (o usuário não consegue
fazer algo, ou só com esforço) e os **ajustes visuais** (a tela fica mal acabada, mas dá para usar). Os dois
voltam o card *(VictorMsL, 2026-11-03, card 221 r3)* e entram no `relatorio-dev.md` da
validação da funcionalidade, depois dos itens dela, na mesma numeração.

As regras do repositório valem aqui também (CLAUDE.md): `git fetch` antes de começar, cada um na própria pasta,
commit só dos próprios arquivos. "Decisões do time" (`conhecimento/_geral.md` e, herdadas, as do `padroes-legado/_geral.md` do qa-gcpro) também — em especial "O teste é
pelo olhar do usuário".

## 1. Abrir

**Chamada pela `qa-funcionalidade-nova`** (encerramento, passo 2): a pasta da rodada já existe.

```
python .claude/skills/qa-responsividade/scripts/iniciar_responsividade.py --pasta <pasta da rodada>
```

**Sozinha** ("confere a responsividade do card 230"): o script usa a rodada mais recente do testador para o card,
ou cria a r1 se não houver nenhuma.

```
python .claude/skills/qa-responsividade/scripts/iniciar_responsividade.py --card <N> --tela "<nome>" [--homolog <url>]
```

O JSON diz a ação: `criada` (comece), `retomada` (leia o `responsividade.md`, diga em uma linha onde parou e
continue) ou `encerrada` (pergunte se é para complementar — volte o Status para EM ANDAMENTO — ou se o card voltou
do dev, e aí é rodada nova, aberta pela `qa-funcionalidade-nova`). `rodada_anterior` preenchido é reteste: veja a seção Reteste.

**Modo.** O da validação, se ela chamou: no `navegador` você opera a homolog — leia
[references/navegador.md](references/navegador.md) antes da primeira medição. No `prints`, o testador opera e
manda os prints. Sozinha, pergunte, como a `qa-funcionalidade-nova` pergunta.

## 2. O que conferir

**Estados** — os que a tela tem: a tela inicial; a busca com resultado (grid cheia, com as ações da linha); o
"+ NOVO" com cada aba; o "Visualizar" com cada aba; o "Editar" com cada aba; **cada modal com ação**, no
"Visualizar" e no "Editar" (no 230, o modal dos passos tinha lixeira e "+" só no "Editar", e foi ali que eles
saíram da tela no celular); as confirmações.

**Tamanhos** — 1366×768 (notebook), tablet 768×1024 (em pé) e celular 390×844. São os tamanhos mais usados, e o
teste é neles: **não varra largura por largura**. Defeito visto de passagem em outra largura só vira achado se um
aparelho comum cair nela (ex.: 820×1180, o iPad Air, já com o menu lateral aberto a partir de 770 px). Numa faixa
estreita sem aparelho comum, diga isso no achado e recomende descartar. *(C34 do qa-gcpro, trazida em 2026-12-28:
222 r2 e r3, 223 r2 e 224 r1, VictorMsL — "é mais futuro pegar as resoluções mais usadas e testar nelas")*
Se o testador trouxer outro
(ex.: 440×956, o celular do testador no 230), entra também.

Monte o Checklist com uma linha por estado e tamanho antes de começar, e diga numa linha quantos itens deu
("6 estados × 3 tamanhos = 18 itens").

**Em cada estado e tamanho:**

- a página não rola para o lado escondendo alguma coisa;
- todo campo, coluna e botão está alcançável — na tela, ou com a rolagem da própria área (grid que rola dentro
  do quadro vale);
- dentro do modal, o conteúdo cabe no diálogo ou rola dentro dele; linha que sai da borda do modal e só se
  alcança rolando o fundo do modal não vale;
- nada fica por cima de botão ou campo impedindo o clique;
- o texto aparece inteiro, ou há como lê-lo (quebra de linha, tooltip, o detalhe);
- na lista, a opção mais longa também aparece inteira depois de escolhida, não só a que vem marcada: escolha-a e olhe o print, sem salvar;
- os botões do rodapé do modal estão alcançáveis;
- e o acabamento: botões alinhados, com espaço entre si, longe do título e do caminho.

## 3. Classificar

**Problema (RESP)** — o usuário não consegue fazer algo, ou só com esforço. Conta no resultado e volta o card.

- **ALTA** — ação ou campo inutilizável: fora de alcance sem rolagem, coberto impedindo o clique, modal maior que
  a janela sem rolagem (rodapé inalcançável), campo onde não dá para digitar ou escolher.
- **MÉDIA** — alcança com esforço, ou a informação some: a página inteira rola para o lado; conteúdo que sai do
  modal e só aparece rolando o fundo (o 230 DIV-04); coluna ou dado que só se vê rolando a página.
- **BAIXA** — só atrapalha a leitura: texto cortado que dá para ler de outro jeito.

**Ajuste visual (VIS)** — dá para usar tudo, mas a tela fica mal acabada nesse tamanho: botões desalinhados,
encostados, empilhados com larguras diferentes, colados no título ou no caminho, texto quebrado no meio da
palavra. Também conta no resultado e volta o card *(VictorMsL, 2026-11-03, card 221 r3 — até então ia para o
dev como pedido de ajuste, sem voltar: VictorMsL com o gestor, 2026-10-29, o 230 OBS-01)*. A diferença para o
problema fica no que se pede ao dev: o problema diz o que o usuário não consegue fazer; o ajuste, o acabamento.

**Livre** — reorganização que fica boa não vira item: colunas que empilham, menu que recolhe, texto que quebra
linha inteira, grid que rola dentro do próprio quadro.

Na dúvida entre problema e ajuste visual (os dois voltam o card), pergunte: **o usuário consegue fazer o que precisa?** Sim → ajuste
visual. Não, ou só com esforço → problema. A medição (`medir.js`) acha o que sai da tela; o acabamento só se vê
no print — olhe os dois.

## 4. Conferir — o agente mede; o resto vai no passo a passo

É o mesmo jeito da validação (passo 3 da `qa-funcionalidade-nova`): **você mede** os estados e tamanhos pelo
Playwright (`medir.js` e o print de cada um); o que você não consegue (celular físico, um julgamento que só a pessoa
faz) vai para o testador no **passo a passo, tudo junto**, no bloco Link / Acesso / O que fazer / Saída esperada /
Saída com erro / O que ignorar, cada ação por extenso. Sem Playwright, o passo diz ao testador como pôr o tamanho: F12 → Ctrl+Shift+M (modo dispositivo) → no topo,
"Dimensões: Responsivo" → digitar a largura e a altura (para 1366×768 também serve o zoom em 140% numa tela
1920) — e pede os prints de um estado nos três tamanhos. Sem medir, peça também o que o print não mostra:
"role para o lado dentro do modal — a lixeira aparece? dá para clicar?".

**Cada achado, um por mensagem**, com o print contornado já salvo em `prints/` e a imagem em painéis (`montar_comparacao.py`, como
na `qa-funcionalidade-nova`), e espere a decisão:

```
Achado <N>: <título curto>
Tamanho:   <celular 390×844 (e outros onde se repete)>
Onde:      <estado → caminho até o ponto>
Observado: <o que acontece; o que fica fora de alcance>
Proposta:  problema <ALTA|MÉDIA|BAIXA> — <o que o usuário não consegue fazer>
           (ou "ajuste visual" — <o que fica mal acabado>; ou "livre — descartar?")
Print:     <R03-homolog-editar-passos-390.png>
```

Junto, o **"Como ver"** por extenso: o modo dispositivo e o tamanho, a URL, o menu, o registro, o botão ou o
ícone e o ponto a olhar — o testador acha o ponto sem perguntar. Numere os achados seguindo a numeração da
conversa (se a validação parou no Achado 17, este é o 18).

Respostas: "validar" ou "problema" (com ou sem severidade) → RESP; "ajuste visual" → VIS; "descartar" → a linha
do checklist fica CONFORME, com a decisão no Histórico. **A severidade é sua:** pergunte só se é problema, ajuste
visual ou descartar; a que o testador der por conta própria vale. *(trazida do qa-gcpro em 2026-12-28)* Só depois da resposta, grave o item, a linha do checklist e o Histórico, e
siga. O mesmo problema em outro estado ou tamanho amplia o item que já existe ("Outras ocorrências"), não cria
outro — o dev corrige o que está listado.

## 5. Escrever

O modelo está em [assets/modelo-responsividade.md](assets/modelo-responsividade.md) (o script já o copiou).

- **RESP:** Severidade, Tamanho, Onde, Como reproduzir, Observado, Esperado, Outras ocorrências e, opcional,
  Sugestão ao dev. **VIS:** Tamanho, Onde, Como reproduzir, Observado e Sugestão ao dev — o ajuste pedido.
- **Tamanho** diz o modo dispositivo ("celular 390×844 — modo dispositivo do navegador (F12 → Ctrl+Shift+M)"): o
  "Como reproduzir" vai para o dev a partir do nome da tela, e o que vem antes do menu é cortado.
- **Esperado** é o critério de correção, verificável: "a tabela fica dentro do modal, com rolagem na própria área,
  e a lixeira de cada passo fica alcançável em 390×844 e 440×956".
- **Prints** só da homolog, com a largura no nome: `R<NN>-homolog-<estado>-<largura>.png`. O "R" evita colisão com
  os `PNN` da validação, na mesma pasta `prints/`. A tabela do item tem só a coluna "Homolog"; com mais de um print,
  o que vem depois de "—" no texto alternativo vira a legenda ("![R03 homolog — celular 390](...)").
- Textos da tela entre aspas, literais. Português com acentos. Quem lê é o dev e quem retestar.

## 6. Reteste

Com `rodada_anterior`, leia o `responsividade.md` dela: cada RESP e VIS de lá é reconferido no mesmo estado e
tamanho. Acrescente ao arquivo novo a seção "## Rodada anterior", logo depois do Resumo: uma tabela Item ·
Situação · Evidência, uma linha por item (`r1 RESP-01 — título`), com a situação `CORRIGIDO`, `PERSISTE (RESP-NN)`
ou `NÃO VERIFICADO`. O que persiste mantém o número. Cada item se confere **contra o que foi pedido** (a Sugestão
ao dev e as imagens do comentário no card), nunca contra o relato do dev. *(C44 do qa-gcpro, trazida em
2026-12-28)* Depois, a varredura de sempre — correção costuma quebrar o vizinho.

## 7. Encerrar

1. **Perguntas pendentes** numa mensagem só: o que ficou NÃO VERIFICADO (fica fora do escopo?).
2. **Conferir:**
   `python .claude/skills/qa-responsividade/scripts/conferir_responsividade.py <pasta>/responsividade.md`
   Corrija os erros. Ele imprime o resultado pelos números e a linha de contagem.
3. **Cabeçalho e Resumo:** Status `ENCERRADA` e o Resultado — `NÃO CONFORME` (ao menos um problema ou um
   ajuste visual), `INCONCLUSIVO` (nenhum dos dois, mas item não verificado) ou `CONFORME`. No
   Resumo, `**Resultado:** <RESULTADO> — <uma frase>`, a linha de contagem exatamente como o script imprimiu e a
   lista do modelo. Uma linha no Histórico. Confira de novo, até sair sem erro.
4. **Prints certos:** abra uma última vez os prints citados nos itens e confirme que cada um mostra o que o texto
   afirma.
5. **De volta à validação.** Diga o resultado e a contagem numa linha e devolva o fluxo: ela põe no Resumo do
   `relatorio.md` a linha "Responsividade: <RESULTADO> — <contagem>", e o `gerar_relatorio_dev.py` dela inclui os
   itens no `relatorio-dev.md` — RESP como "Responsividade NN", VIS como "Ajuste visual NN", depois das
   observações. O card volta se a funcionalidade **ou** a responsividade sair NÃO CONFORME.
   **Sozinha** (sem `relatorio.md` na pasta), gere o relatório do dev direto deste arquivo e entregue como a
   `qa-funcionalidade-nova` entrega (encerramento dela, passos 8 a 12):
   `python .claude/skills/qa-funcionalidade-nova/scripts/gerar_relatorio_dev.py <pasta>/responsividade.md --dev "<responsável pelo card>"`
6. **Navegador:** volte a janela para 1920×1080. Sozinha, feche o navegador no fim; chamada pela validação, quem
   fecha é ela.
