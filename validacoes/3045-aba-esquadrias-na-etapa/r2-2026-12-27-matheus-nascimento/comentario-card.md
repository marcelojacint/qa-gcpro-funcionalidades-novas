**QA — card 3045 · aba Esquadrias na Etapa · rodada r2: REPROVADO**

@Rodrigo Diniz Favor ajustar

**O que foi corrigido (checklist de 24/12, 2 pontos)**

☑ Falha 01: a soma fora de 100% não avisa quando a etapa salva fica sem peso — **corrigida.** Medida nas quatro condições: etapa sem peso com a soma das outras em 60% → avisou; a mesma com a soma em 110% → avisou; etapa com peso e soma em 96% → avisou; soma em exatamente 100%, com peso e sem peso → não avisou. O gatilho deixou de ser o peso da própria etapa e passou a ser a soma do grupo, que é o que o RN-07 pede, e o aviso não virou "sempre".

☐ Falha 02: um salvamento da aba ficou sem resposta, com o botão travado — **continua aberta**, agora como a Falha 01 abaixo.

1 dos 2 pontos está resolvido.

Tela homologação (a correção da Falha 01):

_(print 01-corrigido-homolog-aviso-soma-110-etapa-sem-peso.png — no PDF anexo card-3045-20261227-R2.pdf)_

**O que precisa ser ajustado (1 ponto)**

**Falha 01: um salvamento da aba ficou sem resposta, com o botão travado (era a Falha 02 de 24/12)**

**Onde:** PCP > Produção > Etapa → "Editar" → aba "Esquadrias" → "Salvar"

**Como reproduzir:** **não reproduzida nesta rodada.** Vista uma vez em 24/12, na primeira gravação da aba da etapa "QA ETAPA 3045 A" (ordem 2, peso 36,00, "Marcada na obra" marcada; a soma ficou em 136%), logo depois de criar a etapa sem tocar na aba. Nesta rodada foram 20 gravações na mesma tela — criação, edição, duplo clique, vínculos de banho e complemento e três exclusões —, todas com resposta; a mais lenta levou 3,7 s.

**Fonte do esperado:** Modelo (regra universal: sem erro do sistema, o usuário não fica sem saber se gravou) — mantida como falha por decisão do testador em 27/12, depois do seu retorno.

**Esperado:** o "Salvar" responde: ou o toast de sucesso, ou uma mensagem de erro. O usuário nunca fica sem saber se gravou.

**Homolog (observado):** em 24/12 o `POST /PCP/Etapa/Atualizar` ficou pendente por mais de 40 segundos, sem status, com o botão " Salvar" `disabled`, o spinner rodando e a janela aberta, sem nenhuma mensagem; os três valores tinham sido gravados. Sobre a publicação da homolog das 10:20 às 10:31 do dia 24/12, que você apontou como causa provável: a janela do travamento não bate com ela. Os prints daquela rodada datam o último registro antes do travamento às 09:49:30 e o primeiro depois às 10:22:50, e a investigação que veio logo em seguida (os testes com a soma em 100%, 60%, 110% e 135%) ocupou esse intervalo — o travamento foi perto do início da faixa, antes das 10:20. Não é prova de que a publicação não foi a causa, mas é o contrário do que se esperaria se fosse.

**Para considerar corrigido:** confira no log do servidor o que aconteceu com aquele `Atualizar` na faixa das 09:49 às 10:22 de 24/12 e diga o que ele mostra. Se foi mesmo a publicação, basta dizer e o item fecha. Se não for possível saber, a tela precisa de um limite de espera: passado ele, o botão volta a funcionar e sai uma mensagem, para o usuário nunca ficar sem saber se gravou.

**Sem print:** não houve nova ocorrência nesta rodada, então não há tela nova para mostrar. O print do travamento está no PDF de 24/12.

**Responsividade:** CONFORME — nada a ajustar em 1366×768, no tablet 768×1024 nem no celular 390×844.
