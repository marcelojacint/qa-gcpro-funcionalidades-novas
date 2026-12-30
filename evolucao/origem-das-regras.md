# Origem das regras

O porquê de cada regra promovida, com os precedentes, palavra por palavra. O corpo das skills e dos modelos fica com a
regra curta e a marca `*(CAND-NNN, promovida em …)*`; aqui fica a história. Ler quando precisar entender por que uma
regra existe ou antes de alterá-la.

Formato:

```
## CAND-NNN — <regra>

- **Onde está:** <arquivo e seção>
- **Promovida em:** <data>, por <quem>, na manutenção <data>
- **Por quê:** <o atrito ou o erro que ela evita, com o impacto>
- **Precedentes:** <card rN, data, testador — o que aconteceu>, um por linha
- **Revalidar se:** <o mecanismo que, mudando, a invalida (depende-de)>
```

## CAND-019 — Olhe o terreno antes de escrever o esperado que depende dele

- **Onde está:** `.claude/skills/qa-funcionalidade-nova/references/montar-cenarios.md`, "Pré-condições e massa"
- **Promovida em:** 2026-12-30, por Matheus Nascimento, na manutenção de 2026-12-30 — a primeira pelo critério de
  um testador só (3 cards diferentes e o OK dele, item a item)
- **Por quê:** o esperado escrito sobre uma base que ninguém olhou erra por premissa, e o erro só aparece na
  execução, quando o passo a passo já foi ao testador. Relato do dev descreve a base dele; o roteiro do card não é o
  terreno da tela; consulta com coluna suposta gasta uma ida ao testador.
- **Precedentes:**
  - card 3041 r1, 2026-12-21, Matheus Nascimento — a massa indicada pelo dev estava fora do alcance do login do QA.
  - card 2955 r1, 2026-12-22, Matheus Nascimento — o CT-01 do card não bastava como roteiro: a tela exige mais quatro
    campos que nenhum passo previa.
  - card 3044 r1, 2026-12-27, Matheus Nascimento — o "ok" do dev sobre as grades da unidade não tinha lastro (estavam
    vazias), e as consultas usaram `IdUnidadeNegocio` numa tabela cuja chave é `IdParametroUnidadeNegocio`.
- **Revalidar se:** a homolog passar a ter massa fixa e conhecida por card (aí o "olhar antes" vira conferir a massa).

## CAND-021 — O retorno do reteste sai do checklist entregue, e só o confirmado vira ☑

- **Onde está:** `.claude/skills/qa-funcionalidade-nova/scripts/gerar_relatorio_dev.py` (`corrigido_do_checklist`,
  `celulas_da_linha`) e `references/reteste.md`, "O retorno ao dev no reteste"
- **Promovida em:** 2026-12-30, por Matheus Nascimento, na manutenção de 2026-12-30 (risco ao resultado: o retorno
  diria ao dev que ele fez o que não fez)
- **Por quê:** o "O que foi corrigido" é o que o dev lê primeiro, e o script o montava a partir dos **itens** do
  relatório anterior, não dos **pontos** do checklist, e só no card aprovado. Num reteste reprovado não saía nada;
  no aprovado, tudo saía ☑. E a contagem dos não verificados lia o texto em qualquer coluna, inclusive a "Antes".
- **Precedentes:**
  - card 3045 r3, 2026-12-28, Matheus Nascimento — contou 4 não verificados quando eram 2, e escreveu "1 ponto" para
    um checklist de 2, com o `c01a` não feito.
  - card 2674 r2, 2026-12-30, Matheus Nascimento — o rascunho do reteste reprovado saiu sem o "O que foi corrigido";
    os 11 pontos foram escritos à mão. Com o script novo, na cópia de teste, saíram 8 ☑ e 3 ☐ "(conferir)" — os três
    da r1 que eram observações, que a revisão confirma olhando o que se mediu.
- **Revalidar se:** o formato do `checklist-dev.json` mudar (a CAND-024 propõe acrescentar a fonte a cada ponto).

## CAND-025 — Barra escapada é texto, e print que não chegou a `anexos-dev/` avisa

- **Onde está:** `.claude/skills/qa-funcionalidade-nova/scripts/gerar_relatorio_dev.py` (`IMAGEM`,
  `SEPARADOR_CELULA` e o aviso depois de gravar)
- **Promovida em:** 2026-12-30, por Matheus Nascimento, na manutenção de 2026-12-30 (risco à evidência, 1 ocorrência)
- **Por quê:** a skill manda escrever `\|` dentro de célula de tabela, e o script cortava a célula ali: o texto
  alternativo quebrava, o print não era copiado e a falha ia ao dev com imagem quebrada, **sem aviso**.
