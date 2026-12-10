# Modelo de teste — processo com situação

Fluxo em que o registro muda de situação: aprovar, liberar, finalizar, faturar, cancelar, estornar, reabrir. O
centro do teste é a **tabela de transições**: de qual situação para qual, por qual ação, com qual efeito.

## Antes de montar

Escreva com o testador a tabela que o card descreve (e, se a triagem achou par, a da legado):

| De | Ação | Para | Efeito colateral |
|---|---|---|---|
| Digitado | "APROVAR" | Aprovado | libera para faturar |
| Aprovado | "CANCELAR" | Cancelado | devolve o estoque reservado |

Cada linha vira cenário; cada **par sem linha** (ação que não deveria valer naquela situação) também.

## Cenários

| # | Cenário | Esperado típico | Fonte |
|---|---|---|---|
| S01 | Cada transição da tabela, num registro de teste (grava) | muda para a situação do card, com aviso | Card |
| S02 | Cada ação numa situação que não permite | a ação some, fica desabilitada ou barra com aviso que diz por quê | Card / Modelo |
| S03 | Efeito colateral de cada transição (estoque, financeiro, comissão, nota) | acontece uma vez, no valor certo | Card / Legado |
| S04 | Desfazer (cancelar, estornar, reabrir) | desfaz o efeito colateral inteiro, sem sobra | Card / Modelo |
| S05 | A mesma ação duas vezes seguidas (duplo clique, duas abas) | o efeito acontece uma vez | Modelo |
| S06 | A transição pela grid e pelo detalhe | o mesmo resultado pelos dois caminhos | Modelo |
| S07 | Situação nova nos filtros, na grid e na impressão | aparece com o nome do card, filtrável | Card |
| S08 | Histórico/log da transição, se o card pede | quem, quando, de qual para qual | Card |
| S09 | Campos que travam depois da transição (ex.: pedido aprovado não muda itens) | travados, como o card diz | Card / Legado |
| S10 | Transição em lote, se houver, com um item que não pode | os que podem passam; o que não pode é avisado — sem parar no meio sem dizer | Card / Sem fonte |
| S11 | Quem não tem a permissão da ação | não vê ou é barrado | Card (ver `permissoes-e-acesso.md`) |

## Armadilhas do GCPro

- **Uma transição muda o registro para sempre:** use registro criado para o teste e peça o OK de cada passo que
  grava. Na parte com par na legado, compare **o mesmo registro** (a ação que mantém a situação primeiro) ou dois
  registros iguais criados na mesma sessão, um em cada tela — nunca a legado de outra rodada com outro registro.
- **A legado é só leitura:** a transição se faz na homolog; da legado vem o esperado (por print até o aviso, sem
  confirmar, ou pelo envio bloqueado — `navegador.md`, "Testar sem gravar").
- **Efeito colateral mora noutra tela:** abra a tela do estoque, do financeiro ou da comissão antes e depois.
