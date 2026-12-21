**QA — card 3041 · Segmento Esquadrias e regra de exibicao da aba · rodada r1: REPROVADO**

@Rodrigo Diniz Favor ajustar

A entrega foi testada na homologação e o que está no ambiente funciona: o segmento "ESQUADRIAS" aparece na lista da
tela de Unidade de Negócio com o id 7, a unidade grava nele e reabre com o valor, sem perder nenhum outro campo. A
regra de back-end confere com o que o card pediu — a constante `SegmentoUnidadeNegocio.Esquadrias` vale 7, o
`EhEsquadriasAsync` recebe a unidade por parâmetro em vez de ler a sessão, e o `ProdutoTerceiroLegendaService` do
segmento Veículos ficou como estava. Falta um ponto, e ele é de registro, não de código.

**Falhas**

**Falha 01: O id do segmento não foi levantado nem registrado para produção**

O critério de verificação 1 do card pede o id "levantado com o DBA e registrado no card, para homologação **e
produção**" — e a premissa PV-01 da User Story #3040 explica por quê: a chave de `Administracao_Segmento` não é
identity, o valor vai explícito no `INSERT`, então ele precisa estar reservado nos dois ambientes antes do script
rodar. Em homologação isso está resolvido: o id 7 foi aplicado e está funcionando, como o print abaixo mostra. Para
produção, o seu próprio comentário de entrega de 21/12 diz o contrário do critério — "Falta em produção, onde
precisa rodar antes de o código subir. Confirmar se o id 7 está livre lá".

Para chegar ao ponto: abrir o card 3041 no Azure DevOps, ler o critério de verificação 1 e, logo abaixo, o
comentário de entrega de 21/12.

Para considerar corrigido, basta o card trazer, em comentário, a resposta do DBA dizendo qual id está livre em
produção. Se não for o 7, o card diz qual é — e aí o ajuste não é só no script: a constante
`SegmentoUnidadeNegocio.Esquadrias = 7` vai junto, e com ela as Tasks 3042 a 3045, que dependem dela. Vale lembrar
que o script tem guarda e para sozinho se o 7 já estiver ocupado lá ("O id 7 ou o nome ESQUADRIAS já está em uso em
`Administracao_Segmento`. Nada foi incluído."), o que evita o estrago no banco mas trava a implantação — que é
justamente o risco que a User Story nomeia: "Se o script não rodar no ambiente, a aba não aparece e o card parece
não entregue."

Tela homologação:

_(print 01-falha-01-homolog-reabrir-segmento-esquadrias.png — no PDF anexo card-3041-20261221-R1.pdf)_

**O que ficou sem testar**

Três cenários não puderam ser executados, e nenhum deles aponta problema — ficam registrados para você saber o que
não foi coberto:

- rodar o script `20261221_SegmentoEsquadrias.sql` duas vezes seguidas, para provar a idempotência: depende de
  acesso ao banco. Pela leitura, a guarda de id e nome impede a segunda inserção e não derruba o deploy;
- marcar e gravar o segmento na unidade "ALUMINIO TESTE", a do seu comentário: ela é do grupo "GCPro Demonstração",
  fora do alcance do login do QA. O mesmo teste foi feito na "MN VARIEDADES", do grupo MetalVale, e passou;
- a regressão do segmento "VEÍCULOS": não há unidade nesse segmento na base alcançável. Por leitura do commit, o
  `ProdutoTerceiroLegendaService` não foi tocado.

A responsividade foi dispensada nesta rodada: o card não criou nem alterou tela.
