# Sincronia com o qa-gcpro

O que este repositório copiou do qa-gcpro e de qual commit. As cópias não se atualizam sozinhas: a manutenção
(`qa-manutencao`) roda `conferir_sincronia.py`, que lista o que mudou lá desde a base de cada linha, e decide com o
testador o que trazer. Trouxe? Atualize a Base da linha. Decidiu não trazer? Registre em "Decisões", para a próxima
manutenção não perguntar de novo.

O que **não** é copiado, e por isso não entra aqui: o `padroes-legado/` (catálogo da legado e "Decisões do time"),
lido ao vivo do qa-gcpro a cada validação.

## Cópias

| Origem no qa-gcpro | Cópia aqui | Base | Como foi copiado |
|---|---|---|---|
| `.claude/skills/qa-responsividade/` | `.claude/skills/qa-responsividade/` | b2dd0e0c | adaptada: chamada pela qa-funcionalidade-nova, sem reteste pontual |
| `.claude/skills/qa-paridade-legado/references/navegador.md` | `.claude/skills/qa-funcionalidade-nova/references/navegador.md` | b2dd0e0c | cabeçalho, autorização e ambientes reescritos (só a homolog; a legado só na triagem, para ver se há correlação); o resto copiado |
| `.claude/skills/qa-paridade-legado/scripts/gerar_relatorio_dev.py` | `.claude/skills/qa-funcionalidade-nova/scripts/gerar_relatorio_dev.py` | a11d5f54 | adaptado: falhas (FAL) no lugar das divergências; o código das DIV ficou, sem uso, para facilitar a sincronia |
| `.claude/skills/qa-paridade-legado/scripts/gerar_pagina_dev.py` | `.claude/skills/qa-funcionalidade-nova/scripts/gerar_pagina_dev.py` | e304dbb | adaptado: "Falha" nos itens |
| `.claude/skills/qa-paridade-legado/scripts/preparar_entrega_dev.py` | `.claude/skills/qa-funcionalidade-nova/scripts/preparar_entrega_dev.py` | e304dbb | adaptado: "Falha" nos itens |
| `.claude/skills/qa-paridade-legado/scripts/print_colado.py` | `.claude/skills/qa-funcionalidade-nova/scripts/print_colado.py` | e304dbb | igual |
| `.claude/skills/qa-paridade-legado/scripts/montar_comparacao.py` | `.claude/skills/qa-funcionalidade-nova/scripts/montar_comparacao.py` | e304dbb | igual, caminhos de uso trocados |
| `.claude/skills/qa-paridade-legado/scripts/recortar_print.py` | `.claude/skills/qa-funcionalidade-nova/scripts/recortar_print.py` | e304dbb | igual, caminhos de uso trocados |
| `.claude/skills/qa-paridade-legado/scripts/buscar_prints.py` | `.claude/skills/qa-funcionalidade-nova/scripts/buscar_prints.py` | e304dbb | igual, caminhos de uso trocados |

## Decisões

O que mudou no qa-gcpro e ficou de fora daqui de propósito, com data, quem decidiu e o commit de lá.

- **2026-12-28, Matheus Nascimento — C88, C132 e C133 ("Testar sem gravar": bloqueio do envio, `fulfill`, barrar
  pelo que a tela já leu). NÃO TRAZER.** Commits `d4f6e02d`, `4c300d70`. O mecanismo existe porque na paridade a
  legado é só leitura e o agente **não pode** gravar; aqui, pedir a validação de um card é o OK para operar a
  homolog, e o que grava pede OK ao testador na hora. Trazer o bloqueio criaria um segundo caminho para o mesmo
  teste, com risco de o agente achar que está autorizado a "simular" gravação. O fato aproveitável — que a legado
  também grava por GET — é da legado e não se aplica. **Reavaliar se** algum dia o QA daqui precisar medir uma
  tela sem OK para gravar.
- **2026-12-28, Matheus Nascimento — C59 (PAD da rodada anterior com linha na tabela e ☑ no "Card aprovado").
  NÃO TRAZER.** Commit `a11d5f54`. Em 9 rodadas deste repositório a coluna PAD é **0** em todas: o código entraria
  morto, num script que acabou de ser mexido pela CAND-017. **Reavaliar quando** a primeira PAD for registrada
  numa rodada daqui. A Base do `gerar_relatorio_dev.py` fica em `e304dbb` de propósito, para a próxima manutenção
  ver este commit de novo.
- **2026-12-30, Matheus Nascimento — C59, de novo. NÃO TRAZER, e a Base sobe para `a11d5f54`.** Em 11 rodadas a
  coluna PAD segue **0**. Deixar a Base parada fazia o gatilho acender em toda manutenção sem nada novo a decidir;
  a decisão fica registrada aqui e **reavalia-se na primeira PAD** registrada numa rodada daqui. Nesta mesma
  manutenção a cópia daqui recebeu a CAND-021 e a CAND-025, que o qa-gcpro não tem: na próxima sincronia, comparar
  com cuidado as funções `corrigido_do_checklist` e `celulas_da_linha`.
- **2026-12-28, Matheus Nascimento — C111, C112 (navegador) e C34, C44 e a severidade (responsividade). TRAZIDAS.**
  Commits `89a4e570` e `c8941631`. São da homolog e do UIkit, que é o terreno daqui: homolog lenta (esperar o
  elemento), Escape que fecha o modal inteiro, testar nos tamanhos mais usados em vez de varrer larguras, reteste
  contra o que foi pedido e severidade decidida pelo agente. Adaptadas tirando as referências à legado e à
  paridade. Base dessas duas cópias atualizada para `b2dd0e0c`.
