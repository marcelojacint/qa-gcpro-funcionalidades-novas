# Retorno ao dev — do relatório ao comentário do Azure

O mesmo formato e a mesma entrega da `qa-paridade-legado` (qa-gcpro), para o dev receber os dois tipos de card do
mesmo jeito. Scripts copiados de lá, com as falhas (FAL) acrescentadas.

## 1. Gerar o rascunho

```
python .claude/skills/qa-funcionalidade-nova/scripts/gerar_relatorio_dev.py <relatorio.md> --dev "<responsável pelo card>" [--ordem "FAL-02,FAL-01,DIV-01+DIV-02"]
```

- O responsável vem do card no Azure (só leitura) ou da `triagem.md`.
- `--ordem` põe os itens na ordem de uso da tela (busca → cadastro → modais → finalização → ações da grid →
  impressão); "+" junta itens do mesmo elemento. A correspondência ("Falha 01 = FAL-02…") vai para o Histórico.
- Saída: `relatorio-dev.md` — "@<dev> Favor ajustar"; os PAD no topo ("Ajustar também conforme o card de
  padronização", com o par de prints); **Falhas** (Falha 01, 02… com Onde, Como reproduzir, Fonte do esperado,
  Esperado, Homolog e os prints); **Divergências da legado**; **Pendentes de confirmação** (com a Pergunta);
  **Observações**; e os itens da `qa-responsividade`. Uma numeração só, em sequência. Prints copiados para
  `anexos-dev/` na ordem do texto.

## 2. Revisar para quem vai ler

O que o script grava é rascunho. Reescreva como uma pessoa explicaria ao dev, em frases corridas; mantenha o título
de cada item no formato `**Falha NN: título**` (`**Divergência NN: …**`, `**Confirmação NN: …**`…) — é por ele que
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
python .claude/skills/qa-funcionalidade-nova/scripts/preparar_entrega_dev.py <relatorio.md> --abrir
```

O Azure recusa comentário acima de 1 MB, e os prints colados contam no tamanho; print colado acima de ~64 KB em
base64 chega vazio, sem aviso (os scripts reduzem e avisam — leia os avisos antes de publicar).

- **Cabe:** copiar o `relatorio-dev.md` pelo preview do VS Code (tema claro) ou pelo "Copiar tudo" da página, e
  colar num comentário só.
- **Não cabe:** o script grava `relatorio-dev-parte1.md`, `parte2.md`…; o testador cola cada parte num comentário
  novo, **da última para a primeira** (o Azure mostra o mais novo em cima). Diga quantas partes saíram.
- **Plano B** (ou `--sempre-pdf`): o PDF `card-<N>-<aaaammdd>-R<rodada>.pdf` e o comentário curto, mostrado na
  conversa num bloco pronto para copiar.

O testador refaz a menção "@" pela lista do Azure (colada como texto, ela não notifica). **Quem publica no card é o
testador** — o Claude não escreve no Azure.
