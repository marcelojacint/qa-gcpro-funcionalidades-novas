# Modelo de teste — consulta e grid

Filtro novo, grid nova, coluna nova, ação nova na linha da grid. Junte com `transversal-telas-novas.md`.

## Cenários

| # | Cenário | Esperado típico | Fonte |
|---|---|---|---|
| G01 | Abrir a tela: filtros, valores padrão, grid inicial | os filtros e padrões do card (ex.: período do mês corrente) | Card / Legado |
| G02 | "Buscar" sem filtro (ou com o padrão) — uma vez, medindo o tempo | traz o resultado sem erro, em tempo razoável | Modelo |
| G03 | Cada filtro sozinho, com um valor que existe | só os registros que atendem | Card / Legado |
| G04 | Filtro de texto com parte do valor, maiúsculas e sem acento | parcial ou exato, como o card ou a legado — conferir qual | Card / Legado |
| G05 | Dois filtros juntos | os registros que atendem aos dois | Modelo |
| G06 | Filtro que não traz nada | mensagem de lista vazia; nada de erro | Modelo |
| G07 | Período com início depois do fim; data impossível | barra com aviso ao "Buscar" | Padrão |
| G08 | Colunas: títulos, formatos (data, moeda, CPF/CNPJ, casas decimais) | os do card e do padrão das telas novas | Card / Padrão |
| G09 | O mesmo registro na grid e no detalhe | os mesmos valores | Modelo |
| G10 | Ordenação padrão e ao clicar no título | a do card (ou da legado); clicar inverte | Card / Legado |
| G11 | Paginação: avançar, última página, contador | "Total: N registro(s)" bate com a soma das páginas | Padrão / Modelo |
| G12 | Cada ação da linha (visualizar, editar, excluir, imprimir…) | faz o que diz, no registro da linha | Card |
| G13 | Ação da linha num registro em situação que não permite | a ação some, fica desabilitada ou barra com aviso | Card |
| G14 | Seleção múltipla e ação em lote, se houver | age só nos marcados | Card |
| G15 | Totalizador da grid | bate com a soma das linhas filtradas (não só da página) | Card / Modelo |
| G16 | Valor longo numa célula | aparece inteiro, quebra ou tem como ler (tooltip, detalhe) | Modelo |
| G17 | Coluna nova também na impressão e na exportação, se a tela tem | aparece igual | Card |

## Armadilhas do GCPro

- **Busca sem filtro e relatório pesado: uma vez, medindo o tempo.** Legado e homolog dividem o servidor de banco;
  passou de ~20 s, não repita — anote e siga.
- **Espere carregar antes de concluir ausência:** listas de filtro chegam depois da tela.
- **Bases iguais:** como legado e homolog usam o mesmo banco, numa parte com par na legado compare o valor do mesmo
  registro, não só o formato.
