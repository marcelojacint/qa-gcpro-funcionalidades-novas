# Modelo de teste — permissões e acesso

Quem vê e quem faz: permissão nova, ação restrita a um perfil, dado restrito a uma unidade de negócio ou empresa.
Toda permissão se testa com **controle positivo e negativo**: quem tem consegue, quem não tem não consegue — um só
dos lados não prova nada.

## Antes de montar

- Monte com o testador a matriz: perfis (ou usuários) × ações que o card cita. Cada célula é um cenário.
- O usuário padrão da homolog (`admin1`) costuma ter tudo: ele é o controle positivo, não o negativo. O usuário sem a
  permissão é massa — combine com o testador quem cria e como volta ao estado de antes.
- Ao trocar de usuário, confira no topo do menu quem está logado antes de concluir qualquer coisa.

## Cenários

| # | Cenário | Esperado típico | Fonte |
|---|---|---|---|
| A01 | Com a permissão: cada ação do card | funciona | Card |
| A02 | Sem a permissão: o menu | o item não aparece | Card |
| A03 | Sem a permissão: a URL da tela digitada direto | barra (aviso ou volta para a inicial), sem mostrar dado | Card / Modelo |
| A04 | Sem a permissão: o botão na tela, a ação da linha da grid | não aparece ou fica desabilitado; se aparece, barra ao clicar | Card |
| A05 | Permissão de ver sem a de mudar | vê os dados; "SALVAR", "EXCLUIR" e afins ausentes ou barrados | Card |
| A06 | Usuário de uma unidade de negócio: registros de outra | não vê, ou vê só o que o card diz | Card / Legado |
| A07 | Permissão retirada com o usuário logado | vale a partir de quando o card diz (na hora, no próximo login) | Card / Sem fonte |
| A08 | A permissão nova na tela de perfis | existe, com o nome do card, e grava | Card |

## Armadilhas do GCPro

- **"Não apareceu" não prova bloqueio:** prove primeiro que o mesmo caminho mostra o item para quem tem a
  permissão (controle positivo), com o mesmo registro.
- **Ausência de efeito não é recusa:** se o clique não fez nada, confira se a ação chegou a ser barrada pela
  permissão (aviso, resposta) ou se parou antes por outro motivo (campo obrigatório).
- **Mexer em perfil é gravar em ambiente compartilhado:** OK do testador e devolução no fim, anotados no Histórico.
