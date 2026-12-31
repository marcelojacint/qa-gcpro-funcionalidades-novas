@Leonardo Donato Favor ajustar

**O que foi corrigido (checklist de 30/12, 8 pontos)**

- ☑ Detalhe da linha do grid (legada e .NET Core): numa configuração com reforma, mostrar ICMS, IPI, PIS e COFINS junto com "Código Situação Tributária" e "Classificação Tributária" — corrigido
- ☑ Configuração sem reforma: o detalhe continua só com ICMS, IPI, PIS e COFINS — corrigido
- ☑ Legada, "CST" do IBS/CBS apagado: "Salvar" barra com "Informe o CST do IBS/CBS." (ou grava vazio), nunca grava o CST antigo com sucesso — corrigido
- ☑ Limpar o data-cst do campo quando o texto é apagado, como o "CST do IS" já faz — corrigido
- ☑ "CFOP" do cabeçalho da aba IBS / CBS / IS (.NET Core): mostrar o texto inteiro, sem cortar em 1920×1080 — corrigido
- ☑ Dizer em que fluxo a nota chega ao "Transmitir" já com contas a receber, para o QA ver o aviso da trava — respondido em 30/12 (Venda do tipo Nota Fiscal); pela regra de 31/12 a trava só existe a partir de 01/03/2027, e o aviso fica para quando a data for antecipada na homologação
- ☑ DANFE: dizer se o "Tipo de regime de apuração do IBS e da CBS" deve vir preenchido nesta fase, e de onde — aceito, fica como está
- ☑ "Classificação Tributária" e "Classificação Tributária do IS" em 768×1024 e 390×844: texto inteiro legível, inclusive no "Visualizar" — feito: a classificação aparece inteira em texto abaixo do campo, em 768×1024 e 390×844, também no "Visualizar"

Os 8 pontos estão resolvidos. Também conferi os dois ajustes extras da legada: apagar o código do crédito presumido grava vazio (e editar sem mexer mantém o código), e passar pelo campo CST sem alterar não limpa mais a Classificação Tributária.

A regra corrigida do cálculo (PR 794, 31/12) foi conferida na nota do Simples, na FRAN PLUS: com o CFOP 5101 marcado, a NF-e 22.181 leva o IBS/CBS em cada item com as alíquotas do cadastro (IBS UF 0,08 e CBS 0,72 no total) **sem somar** ao total — sem `vNFTot`, total da nota, duplicata e título no Contas a Receber em R$ 79,64, igual aos produtos —, e o DANFE sai no leiaute novo com os quadros preenchidos; com o CFOP desmarcado, a NF-e 22.182 sai sem nenhum grupo de IBS/CBS, no leiaute atual. O Imposto Seletivo não vai para a nota.

**Ficou para a próxima rodada:** as notas do Regime Normal (marcada, não marcada, mista e agrupada) — a unidade ainda não tem as informações fiscais na homologação —, a nota de MEI com CFOP marcado e tudo o que depende da data de início da cobrança: o imposto somando ao total, à fatura e ao contas a receber, a trava da Venda/OS e a base de cálculo de 2027. Quando essas notas estiverem prontas, peço que você antecipe a data na homologação, como ofereceu no card 2072.

**O que precisa ser ajustado (2 pontos)**

**Observações**

**Observação 01: apagar o código do crédito presumido deixa o percentual gravado, sem código**

**Onde:** tela legada → "Configurações de Impostos" → "Editar" → aba "IBS / CBS / IS" → painéis "PRESUMIDO" de IBS e de CBS

**Como reproduzir:** Configurações de Impostos → "Buscar" → "Editar" numa configuração com reforma e crédito presumido preenchido (usei a 804, CFOP 5401, "QA 2674 R3", com código 1 e 10,00% no IBS, 1 e 20,00% no CBS) → aba "IBS / CBS / IS" → abrir "PRESUMIDO" → apagar o "Código do crédito presumido" (Ctrl+A, Delete, Tab) nos dois painéis → "Salvar" → reabrir

**Observado:** o ajuste pedido funciona — o código é gravado vazio e, reaberto, o campo mostra "0", o mesmo que uma configuração que nunca teve crédito (a 797). Mas o "Percentual do crédito presumido" continua 10,00 e 20,00: a configuração fica com um percentual de crédito sem código que diga a que crédito ele se refere.

**Atenção:** o card não diz o que fazer com o percentual quando o código sai, por isso é observação e não falha.

**Sugestão ao dev:** ao apagar o código, zerar também o percentual do mesmo painel (ou barrar o "Salvar" com percentual sem código), para o cadastro não guardar um crédito que a nota não tem como usar.

Tela homologação:

![01-observacao-01-homolog-legado-credito-apagado-gravou-vazio.png](anexos-dev/01-observacao-01-homolog-legado-credito-apagado-gravou-vazio.png)

**Responsividade (janela menor, tablet e celular)**

**Responsividade 02: no celular, os valores da tabela "ALÍQUOTAS IBS E CBS" ficam cortados pelo "%", e a alíquota efetiva se lê errado**

**Tamanho:** celular 390×844 — modo dispositivo do navegador (F12 → Ctrl+Shift+M). Em 1366×768 e em 768×1024 os valores aparecem inteiros.

**Onde:** "Visualizar" (e "Editar") de uma configuração com reforma → aba "IBS / CBS / IS" → quadro "ALÍQUOTAS IBS E CBS", colunas "% REDUÇÃO" e "ALÍQUOTA EFETIVA"

**Como reproduzir:** Configurações de Impostos → pôr a janela em 390×844 → "Unidade de Negócio" = L A MASO ME → "CFOP" = 5401 → "BUSCAR" → "Visualizar" (o olho) na linha "QA 2674 R2" (configuração 797) → aba "IBS / CBS / IS" → descer até "ALÍQUOTAS IBS E CBS" → rolar a tabela para a direita até "ALÍQUOTA EFETIVA"

**Observado:** a tabela rola para o lado dentro do próprio quadro (265 px visíveis de 490 px), o que é livre, mas os campos ficam com 63 a 65 px e o símbolo "%" ocupa parte deles. O "% REDUÇÃO" do IBS Estadual mostra "50,0" em vez de "50,00"; a "ALÍQUOTA EFETIVA" corta o "%" ao meio e "0,6150%" aparece como "0,61509" — o mesmo com "4,56009" e "7,89009". No "Visualizar" os campos estão bloqueados: não dá para clicar e andar com as setas para ler o valor. A "Carga efetiva total (IBS + CBS)" ("13,0650%") aparece inteira.

**Esperado:** em 390×844, cada valor da tabela aparece inteiro, sem o "%" sobreposto ou cortado — "50,00" e "0,6150%" legíveis como estão gravados —, também no "Visualizar".

Tela homologação — celular 390, a alíquota efetiva cortada ("0,61509"), contornada:

![02-responsividade-02-homolog-visualizar-aliquota-efetiva-cortada-390.png](anexos-dev/02-responsividade-02-homolog-visualizar-aliquota-efetiva-cortada-390.png)

Tela homologação — celular 390, a redução "50,00" aparecendo como "50,0", contornada:

![03-responsividade-02-homolog-visualizar-reducao-cortada-390.png](anexos-dev/03-responsividade-02-homolog-visualizar-reducao-cortada-390.png)
