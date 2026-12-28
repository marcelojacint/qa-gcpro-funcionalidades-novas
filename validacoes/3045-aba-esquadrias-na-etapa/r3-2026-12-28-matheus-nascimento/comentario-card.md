**QA — card 3045 · aba Esquadrias na Etapa · rodada r3: APROVADO**

@Rodrigo Diniz Card aprovado, não há nada a ajustar.

**O que foi corrigido (checklist de 27/12, 2 pontos)**

- ☑ **c01b — limite de espera no "Salvar".** Conferido na homolog, no cadastro e na edição. Passados 30 s sem resposta do servidor, sai o aviso "O sistema não respondeu em 30 segundos. Feche a janela, clique em Buscar e confira se a etapa foi gravada antes de salvar de novo.", exatamente como você escreveu; o botão "SALVAR" volta a funcionar; a janela continua aberta, com o que foi digitado; e o clique seguinte grava normalmente. Medido aos 30,04 s na edição e aos 30,07 s no cadastro, com um pedido só por clique — não há reenvio. Era a Falha 02 de 24/12, aberta desde a r1, e está resolvida.
- ☐ **c01a — conferir o log do servidor.** Não feito, por falta de acesso ao Application Insights, como você mesmo registrou. Não segura a aprovação e não é pendência sua: fica anotado como lacuna. O limite de 30 s resolve o que o usuário vê, mas o caso de 24/12 — em que o servidor recebeu o pedido e **gravou** sem responder — continua sem explicação. Se alguém conseguir o acesso, vale olhar a janela entre 09:49:30 e 10:22:50 daquele dia.

**O que foi conferido nesta rodada**

Os 63 cenários da r2 foram refeitos e todos continuam conformes: a aba em último lugar, os dois ícones de ajuda com o texto verbatim, as frases cinza que trocam com o estado da caixa, o formato dos campos, o medidor da soma, o aviso da soma com a correção da r2 de pé, a regra de exibição pelo segmento, a sobrevivência do dado fora do segmento, os nove combos das telas vizinhas — intactos, como a RN-08 manda —, as travas de exclusão com as mensagens literais e a não regressão do cadastro.

O **CV-1 fechou inteiro**, com a conferência no banco que faltava desde a r1. A `Producao_EtapaEsquadrias` existe desde 23/12, com `OrdemAcompanhamento` e `PesoAcompanhamento` anuláveis e `MarcadaObra` não; não há trigger; a FK `Producao_Etapa_Producao_EtapaEsquadrias_FK1` tem `ON DELETE CASCADE`; a PK é única por `IdEtapa`, o que confirma o 1 para 1; os valores vazios estão gravados como `NULL`, não como zero; e o `20261223_EtapaAcompanhamentoEsquadrias.sql` rodou uma segunda vez sem erro, como as guardas dele prometem.

A responsividade saiu **CONFORME** em 21 itens — 7 estados em 1366×768, 768×1024 e 390×844 —, incluindo o aviso novo de 30 s, que nos três tamanhos fica dentro da janela, mostra o texto inteiro e não cobre nenhum botão.

**O que ficou fora do teste**

Dois cenários saíram do escopo desta rodada, por decisão do testador, por limitação do ambiente e não da entrega. A trava de exclusão por **passo de execução** não foi exercida: ela é inalcançável por desenho, porque o combo de etapa do passo só oferece as etapas já vinculadas à referência, e a trava da referência dispara primeiro — se você confirmar que ela é redundante por desenho, o cenário deixa de existir. E a **mesma etapa vista de duas unidades do mesmo grupo econômico** não foi comparada, porque o grupo da REPUBLICA tem uma unidade só; o lado oposto está medido, e a grid de Etapa respeita o grupo.
