# Responsividade (homolog) — card 3045 · PCP > Produção > Etapa

| Campo | Valor |
|---|---|
| Card | 3045 |
| Tela | PCP > Produção > Etapa |
| Testador | Matheus Nascimento |
| Data | 2026-12-28 |
| Rodada | r3 (anterior: `validacoes/3045-aba-esquadrias-na-etapa/r2-2026-12-27-matheus-nascimento`) |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | CONFORME |

## Resumo

**Resultado:** CONFORME — a tela da Etapa, com a aba "ESQUADRIAS" e o aviso novo do limite de 30 s, continua inteira e usável no notebook, no tablet e no celular.

**Contagem:** 0 problema(s) (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 ajuste(s) visual(is) · 21 de 21 itens verificados

- Nenhum problema.
- Nenhum ajuste visual.
- Nada ficou sem verificar.
- Corrigidos da rodada anterior: nenhum — a r2 encerrou CONFORME, sem item a reconferir.

## Rodada anterior

A r2 encerrou CONFORME, com 18 de 18 itens e nenhum problema e nenhum ajuste visual — não há item da rodada
anterior a reconferir. Os seis estados dela foram medidos de novo aqui, nos mesmos três tamanhos, e entrou um
sétimo: o aviso do limite de espera de 30 s, que é o ajuste do dev nesta rodada.

| Item | Situação | Evidência |
|---|---|---|
| r2 — nenhum RESP | — (não havia item) | `r2-2026-12-27-matheus-nascimento/responsividade.md` |
| r2 — nenhum VIS | — (não havia item) | `r2-2026-12-27-matheus-nascimento/responsividade.md` |

## Problemas

Nenhum problema.

## Ajustes visuais

Nenhum ajuste visual.

## Checklist

7 estados × 3 tamanhos = 21 itens.

| Estado | Tamanho | Homolog | Evidência | Status |
|---|---|---|---|---|
| Tela inicial, com os filtros | 1366×768 | página não rola para o lado (1366 px); 5 filtros visíveis; "+ NOVO" e "BUSCAR" alcançáveis e clicáveis | R05 + medição | CONFORME |
| Tela inicial, com os filtros | tablet 768×1024 | página não rola para o lado; filtros empilhados, todos visíveis | medição | CONFORME |
| Tela inicial, com os filtros | celular 390×844 | página não rola para o lado; filtros empilhados; nenhum campo estreito nem cortado | medição | CONFORME |
| Busca com resultado (4 etapas) | 1366×768 | grid inteira na tela; nenhuma coluna fora de alcance | medição | CONFORME |
| Busca com resultado (4 etapas) | tablet 768×1024 | grid inteira na tela; nenhuma coluna fora de alcance | medição | CONFORME |
| Busca com resultado (4 etapas) | celular 390×844 | grid rola dentro do próprio quadro (`#painel-grid`, 345 → 499 px); a página não rola para o lado | R01 + medição | CONFORME |
| "+ NOVO" → aba "DADOS" | 1366×768 | janela de 600 px dentro da tela; "FECHAR" e "SALVAR" alcançáveis | medição | CONFORME |
| "+ NOVO" → aba "DADOS" | tablet 768×1024 | janela de 600 px dentro da tela; rodapé alcançável | medição | CONFORME |
| "+ NOVO" → aba "DADOS" | celular 390×844 | janela de 360 px, cabe na tela e rola na vertical; rodapé alcançável | medição | CONFORME |
| "+ NOVO" → aba "ESQUADRIAS" | 1366×768 | "Ordem no acompanhamento", "Peso no acompanhamento (%)" e "Marcada na obra" na tela; nada coberto | medição | CONFORME |
| "+ NOVO" → aba "ESQUADRIAS" | tablet 768×1024 | os três campos na tela; rodapé alcançável | medição | CONFORME |
| "+ NOVO" → aba "ESQUADRIAS" | celular 390×844 | os três campos empilhados, nenhum estreito demais; texto de abertura inteiro; rodapé alcançável | R02 + medição | CONFORME |
| "Editar" → aba "ESQUADRIAS" | 1366×768 | valores gravados visíveis; nada cortado dentro do campo | medição | CONFORME |
| "Editar" → aba "ESQUADRIAS" | tablet 768×1024 | valores gravados visíveis; rodapé alcançável | medição | CONFORME |
| "Editar" → aba "ESQUADRIAS" | celular 390×844 | "Ordem" = "2", "Peso" vazio e "Marcada na obra" marcada, todos legíveis; "Soma dos pesos: 100%" inteiro | R03 + medição | CONFORME |
| Confirmação de exclusão | 1366×768 | "Deseja realmente excluir esta etapa?" inteiro; "CANCELAR" e "EXCLUIR" alcançáveis | medição | CONFORME |
| Confirmação de exclusão | tablet 768×1024 | pergunta inteira; os dois botões alcançáveis | medição | CONFORME |
| Confirmação de exclusão | celular 390×844 | janela de 360 px; pergunta em uma linha; "CANCELAR" e "EXCLUIR" lado a lado, alcançáveis | R04 + medição | CONFORME |
| Aviso do limite de 30 s sobre a janela aberta | 1366×768 | aviso em [971, 15]–[1351, 122], dentro da janela, texto inteiro; não cobre botão da janela; "SALVAR" clicável e liberado | R06 + medição | CONFORME |
| Aviso do limite de 30 s sobre a janela aberta | tablet 768×1024 | aviso em [373, 15]–[753, 122], dentro da janela, texto inteiro; não cobre botão da janela | R07 + medição | CONFORME |
| Aviso do limite de 30 s sobre a janela aberta | celular 390×844 | aviso em [15, 15]–[375, 142], dentro da janela, texto inteiro em quatro linhas; não cobre botão da janela; "FECHAR" e "SALVAR" alcançáveis | R08 + medição | CONFORME |

## Evidências

**Tela inicial e busca**

| Homolog |
|---|
| ![R05 homolog — notebook 1366, tela inicial com os cinco filtros](prints/R05-homolog-inicial-1366.png) |
| ![R01 homolog — celular 390, busca com as quatro etapas, grid rolando no próprio quadro](prints/R01-homolog-busca-390.png) |

**A aba "ESQUADRIAS" no celular**

| Homolog |
|---|
| ![R02 homolog — celular 390, "+ NOVO" na aba ESQUADRIAS](prints/R02-homolog-novo-esquadrias-390.png) |
| ![R03 homolog — celular 390, "Editar" na aba ESQUADRIAS, com os valores gravados](prints/R03-homolog-editar-esquadrias-390.png) |

**Confirmação de exclusão**

| Homolog |
|---|
| ![R04 homolog — celular 390, "Deseja realmente excluir esta etapa?" com CANCELAR e EXCLUIR](prints/R04-homolog-confirmacao-exclusao-390.png) |

**O aviso do limite de 30 s, nos três tamanhos**

| Homolog |
|---|
| ![R06 homolog — notebook 1366, aviso no canto superior direito, janela aberta por baixo](prints/R06-homolog-aviso-limite-1366.png) |
| ![R07 homolog — tablet 768, aviso no canto superior direito](prints/R07-homolog-aviso-limite-768.png) |
| ![R08 homolog — celular 390, aviso ocupando a largura, texto em quatro linhas, EDITAR ETAPA por baixo](prints/R08-homolog-aviso-limite-390.png) |

## Histórico

- 2026-12-28 — responsividade aberta por Matheus Nascimento.
- 2026-12-28 — checklist montado: 7 estados × 3 tamanhos = 21 itens. Seis estados vêm da r2; o sétimo é o aviso
  do limite de 30 s, que é a entrega desta rodada.
- 2026-12-28 — medidos os seis estados da r2 nos três tamanhos (18 itens), pelo `medir.js`, com o navegador em
  1366×768, 768×1024 e 390×844 (escala 1). Nenhum elemento fora da janela, nenhuma lista cortada, nenhum campo
  estreito ou com valor cortado, nenhuma moeda quebrada em duas linhas, nenhuma página rolando para o lado.
- 2026-12-28 — a medição apontou "cobertos" em dois itens (tela inicial em 1366 e "+ NOVO" em 768), sempre com o
  `loading-container` por cima. Remedido depois de esperar o carregamento sair: nenhum elemento visível de
  carregamento e o ponto central do "BUSCAR" devolve o próprio botão. Era o carregamento apanhado no meio do
  desaparecimento, não defeito — os dois itens ficam CONFORME.
- 2026-12-28 — medido o estado novo (aviso do limite de 30 s) nos três tamanhos, segurando o `POST` dentro do
  navegador, como na validação. Nos três, o aviso fica dentro da janela, mostra o texto inteiro, não cobre
  nenhum botão da janela aberta, e o "SALVAR" continua clicável e liberado, com a janela aberta.
- 2026-12-28 — a grid rolando dentro do próprio quadro em 390 (`#painel-grid`, 345 → 499 px) é reorganização
  livre pela skill (grid que rola no próprio quadro vale), e já era assim na r2.
- 2026-12-28 — responsividade encerrada: CONFORME, 21 de 21 itens, 0 problema e 0 ajuste visual.
- 2026-12-28 — no celular o aviso passa por cima do caminho "PCP > Produção > Etapa". É texto, não ação, e o
  aviso some sozinho; livre, não vira item.
