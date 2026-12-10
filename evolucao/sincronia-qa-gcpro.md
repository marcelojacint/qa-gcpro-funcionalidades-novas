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
| `.claude/skills/qa-responsividade/` | `.claude/skills/qa-responsividade/` | e304dbb | adaptada: chamada pela qa-funcionalidade-nova, sem reteste pontual |
| `.claude/skills/qa-paridade-legado/references/navegador.md` | `.claude/skills/qa-funcionalidade-nova/references/navegador.md` | e304dbb | cabeçalho, autorização e ambientes reescritos (só a homolog; a legado só na triagem, para ver se há correlação); o resto copiado |
| `.claude/skills/qa-paridade-legado/scripts/gerar_relatorio_dev.py` | `.claude/skills/qa-funcionalidade-nova/scripts/gerar_relatorio_dev.py` | e304dbb | adaptado: falhas (FAL) no lugar das divergências; o código das DIV ficou, sem uso, para facilitar a sincronia |
| `.claude/skills/qa-paridade-legado/scripts/gerar_pagina_dev.py` | `.claude/skills/qa-funcionalidade-nova/scripts/gerar_pagina_dev.py` | e304dbb | adaptado: "Falha" nos itens |
| `.claude/skills/qa-paridade-legado/scripts/preparar_entrega_dev.py` | `.claude/skills/qa-funcionalidade-nova/scripts/preparar_entrega_dev.py` | e304dbb | adaptado: "Falha" nos itens |
| `.claude/skills/qa-paridade-legado/scripts/print_colado.py` | `.claude/skills/qa-funcionalidade-nova/scripts/print_colado.py` | e304dbb | igual |
| `.claude/skills/qa-paridade-legado/scripts/montar_comparacao.py` | `.claude/skills/qa-funcionalidade-nova/scripts/montar_comparacao.py` | e304dbb | igual, caminhos de uso trocados |
| `.claude/skills/qa-paridade-legado/scripts/recortar_print.py` | `.claude/skills/qa-funcionalidade-nova/scripts/recortar_print.py` | e304dbb | igual, caminhos de uso trocados |
| `.claude/skills/qa-paridade-legado/scripts/buscar_prints.py` | `.claude/skills/qa-funcionalidade-nova/scripts/buscar_prints.py` | e304dbb | igual, caminhos de uso trocados |

## Decisões

O que mudou no qa-gcpro e ficou de fora daqui de propósito, com data, quem decidiu e o commit de lá.

Nenhuma até agora.
