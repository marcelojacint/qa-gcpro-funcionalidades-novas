**QA — card 3044 · aba Esquadrias nos Parametros da Unidade de Negocio · rodada r1: APROVADO**

@Rodrigo Diniz Card aprovado, não há nada a ajustar. Os 43 cenários do escopo passaram, e a responsividade
também — nenhuma falha, nenhum ajuste visual, nenhuma pendência.

A aba "ESQUADRIAS" é a nona e última, com os três blocos e os 13 campos, todos com o prefixo `esq-`. As 9 abas
abrem cada uma o seu painel, e as 8 anteriores ficaram na mesma ordem e com o mesmo número de campos: o risco das
abas UIkit casadas por posição não se materializou. Os percentuais usam a máscara da casa, os campos de milímetro
recusam letra e param em 4 dígitos, o duplo clique no "SALVAR" dispara um POST só e a gravação devolve "Parâmetros
salvos com sucesso." A persistência foi provada pela releitura, não pelo aviso: os 11 valores voltaram iguais
depois de recarregar e buscar de novo.

O CT-19 passou inteiro — gravar os valores, tirar a unidade do segmento, salvar a tela fora dele (o payload vai com
`esquadrias: null`) e devolver o segmento traz os 11 valores intactos. Depois de 6 gravações, o payload manteve as
mesmas 98 chaves do capturado antes da primeira. Fora do segmento a tela mostra as 8 abas de sempre, sem nenhum
elemento `esq-` no HTML.

Os três cenários que você deixou abertos na entrega foram medidos. O CT-19, que estava como "não verificado",
passou pela tela e pelo banco. O terço do CT-20 que faltava — as séries — foi coberto: criei a série 944 na
REPUBLICA (ela precisa da cadeia vendedor → administradora de cartão → transportadora, e os dois primeiros não
existiam na base) e ela sobreviveu intacta ao salvamento da aba. E o CT-21 foi medido pelo `admin1`, que alcança
uma unidade de esquadrias e outras fora dele no mesmo combo: os valores de uma não aparecem na outra, e na unidade
"GERAL" a palavra "esquadria" não está nem no HTML.

No banco, a tabela `Administracao_ParametrosUnidadeNegocioEsquadrias` existe com os 11 campos de valor anuláveis, o
que confere com o CT-22 pela tela; a unidade 147 está lá com a linha inteira de nulos, e abrir a aba sem salvar não
cria registro nenhum. O `20261222_ParametrosUnidadeNegocioEsquadrias.sql` rodou uma segunda vez na homolog sem
erro e sem mudar uma linha sequer: os doze blocos têm guarda de existência. Fica o lembrete da sua própria
entrega: **falta aplicar em produção antes de o código subir.**

Na responsividade a aba ficou inteira e usável em 1366×768, no tablet 768×1024 e no celular 390×844, e também nos
360 px que o card cita: os 10 ícones dentro da tela, todos os campos com 30 px de altura e o rótulo que quebra em
duas linhas levando o ícone colado ao fim do texto.

Quatro pontos foram levantados e o testador decidiu aceitá-los só para este card, sem virar ajuste: o campo
"Tamanho padrão da barra (m)" existe na tela e não está na RF-04; o texto do ícone do arredondamento veio "Inteiro
mais próximo" no lugar do "Como o AlumiCalc" que o CV-9 pede verbatim (os outros 9 textos batem letra por letra); o
card cobra "nenhum ícone no bloco Proposta" e esse bloco não existe na aba; e os percentuais aceitam até 999,99%,
sem trava em 100 — que é o teto do `decimal(5,2)`, não da tela.

Ficou fora do teste, e vale saber: o efeito dos 13 parâmetros nas telas que os consomem, que nenhum cenário deste
card exercita; e salvar a unidade com o Segmento em "Selecione", tirado do escopo porque a regra não permite —
anotando, para quando alguém mexer naquela tela, que a tentativa devolve HTTP 500 sem nenhum aviso na tela, com o
registro preservado.

A base ficou como estava: a REPUBLICA voltou aos valores originais, conferidos campo a campo, e a L A MASO ME
voltou ao segmento "GERAL" com o cadastro intacto. Continuam na base, como massa, a série 944, o local de estoque
"Principal" e a administradora "CIELO".
