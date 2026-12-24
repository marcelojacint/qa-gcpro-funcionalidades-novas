**QA — card 3045 · aba Esquadrias na Etapa · rodada r1: REPROVADO**

@Rodrigo Diniz Favor ajustar

**Falhas**

**Falha 01: a soma fora de 100% não avisa quando a etapa salva fica sem peso**

**Onde:** PCP > Produção > Etapa → "Editar" de uma etapa → aba "Esquadrias" → "Salvar"

**Como reproduzir:** Etapa → "Buscar" → "Editar" na etapa "QA ETAPA 3045 C" → aba "Esquadrias" → deixar "Ordem no acompanhamento" e "Peso no acompanhamento (%)" **vazios** → "Salvar". A soma das outras etapas está em 110% (a etapa "CORTE" com 60,00 e a "QA ETAPA 3045 A" com 50,00), e o próprio medidor da aba mostra "Soma dos pesos: 110% (sobram 10%)" antes do clique.

**Fonte do esperado:** Card (RN-07: "A soma dos pesos das etapas de acompanhamento deve fechar 100%. A soma diferente de 100 **avisa, mas não impede** salvar."; CV-4: "Soma dos pesos avisa quando difere de 100% e não impede salvar") — decisão do testador em 2026-12-24: avisar sempre.

**Esperado:** junto do "A etapa foi editada com sucesso.", o aviso "A soma dos pesos está em 110%. O painel só mostra o percentual certo com a soma em 100%." — a soma difere de 100, logo avisa.

**Homolog (observado):** sai só o toast "Sucesso — A etapa foi editada com sucesso.". O aviso de soma não aparece. O gatilho é o peso da etapa que está sendo salva, não a soma: nos quatro salvamentos em que a etapa tinha peso (soma em 60%, 110% e 135%) o aviso veio; nos dois em que a etapa ficou sem peso (soma em 110% nos dois) não veio. Não depende de o usuário ter aberto a aba: salvando a "QA ETAPA 3045 A" (peso 50,00) sem sequer clicar na aba "Esquadrias", o aviso saiu.

Tela homologação:

_(print 01-falha-01-homolog-salvou-sem-aviso-de-soma.png — no PDF anexo card-3045-20261224-R1.pdf)_

**Falha 02: um salvamento da aba ficou sem resposta, com o botão travado**

**Onde:** PCP > Produção > Etapa → "Editar" → aba "Esquadrias" → "Salvar"

**Como reproduzir:** **não reproduzido.** Aconteceu uma vez, na primeira gravação da aba da etapa "QA ETAPA 3045 A" (ordem 2, peso 36,00, "Marcada na obra" marcada; a soma ficou em 136%), logo depois de criar a etapa sem tocar na aba. Seis salvamentos depois disso, inclusive um na condição quase idêntica — etapa recém criada, primeira gravação da aba, peso 25,00 levando a soma a 135% —, responderam normalmente.

**Fonte do esperado:** Modelo (regra universal: sem erro do sistema, o usuário não fica sem saber se gravou) — registrado como falha por decisão do testador em 2026-12-24, para o dev revisar.

**Esperado:** o "Salvar" responde: ou o toast de sucesso, ou uma mensagem de erro. O usuário nunca fica sem saber se gravou.

**Homolog (observado):** o `POST /PCP/Etapa/Atualizar` ficou **pendente por mais de 40 segundos**, sem status, com o botão " Salvar" `disabled`, o spinner rodando e a janela aberta, sem nenhuma mensagem. Os três valores **tinham sido gravados** — recarregando a tela e reabrindo a etapa, ordem 2, peso 36,00 e a caixa marcada estavam lá. Ou seja, gravou e não avisou; quem está usando tende a fechar e repetir.

Tela homologação:

_(print 02-falha-02-homolog-editar-abas-dados-esquadrias.png — no PDF anexo card-3045-20261224-R1.pdf)_

**Fora das falhas, para registro**

- **Responsividade: CONFORME** — 18 itens medidos (6 estados × 1366×768, tablet 768×1024 e celular 390×844),
  nenhum problema e nenhum ajuste visual. No celular a grid rola dentro do próprio quadro e as ações da linha
  ficam alcançáveis.
- **Banco, ainda não conferido:** o CV-1 do card pede "três colunas criadas, anuláveis, com script idempotente em
  `scripts/Modelagem/`", mas a entrega criou a tabela própria `Producao_EtapaEsquadrias`, 1 para 1 com a etapa,
  pelo script `20261223_EtapaAcompanhamentoEsquadrias.sql`. A conferência das colunas anuláveis, do trigger e da
  idempotência precisa ser refeita contra essa tabela — e o script **ainda não foi aplicado em produção**.
- Os outros 60 cenários saíram conformes, entre eles os quatro que o próprio comentário de entrega apontava como
  não verificados: a aba fora do segmento, o dado que sobrevive à saída do segmento, o combo de etapa na
  Referência e as travas de exclusão por referência e por passo de execução.
- O duplo clique em "Salvar" grava uma vez só e a coluna "Custo" fica numa linha só — os dois ajustes citados no
  comentário de entrega estão de pé.
