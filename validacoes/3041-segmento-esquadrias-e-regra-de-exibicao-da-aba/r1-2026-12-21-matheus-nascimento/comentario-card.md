**QA — card 3041 · Segmento Esquadrias e regra de exibicao da aba · rodada r1: APROVADO**

@Rodrigo Diniz Card aprovado, não há nada a ajustar.

A entrega foi testada na homologação e faz o que o card pediu. O segmento "ESQUADRIAS" aparece na lista da tela de
Unidade de Negócio com o id 7, a unidade grava nele, reabre com o valor e não perde nenhum outro campo — as quatro
abas do cadastro foram conferidas campo a campo, e a imagem da unidade também sobreviveu. A regra de back-end
confere: a constante `SegmentoUnidadeNegocio.Esquadrias` vale 7 e está num lugar só, o `EhEsquadriasAsync` recebe a
unidade por parâmetro em vez de ler a sessão (é o que vai permitir a RN-04 na Task 4) e o
`ProdutoTerceiroLegendaService` do segmento Veículos ficou como estava. Nenhuma aba "Esquadrias" aparece em
Matéria-Prima, Linha, Etapa ou Parâmetros - Unidade de Negócio, como você adiantou — elas vêm nas tasks 3042 a 3045.
O id de produção, que faltava na primeira rodada, foi registrado no seu comentário das 17:41.

Fica só uma observação, que não pesa no resultado e não volta o card — é lembrete para a hora de subir.

**Observações**

**Observação 01: O id 7 está reservado em produção por conferência de tela, e o script ainda não rodou lá**

**Onde:** card 3041 → comentário de 21/12/2026 17:41, de Rodrigo Diniz (id 3409764)

**Como reproduzir:** abrir o card 3041 no Azure DevOps → ler o último comentário.

**Observado:** o registro que faltava chegou. O dev conferiu produção pelo próprio campo "Segmento" da tela de Unidade de Negócio, listou os ids em uso — 1 GERAL, 2 METALURGICA, 3 VEÍCULOS, 4 ALIMENTOS, 5 JOIAS, 6 QUÍMICA — e registrou que o **7 está livre** e fica reservado para ESQUADRIAS, o mesmo id de homologação.

**Atenção:** duas coisas ficam de pé para o deploy, e nenhuma é falha deste card. Primeira: a conferência foi pela tela, não por consulta do DBA; ela mostra o que existe **hoje**, e nada impede outro card de ocupar o id 7 entre esse registro e o `INSERT`. Segunda: o script `20261221_SegmentoEsquadrias.sql` ainda não rodou em produção, e precisa rodar lá antes de o código ir para a `master` — o próprio dev registrou isso.

**Sugestão ao dev:** rodar o script em produção logo antes da subida e conferir o retorno; a guarda do script avisa, sem incluir nada, se o 7 tiver sido ocupado nesse meio-tempo.

_(o print da unidade "MN VARIEDADES" reaberta com "Segmento" = "ESQUADRIAS" está na pasta da rodada, no QA. Card aprovado: não há PDF de correções nesta rodada.)_

**O que ficou fora do escopo desta rodada**

Três cenários saíram do escopo por decisão do testador, por dependerem de acesso que o QA não tem agora. Nenhum
deles aponta problema; ficam registrados para você saber o que não foi coberto:

- rodar o `20261221_SegmentoEsquadrias.sql` duas vezes seguidas, para provar a idempotência: depende de acesso ao
  banco. Pela leitura, a guarda de id e de nome impede a segunda inserção e não derruba o deploy;
- marcar e gravar o segmento na unidade "ALUMINIO TESTE", a do seu comentário: ela é do grupo "GCPro Demonstração",
  fora do alcance do login do QA. O mesmo teste foi feito na "MN VARIEDADES", do grupo MetalVale, e passou;
- a regressão do segmento "VEÍCULOS": não há unidade nesse segmento na base alcançável. Por leitura do commit, o
  `ProdutoTerceiroLegendaService` não foi tocado.

A responsividade foi dispensada nesta rodada: o card não criou nem alterou tela.
