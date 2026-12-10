# Triagem de correlação com a legado — card {{card}} · {{funcionalidade}}

| Campo | Valor |
|---|---|
| Card | {{card}} |
| Funcionalidade | {{funcionalidade}} |
| Tela | {{tela}} |
| Tipo do card | A PREENCHER |
| Responsável (dev) | A PREENCHER |
| Testador | {{testador}} |
| Data | {{data}} |
| Rodada | {{rodada}} |
| Status | EM TRIAGEM |
| Classificação | A PREENCHER |
| Rota | A PREENCHER |
| Confirmada por | A PREENCHER |

<!-- Status: EM TRIAGEM · CONFIRMADA (segue na qa-funcionalidade-nova) · ENCAMINHADA (PARIDADE: vai para o qa-gcpro).
Classificação: PARIDADE (todo o card é troca de tela) · MISTA (parte troca de tela, parte nova) · NOVA.
Rota: qa-funcionalidade-nova · qa-gcpro — qa-paridade-legado · as duas, na MISTA (diga quais partes vão para lá).
Confirmada por: quem confirmou e quando ("marcelojacint, 2026-12-10"). -->

## O card

- **Título:** A PREENCHER
- **Coluna no board:** A PREENCHER
- **Discriminante:** A PREENCHER <!-- algo visível que só existe com a entrega: é o primeiro cenário -->

### Critérios de aceite

<!-- Colados na íntegra, numerados, como estão no card. Sem critério escrito no card: diga isso aqui e use a
descrição — o que ela promete vira critério, numerado como "D1", "D2". -->

### Relato do dev e comentários

<!-- O comentário de entrega do dev, na íntegra; QA anterior de fora do repositório (lista de ajustes em [X]/[ ]),
com data e autor. -->

### O que o card exclui

<!-- O que o card ou o dev declararam fora: não vira cenário e não reprova. -->

## Partes da funcionalidade

<!-- Uma linha por parte testável — o que o usuário vê ou faz. Aqui não se compara nada com a legado: só se diz se há
correlação.
Tipo: cadastro · consulta · relatório · processo · parâmetro · importação · fiscal/integração · permissão · cálculo.
Correlação: TROCA DE TELA (comparação de tela: vai para a qa-paridade-legado) · COM CORRELAÇÃO (contexto, sem comparar) ·
SEM CORRELAÇÃO · A CONFIRMAR.
Onde na legado: a tela e o caminho de menu ("Comercial > Comissão > Parâmetro - Comissão Vendedor"), ou "—".
Evidência: "padroes-legado/x.md:42 (qa-gcpro)", "print T01-legado-menu", "relato do testador", "card: 'substitui a
tela X'", "catálogo sem resultado para '<termos>' + relato do testador". Sem evidência, a correlação é A CONFIRMAR.
Destino: aqui · qa-gcpro (paridade).
Modelos: os arquivos de modelos-de-teste/ que geram os cenários desta parte (só nas partes que ficam aqui). -->

| # | Parte | Tipo | Correlação | Onde na legado | Evidência | Destino | Modelos |
|---|---|---|---|---|---|---|---|

## Conclusão

<!-- A classificação em uma frase e o porquê; o que a skill conferiu e o que não (ex.: "qa-gcpro não clonado — o
catálogo da legado não foi consultado"); as partes A CONFIRMAR que seguiram como novas, com a pergunta; na MISTA,
as partes que o testador valida no qa-gcpro. -->

A PREENCHER

## Histórico

- {{data}} — triagem aberta por {{testador}}.
