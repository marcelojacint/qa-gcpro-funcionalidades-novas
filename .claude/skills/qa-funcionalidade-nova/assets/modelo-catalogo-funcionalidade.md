# Funcionalidade — <nome>

O que a funcionalidade faz na homolog, confirmado em validações. É o ponto de partida do reteste e de todo card
que mexer na mesma área. Cada item traz a fonte: `(card NNNN rN, AAAA-MM-DD, testador)`.

Só entra o que foi visto (print, ação testada, relato do testador) e o que o testador decidiu. O que admite mais
de uma leitura entra com "(a confirmar)". Fato novo que contradiz um item: corrija o item e mantenha as duas
fontes. Seção sem fato fica vazia.

## Onde fica

<!-- Menu e tela na homolog ("Comercial > Pedido > Aprovação"); unidades de negócio onde aparece; perfis que veem. -->

## Correlação com a legado

<!-- O que a triagem confirmou: a correlação de contexto (onde a legado tem algo relacionado) e as partes de troca de
tela que foram para a paridade, no qa-gcpro. Não é oráculo: aqui nada se compara com a legado. -->

## Regras confirmadas

<!-- Uma linha por regra, com o texto literal das mensagens: "Sem vendedor, o 'SALVAR' barra com 'Informe o
vendedor.'"

Máscara de campo se registra **campo a campo**, nunca por bloco ou por tela: na mesma tela convivem campos com
máscara da direita para a esquerda e campos sem máscara nenhuma. Generalizar aqui faz o reteste seguinte errar
confiando no catálogo, e restaurar a base com a máscara errada grava valor errado. Diga o que foi digitado e o
que ficou: '"7777" fica "77,77"' · '"500" fica "500,00"' — e a faixa em que ela age, quando depende do número
de dígitos: '"12" fica 12; só a partir de 3 dígitos "225" fica "2,25"'. (CAND-020, promovida em 2026-12-28; faixa
acrescentada em 2026-12-30, pelo 3045 r3.) -->

## Parâmetros que mudam o comportamento

<!-- Parâmetro, tela onde fica, valor padrão e o efeito de cada valor. -->

## Decisões do testador

<!-- CONF aceitas (melhoria ou "fica assim"), com card, rodada, quem e data. -->

## Massa útil

<!-- Registros e contas que serviram ao teste e continuam na homolog: "pedido 98765 (QA aprovação), unidade LOJA". -->

## Ainda não visto

<!-- O que fez falta conferir e não deu (sem dado na base, sem permissão), com (fez falta: card NNNN rN). -->
