# Modelo de teste — cálculo e totalização

Comissão, custo, preço, desconto, imposto, total, saldo: todo número que a funcionalidade calcula. O esperado é um
**número calculado antes**, à mão ou em planilha, com a fórmula do card — nunca o que a tela mostrou.

## Antes de montar

- Escreva a fórmula do card com o testador, com a ordem das operações e o arredondamento (em que casa, para cima,
  para baixo ou comercial). Sem fórmula no card: a da legado, se a triagem achou par (PARECIDA NA LEGADO); sem as
  duas, a fórmula é pergunta (CONF) antes de qualquer cenário.
- Monte uma planilha no scratchpad com cada caso e o resultado esperado; cite o valor esperado no cenário.

## Cenários

| # | Cenário | Esperado típico | Fonte |
|---|---|---|---|
| K01 | Caso simples, números redondos | o valor da fórmula | Card / Legado |
| K02 | Caso com centavos que obrigam arredondamento (ex.: 3 parcelas de R$ 100,00) | arredonda como o card diz; a soma das partes fecha o total | Card / Modelo |
| K03 | Zero (quantidade, preço, percentual) | o resultado da fórmula, sem erro nem divisão por zero | Modelo |
| K04 | Negativo onde não cabe (desconto maior que o preço) | barra com aviso, ou o card diz o que acontece | Card |
| K05 | Percentual no limite (0, 100) e fora dele (100,01) | aceita os limites; barra o de fora, se o card limita | Card |
| K06 | Valor grande (o maior que a tela aceita) | sem estourar, sem notação estranha, formatado | Modelo |
| K07 | Mudar um insumo do cálculo (preço, quantidade, percentual) | recalcula na hora ou quando o card diz | Card |
| K08 | O mesmo número na tela, na grid, na impressão e na exportação | igual em todos, com o mesmo arredondamento | Modelo |
| K09 | PARECIDA NA LEGADO: o mesmo registro e o mesmo período nas duas | o mesmo valor | Legado |
| K10 | Total da grid ou do documento | soma das linhas (todas, não só a página) | Modelo |
| K11 | Cálculo que depende de parâmetro ou de tabela (faixa de comissão, tabela de preço) | muda com o parâmetro, como o card diz | Card |

## Armadilhas do GCPro

- **Bases iguais ajudam:** legado e homolog usam o mesmo banco, então o mesmo registro dá o mesmo insumo nas duas —
  diferença de valor é diferença de cálculo, não de dado.
- **Arredondamento só aparece em caso feio:** escolha valores que não fecham (1/3, 0,005) de propósito.
- **Formatação esconde valor:** a tela pode mostrar 2 casas e guardar 4; confira na impressão, na exportação ou com o
  testador, antes de concluir que o cálculo bate.
