@Rodrigo Diniz Favor ajustar

**Falhas**

**Falha 01: a soma fora de 100% não avisa quando a etapa salva fica sem peso**

**Onde:** PCP > Produção > Etapa → "Editar" de uma etapa → aba "Esquadrias" → "Salvar"

**Como reproduzir:** Etapa → "Buscar" → "Editar" na etapa "QA ETAPA 3045 C" → aba "Esquadrias" → deixar "Ordem no acompanhamento" e "Peso no acompanhamento (%)" **vazios** → "Salvar". A soma das outras etapas está em 110% (a etapa "CORTE" com 60,00 e a "QA ETAPA 3045 A" com 50,00), e o próprio medidor da aba mostra "Soma dos pesos: 110% (sobram 10%)" antes do clique.

**Fonte do esperado:** Card (RN-07: "A soma dos pesos das etapas de acompanhamento deve fechar 100%. A soma diferente de 100 **avisa, mas não impede** salvar."; CV-4: "Soma dos pesos avisa quando difere de 100% e não impede salvar") — decisão do testador em 2026-12-24: avisar sempre.

**Esperado:** junto do "A etapa foi editada com sucesso.", o aviso "A soma dos pesos está em 110%. O painel só mostra o percentual certo com a soma em 100%." — a soma difere de 100, logo avisa.

**Homolog (observado):** sai só o toast "Sucesso — A etapa foi editada com sucesso.". O aviso de soma não aparece. O gatilho é o peso da etapa que está sendo salva, não a soma: nos quatro salvamentos em que a etapa tinha peso (soma em 60%, 110% e 135%) o aviso veio; nos dois em que a etapa ficou sem peso (soma em 110% nos dois) não veio. Não depende de o usuário ter aberto a aba: salvando a "QA ETAPA 3045 A" (peso 50,00) sem sequer clicar na aba "Esquadrias", o aviso saiu.

Tela homologação:

![01-falha-01-homolog-salvou-sem-aviso-de-soma.png](anexos-dev/01-falha-01-homolog-salvou-sem-aviso-de-soma.png)

**Falha 02: um salvamento da aba ficou sem resposta, com o botão travado**

**Onde:** PCP > Produção > Etapa → "Editar" → aba "Esquadrias" → "Salvar"

**Como reproduzir:** **não reproduzido.** Aconteceu uma vez, na primeira gravação da aba da etapa "QA ETAPA 3045 A" (ordem 2, peso 36,00, "Marcada na obra" marcada; a soma ficou em 136%), logo depois de criar a etapa sem tocar na aba. Seis salvamentos depois disso, inclusive um na condição quase idêntica — etapa recém criada, primeira gravação da aba, peso 25,00 levando a soma a 135% —, responderam normalmente.

**Fonte do esperado:** Modelo (regra universal: sem erro do sistema, o usuário não fica sem saber se gravou) — registrado como falha por decisão do testador em 2026-12-24, para o dev revisar.

**Esperado:** o "Salvar" responde: ou o toast de sucesso, ou uma mensagem de erro. O usuário nunca fica sem saber se gravou.

**Homolog (observado):** o `POST /PCP/Etapa/Atualizar` ficou **pendente por mais de 40 segundos**, sem status, com o botão " Salvar" `disabled`, o spinner rodando e a janela aberta, sem nenhuma mensagem. Os três valores **tinham sido gravados** — recarregando a tela e reabrindo a etapa, ordem 2, peso 36,00 e a caixa marcada estavam lá. Ou seja, gravou e não avisou; quem está usando tende a fechar e repetir.

Tela homologação:

![02-falha-02-homolog-editar-abas-dados-esquadrias.png](anexos-dev/02-falha-02-homolog-editar-abas-dados-esquadrias.png)
