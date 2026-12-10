# Retorno ao dev — do relatório ao comentário do Azure

O mesmo formato e a mesma entrega da `qa-paridade-legado` (qa-gcpro), para o dev receber os dois tipos de card do
mesmo jeito. Scripts copiados de lá, com as falhas (FAL) acrescentadas.

## 1. Gerar o rascunho

```
python .claude/skills/qa-funcionalidade-nova/scripts/gerar_relatorio_dev.py <relatorio.md> --dev "<responsável pelo card>" [--ordem "FAL-02,FAL-01+FAL-03"]
```

- O responsável vem do card no Azure (só leitura) ou da `triagem.md`.
- `--ordem` põe os itens na ordem de uso da tela (busca → cadastro → modais → finalização → ações da grid →
  impressão); "+" junta itens do mesmo elemento. A correspondência ("Falha 01 = FAL-02…") vai para o Histórico.
- Saída: `relatorio-dev.md` — "@<dev> Favor ajustar"; os PAD no topo ("Ajustar também conforme o card de
  padronização", com o par de prints); **Falhas** (Falha 01, 02… com Onde, Como reproduzir, Fonte do esperado,
  Esperado, Homolog e os prints); **Pendentes de confirmação** (com a Pergunta);
  **Observações**; e os itens da `qa-responsividade`. Uma numeração só, em sequência. Prints copiados para
  `anexos-dev/` na ordem do texto.

## 2. Revisar para quem vai ler

O que o script grava é rascunho. Reescreva como uma pessoa explicaria ao dev, em frases corridas; mantenha o título
de cada item no formato `**Falha NN: título**` (`**Confirmação NN: …**`, `**Observação NN: …**`…) — é por ele que
os scripts seguintes separam os itens. No reteste, comece por "O que foi corrigido" ([reteste.md](reteste.md)).
Mudou a ordem à mão? Gere de novo com `--ordem`, para `anexos-dev/` acompanhar.

## 3. Checklist e página de correções

Escreva na pasta da rodada o `checklist-dev.json` — `{"01": [["c01a", "ajuste"], …], …}`: ao menos um ajuste por
item, cada um **objetivo e direto**, uma linha com o campo ou botão e o que fazer (`"Aprovar": exigir o motivo`,
`Pedido aprovado: travar "Itens"`), tirado do "Para considerar corrigido". Gere a página no scratchpad:

```
python .claude/skills/qa-funcionalidade-nova/scripts/gerar_pagina_dev.py <relatorio.md> --saida <scratchpad>/correcoes-card-<N>-r<R>.html
```

Publique pelo Artifact com `capabilities: {"db": {}, "user": {"scopes": ["profile"]}}` — uma página por rodada — e
registre o link no Histórico. A página traz o checklist único no topo, logo depois do "@", e os itens abaixo; o botão
"Copiar" (ou "Copiar parte N") leva texto e prints já limpos para colar no Azure. **Nenhum link do Claude vai para o
Azure.** Card aprovado: a página do `preparar_entrega_dev.py` (passo 4), que leva a primeira linha como está.

## 4. Cabe num comentário?

```
python .claude/skills/qa-funcionalidade-nova/scripts/preparar_entrega_dev.py <relatorio.md> --sempre-pdf
```

Rode sempre com `--sempre-pdf`: o PDF `card-<N>-<aaaammdd>-R<rodada>.pdf`, com os prints, é artefato de toda rodada
reprovada ou inconclusiva — é ele que leva os prints ao card (passo 5).

O Azure recusa comentário acima de 1 MB, e os prints colados contam no tamanho; print colado acima de ~64 KB em
base64 chega vazio, sem aviso (os scripts reduzem e avisam — leia os avisos antes de publicar).

- **Cabe:** copiar o `relatorio-dev.md` pelo preview do VS Code (tema claro) ou pelo "Copiar tudo" da página, e
  colar num comentário só.
- **Não cabe:** o script grava `relatorio-dev-parte1.md`, `parte2.md`…; o testador cola cada parte num comentário
  novo, **da última para a primeira** (o Azure mostra o mais novo em cima). Diga quantas partes saíram.
- **Plano B:** o PDF `card-<N>-<aaaammdd>-R<rodada>.pdf` e o comentário curto, mostrado na conversa num bloco pronto
  para copiar.

A página e as partes continuam servindo a quem quiser colar com os prints embutidos; o comentário de resultado o
agente publica (passo 5).

## 5. Publicar o resultado no card *(Matheus Nascimento, dev sênior, 2026-12-10)*

"No final gostaria de ter os artefatos e subir o comentário no card se houve ou não aprovação. Se houve reprovação,
ela vai detalhar no comentário."

```
python .claude/skills/qa-funcionalidade-nova/scripts/comentario_card.py <relatorio.md>
```

Ele grava `comentario-card.md`: a primeira linha com o resultado — **APROVADO**, **REPROVADO** ou **INCONCLUSIVO**,
somando a responsividade (o card volta se qualquer uma sair NÃO CONFORME) — e, abaixo, o `relatorio-dev.md` revisado
(na reprovação, cada item com onde, como reproduzir, esperado e observado). Publique o texto com o MCP:
`wit_work_item_comment_write`, `action: add`, `workItemId: <card>`, `project: GCPro`, `format: Markdown`.

- **Uma vez por rodada**, com o relatório ENCERRADO e o conferidor sem erro. Grave no Histórico o id que o MCP
  devolver ("comentário de resultado publicado no card: id NNN"). Precisou corrigir? `action: update` no mesmo id.
- **Os prints não sobem pelo MCP** (ele publica só texto, e esta máquina não tem a CLI do Azure para enviar anexos): no
  comentário, cada print vira a referência ao PDF. Diga ao testador, na resposta final, para anexar o PDF ao card.
- O "@" vai como texto e não notifica: diga ao testador para refazer a menção pela lista do Azure, se quiser avisar o
  dev.
- No Azure, **só esse comentário**: nada de mudar campo, coluna, vínculo ou estado do card, e nenhum link do Claude.
