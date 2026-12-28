# Responsividade (homolog) — card 3045 · PCP > Produção > Etapa

| Campo | Valor |
|---|---|
| Card | 3045 |
| Tela | PCP > Produção > Etapa |
| Testador | Matheus Nascimento |
| Data | 2026-12-27 |
| Rodada | r2 |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | CONFORME |

## Resumo

**Resultado:** CONFORME — a correção da r1 FAL-01 não mexeu no layout: a tela de Etapa, com a aba "Esquadrias",
continua inteiramente usável em 1366×768, no tablet 768×1024 e no celular 390×844, sem campo, botão ou coluna
fora de alcance e sem diálogo maior que a janela.

**Contagem:** 0 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 ajuste(s) visual(is) · 18 de 18 itens verificados

- Nenhum problema.
- Nenhum ajuste visual.
- Nada a corrigir da rodada anterior: a r1 também saiu CONFORME, sem RESP nem VIS.
- No celular, a grid de resultado rola dentro do próprio quadro e as oito ações das quatro linhas ficam
  alcançáveis: é reorganização livre, não vira item.

## Rodada anterior

| Item | Situação | Evidência |
|---|---|---|
| r1 — nenhum problema (RESP) registrado | — | a r1 encerrou CONFORME, com 0 problemas |
| r1 — nenhum ajuste visual (VIS) registrado | — | a r1 encerrou CONFORME, com 0 ajustes visuais |

Sem item para reconferir. Em lugar disso, os mesmos 6 estados × 3 tamanhos foram medidos de novo, porque a
correção do dev mexeu na tela da aba — a varredura procurou o que a correção pudesse ter quebrado em volta.

## Problemas

Nenhum problema.

## Ajustes visuais

Nenhum ajuste visual.

## Checklist

| Estado | Tamanho | Homolog | Evidência | Status |
|---|---|---|---|---|
| Tela inicial, com os filtros | 1366×768 | filtros "Nome", "Posto" e "Situação" lado a lado, "+ NOVO" no alto à direita; `fora`, `cobertos` e `cortados` vazios | medição | CONFORME |
| Tela inicial, com os filtros | tablet 768×1024 | menu lateral recolhido, filtros empilhados; nada fora da janela | medição | CONFORME |
| Tela inicial, com os filtros | celular 390×844 | tudo empilhado numa coluna, "+ NOVO" em largura cheia; a página não rola para o lado | medição | CONFORME |
| Busca com resultado (4 etapas) | 1366×768 | as seis colunas cabem na janela e as ações da linha ficam à vista | medição | CONFORME |
| Busca com resultado (4 etapas) | tablet 768×1024 | as seis colunas cabem; nenhuma área interna rolando | medição | CONFORME |
| Busca com resultado (4 etapas) | celular 390×844 | a grid rola dentro do próprio quadro (`#painel-grid`, 345 px de janela para 499 px de conteúdo); rolado o quadro, as oito ações das quatro linhas ficam dentro da janela (x = 294 e 324) — reorganização livre, a página não rola para o lado | R01 + medição | CONFORME |
| "+ Novo" → aba "Dados" | 1366×768 | diálogo de 600×413, cabe na janela, rodapé "FECHAR" e "SALVAR" alcançável | medição | CONFORME |
| "+ Novo" → aba "Dados" | tablet 768×1024 | diálogo de 600×482, cabe na janela, rodapé alcançável | medição | CONFORME |
| "+ Novo" → aba "Dados" | celular 390×844 | diálogo de 360×482, cabe na janela, campos empilhados, rodapé alcançável | medição | CONFORME |
| "+ Novo" → aba "Esquadrias" | 1366×768 | diálogo de 600×389; os dois campos lado a lado, os ícones de ajuda à direita dos rótulos, a frase cinza e o medidor inteiros | medição | CONFORME |
| "+ Novo" → aba "Esquadrias" | tablet 768×1024 | diálogo de 600×389, o mesmo arranjo do 1366; nada cortado nem coberto | medição | CONFORME |
| "+ Novo" → aba "Esquadrias" | celular 390×844 | diálogo de 360×479; os dois campos empilham em largura cheia (320 px cada), a frase cinza quebra em três linhas inteiras, "Marcada na obra" com a frase "Vai ser marcada pela Baixa da Ficha de Produção." e o medidor "Soma dos pesos: 100%" em verde; rodapé alcançável | R02 + medição | CONFORME |
| "Editar" (QA ETAPA 3045 A) → aba "Esquadrias" | 1366×768 | diálogo de 600×389 com ordem 2, peso vazio e a caixa marcada; nada fora, nada coberto | medição | CONFORME |
| "Editar" (QA ETAPA 3045 A) → aba "Esquadrias" | tablet 768×1024 | diálogo de 600×389, o mesmo arranjo; rodapé "FECHAR" e "SALVAR" à vista | medição | CONFORME |
| "Editar" (QA ETAPA 3045 A) → aba "Esquadrias" | celular 390×844 | diálogo de 360×500; campos empilhados, "Vai ser marcada à mão na tela de Acompanhamento." em duas linhas inteiras, rodapé alcançável sem rolar o fundo | R03 + medição | CONFORME |
| Confirmação de exclusão | 1366×768 | "Deseja realmente excluir esta etapa?" num diálogo de 600×119, com "CANCELAR" e "EXCLUIR" alcançáveis | medição | CONFORME |
| Confirmação de exclusão | tablet 768×1024 | diálogo de 600×119, os dois botões alcançáveis | medição | CONFORME |
| Confirmação de exclusão | celular 390×844 | diálogo de 360×119, a pergunta inteira e os dois botões lado a lado, alcançáveis | R04 + medição | CONFORME |

