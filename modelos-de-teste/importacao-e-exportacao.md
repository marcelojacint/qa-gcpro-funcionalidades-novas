# Modelo de teste — importação e exportação

Arquivo que entra (planilha, XML, TXT) ou sai (planilha, arquivo para outro sistema). A massa são arquivos: monte-os
antes, um por cenário, numa pasta do scratchpad (fora do repositório), com nome que diga o caso.

## Cenários

| # | Cenário | Esperado típico | Fonte |
|---|---|---|---|
| I01 | Arquivo modelo do card, válido, poucas linhas (grava) | importa tudo; aviso com a contagem | Card |
| I02 | Reabrir os registros importados | campo a campo como no arquivo | Modelo |
| I03 | Arquivo vazio; só o cabeçalho | barra com aviso; nada gravado | Modelo |
| I04 | Layout errado (coluna faltando, fora de ordem, a mais) | barra com aviso que diz a coluna | Card / Modelo |
| I05 | Uma linha inválida no meio (data impossível, número com texto, obrigatório vazio) | o card diz: tudo ou nada, ou importa as boas e lista a ruim — sem dizer, CONF | Card / Sem fonte |
| I06 | Linha duplicada no arquivo; registro que já existe na base | o card diz: atualiza, ignora ou barra | Card |
| I07 | Acentos e "ç" (UTF-8 e ANSI) | gravados certos | Modelo |
| I08 | Número com vírgula decimal e com milhar ("1.234,56") | lido como 1234,56 | Modelo |
| I09 | Extensão errada (.pdf renomeado, .xls no lugar de .xlsx) | barra com aviso, sem erro do sistema | Modelo |
| I10 | Arquivo grande (o maior que o card prevê) — uma vez, medindo o tempo | termina, ou avisa o limite | Card / Modelo |
| I11 | Importar o mesmo arquivo duas vezes | o card diz; nada duplicado sem aviso | Card / Modelo |
| I12 | Exportar: abrir o arquivo gerado | colunas do card, acentos certos, números como número, datas como data | Card / Modelo |
| I13 | Exportar com filtro que não traz nada | aviso, ou arquivo só com o cabeçalho, como o card diz | Card |

## Armadilhas do GCPro

- **Importar grava em massa:** peça o OK com a contagem de registros e como desfazer (excluir os importados pelo
  prefixo `QA`). Na legado, só até a pré-visualização, sem confirmar.
- **Arquivo de teste não vai para o repositório** se tiver dado pessoal real; use dados inventados com prefixo `QA`.