- **Precedentes:**
  - card 2674 r2, 2026-12-30, Matheus Nascimento — o P44, segundo print da FAL-05 (a principal da rodada), ficou fora
    de `anexos-dev/`; só se viu lendo o rascunho.
- **Revalidar se:** o modelo de relatório deixar de pôr os prints em tabela.

## CAND-006 — Evidência efêmera se captura no instante, nunca depois

- **Onde está:** `.claude/skills/qa-funcionalidade-nova/references/navegador.md`, "Tropeços conhecidos"
- **Promovida em:** 2026-12-28, por Matheus Nascimento, na manutenção de 2026-12-28
- **Por quê:** o erro é silencioso e tem a forma de um resultado. Quem lê a tela depois do aviso sumir escreve "a
  tela não avisa nada" — uma afirmação forte, que vira falha e volta o card. Três coisas somem: o aviso
  (`#toast-container`), o campo preenchido por carregamento assíncrono e a requisição de rede, que não sobrevive a
  um recarregamento. A regra separa "não vi" de "não existe": sem observador instalado antes da ação, o que se tem
  é ausência de medição, não ausência do aviso.
- **Precedentes:**
  - card 2955 r1, 2026-12-22, Matheus Nascimento — registrei que a tela barrava "sem nenhuma mensagem"; ela mostra
    quatro avisos, e eu li o toast 10 s depois, quando já havia sumido.
  - card 3045 r1, 2026-12-24, Matheus Nascimento — o painel de rede do agente não reteve a requisição depois de
    recarregar a página; a evidência do travamento teve de ser capturada no instante.
  - card 3044 r1, 2026-12-27, Matheus Nascimento — "ADICIONAR SERIE" parecia não fazer nada; com `MutationObserver`
    no `document.body`, lido 1,2 s depois do clique, apareceu "Informe a transportadora da série 944."
- **Revalidar se:** o componente de aviso das telas novas mudar (`depende-de: componentes-homolog`).

## CAND-001 + CAND-009 + CAND-016 — Prove que a ação aconteceu antes de ler o resultado

- **Onde está:** `.claude/skills/qa-funcionalidade-nova/references/navegador.md`, "Tropeços conhecidos"
- **Promovida em:** 2026-12-28, por Matheus Nascimento, na manutenção de 2026-12-28 (três candidatos fundidos)
- **Por quê:** os três atritos tinham mecanismos diferentes e **a mesma assinatura**: a ação não aconteceu, nada
  deu erro, e o print saiu com cara de evidência legítima. Separados, cada um era um tropeço isolado de uma
  rodada; juntos, são a regra geral de que o estado da tela depois de uma ação se verifica, não se presume. Foram
  fundidos porque três regras vizinhas no mesmo arquivo competem pela atenção e nenhuma é lembrada; uma só, com as
  três manifestações nomeadas, é operável.
- **Precedentes:**
  - card 3041 r1, 2026-12-21, Matheus Nascimento (CAND-001) — com a modal "EDITAR UNIDADE DE NEGOCIO" aberta, a
    navegação para três telas não aconteceu e os prints saíram sem erro nenhum. A ausência da aba teria sido lida
    em três telas que nunca abriram.
  - card 2674 r1, 2026-12-23, Matheus Nascimento (CAND-009) — a sessão da legado caiu no meio da leva e o print
    seguinte mostrou a tela de login, sem erro.
  - card 3045 r2, 2026-12-27, Matheus Nascimento (CAND-016) — a confirmação de exclusão tem "CANCELAR"/"EXCLUIR",
    e o clique procurando "OK" não achou botão: a confirmação ficou aberta, nada foi confirmado, e a grid
    inalterada era indistinguível de uma trava funcionando. Havia três travas a medir na rodada.
- **Revalidar se:** o componente de confirmação das telas novas mudar (`depende-de: componentes-homolog`).

## CAND-020 — A máscara é de cada campo, e se mede nele

- **Onde está:** `.claude/skills/qa-funcionalidade-nova/references/navegador.md`, "Tropeços conhecidos"; e
  `assets/modelo-catalogo-funcionalidade.md`, "Regras confirmadas"