## Evidências

### R01 — a grid no celular, rolada até o fim

| Homolog |
|---|
| ![R01 homolog — celular 390×844, o quadro da grid rolado para a direita: as colunas "SITUAÇÃO" e "AÇÕES" aparecem e os ícones de editar e excluir das quatro linhas ficam dentro da janela](prints/R01-homolog-busca-rolada-390.png) |

### R02 — "+ NOVO" na aba "Esquadrias", no celular

| Homolog |
|---|
| ![R02 homolog — celular 390×844, "ADICIONAR ETAPA" na aba "ESQUADRIAS": campos empilhados em largura cheia, a frase cinza em três linhas, "Marcada na obra" desmarcada com "Vai ser marcada pela Baixa da Ficha de Produção." e "Soma dos pesos: 100%" em verde](prints/R02-homolog-novo-esquadrias-390.png) |

### R03 — "Editar" na aba "Esquadrias", no celular

| Homolog |
|---|
| ![R03 homolog — celular 390×844, "EDITAR ETAPA" da "QA ETAPA 3045 A" na aba "ESQUADRIAS": ordem 2, peso vazio, "Marcada na obra" marcada com "Vai ser marcada à mão na tela de Acompanhamento." e o rodapé "FECHAR"/"SALVAR" à vista](prints/R03-homolog-editar-esquadrias-390.png) |

### R04 — a confirmação de exclusão, no celular

| Homolog |
|---|
| ![R04 homolog — celular 390×844, o diálogo "Deseja realmente excluir esta etapa?" com "CANCELAR" e "EXCLUIR" lado a lado, inteiros](prints/R04-homolog-confirmacao-exclusao-390.png) |

## Histórico

- 2026-12-27 — responsividade r2 aberta pela `qa-funcionalidade-nova`, no encerramento da validação. Modo
  navegador: quem mediu foi o agente, pelo Playwright.
- 2026-12-27 — 6 estados × 3 tamanhos = 18 itens, com o `medir.js` em cada um. A largura bateu exata nos três
  tamanhos (1366, 768 e 390, escala 1), sem o ajuste por escala que outros cards precisaram.
- 2026-12-27 — nenhum achado: `fora`, `cobertos`, `cortados`, `soRolandoOFundo`, `vazando`, `camposEstreitos`,
  `camposCortados`, `menus`, `listasCortadas` e `moedaQuebrada` vieram vazios nos 18 itens, e todos os diálogos
  deram `cabeNaJanela: true` com o rodapé alcançável. A única entrada em `rolagemInterna` é o `#painel-grid` no
  celular, já classificada como livre na r1 e conferida de novo no print.
- 2026-12-27 — o acabamento foi olhado nos prints, não só na medição: botões do rodapé alinhados e afastados, sem
  texto quebrado no meio da palavra e sem botão colado no título ou no caminho.
- 2026-12-27 — responsividade ENCERRADA, resultado CONFORME. Janela devolvida a 1920×1080.