- **Promovida em:** 2026-12-28, por Matheus Nascimento, na manutenção de 2026-12-28
- **Por quê:** é a premissa errada mais recorrente do repositório — quatro rodadas, três cards — e a única que já
  **escreveu dado errado numa base compartilhada**. A tela do GCPro mistura, no mesmo formulário, campos com
  máscara da direita para a esquerda e campos sem máscara, sem nada que os distinga visualmente. A segunda ponta
  da regra (o catálogo registra campo a campo) existe porque no 3043 r2 o erro veio **do próprio catálogo**: a r1
  tinha medido certo e o texto generalizou. Catálogo errado é pior que catálogo ausente, porque o reteste confia
  nele e não remede.
- **Precedentes:**
  - card 3042 r1, 2026-12-21, Matheus Nascimento — supus máscara decimal em "peso" e "tamanho da barra"; são
    campos livres.
  - card 3043 r1, 2026-12-23, Matheus Nascimento — supus que "22,5" ficasse "22,5" na margem; "2250" fica "22,50".
  - card 3043 r2, 2026-12-27, Matheus Nascimento — o catálogo generalizou a máscara da margem para os campos de mm.
  - card 3044 r1, 2026-12-28, Matheus Nascimento — ao restaurar a "Folga padrão (mm)", "500" gravou "500,00" e
    "777" gravou "777,00" na base de homologação, até a conferência campo a campo.
- **Revalidar se:** a biblioteca de máscara das telas novas mudar (`depende-de: componentes-homolog`).

## CAND-005 — IDs de exemplo não podem ser IDs reais

- **Onde está:** `assets/modelo-relatorio.md` (tabela de cenários) e `scripts/conferir_relatorio.py` (aviso)
- **Promovida em:** 2026-12-28, por Matheus Nascimento, na manutenção de 2026-12-28
- **Por quê:** o dano veio nos dois sentidos a partir da mesma causa. No 3042 r1 a medição verdadeira foi gravada
  **dentro** do comentário de exemplo e o conferidor não a leu: um cenário medido ficou contado como não medido.
  No 3043 r1 foi o contrário: um script de atualização em massa casou os IDs de exemplo e sobrescreveu as três
  linhas, que tiveram de ser restauradas à mão. Nos dois casos o conferidor ficou mudo, porque não lê comentário.
  O aviso novo fecha essa cegueira: medição com Status dentro de `<!-- -->` passa a ser dita em voz alta.
- **Precedentes:** card 3042 r1 e card 3043 r1, 2026-12-21 e 2026-12-23, Matheus Nascimento (acima).
- **Revalidar se:** o formato do `modelo-relatorio.md` mudar de tabela para outra estrutura.

## CAND-017 — Zero item encontrado não é "card aprovado"

- **Onde está:** `scripts/gerar_relatorio_dev.py`
- **Promovida em:** 2026-12-28, por Matheus Nascimento, na manutenção de 2026-12-28
- **Por quê:** o script decidia pela contagem de itens, e contagem zero tem dois significados opostos: nada foi
  encontrado porque está tudo certo, ou nada foi encontrado porque não se olhou. O retorno gerado dizia "Card
  aprovado, não há nada a ajustar" num card com 8 de 44 cenários não verificados — texto que vira comentário no
  Azure e que o dev lê como liberação. Agora o Resultado do cabeçalho manda: INCONCLUSIVO abre dizendo que a
  rodada **não** fecha como aprovada e lista o que ficou sem verificar, com o motivo; NÃO CONFORME sem nenhum item
  recusa gerar, porque os números e o Resultado não batem.
- **Precedentes:** card 3044 r1, 2026-12-27, Matheus Nascimento — o `relatorio-dev.md` gerado teve de ser
  reescrito à mão, e o comentário publicado no card precisou de correção no dia seguinte.
- **Revalidar se:** os nomes dos Resultados mudarem (CONFORME, INCONCLUSIVO, NÃO CONFORME).

## CAND-003 — A página do dev sai como documento HTML completo

- **Onde está:** `scripts/gerar_pagina_dev.py`
- **Promovida em:** 2026-12-28, por Matheus Nascimento, na manutenção de 2026-12-28
- **Por quê:** o arquivo começava em `<title>`, sem `<!DOCTYPE html>`, sem `<html>`/`<head>` e sem a
  `<meta name="claude:search">`. O servidor de artefatos recusa conteúdo que não se leia como HTML, então toda
  rodada que gerava a página precisava de um remendo à mão no scratchpad antes de publicar — trabalho repetido e
  sujeito a esquecimento. A busca é montada do card e da rodada, sem nome de pessoa.
- **Precedentes:** card 3041 r1, 2026-12-21, Matheus Nascimento — remendado à mão; acontecia em toda rodada.
- **Revalidar se:** o servidor de artefatos passar a aceitar fragmento, ou pedir outra meta.
