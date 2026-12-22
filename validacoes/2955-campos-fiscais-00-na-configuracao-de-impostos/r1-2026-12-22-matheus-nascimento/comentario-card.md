**QA — card 2955 · Gravar os campos fiscais com valor 00 na Configuração de Impostos · rodada r1: APROVADO**

Aprovado por decisão do testador, com uma ressalva: dos 13 cenários da rodada, **12 foram verificados e nenhum
apontou falha**; o 13º — o **CT-08**, a emissão da nota com a configuração corrigida — **não foi executado**, pelo
motivo descrito no fim deste comentário.

@Jose Gabriel Card aprovado, não há nada a ajustar.

A correção foi conferida na tela do legado, em Faturamento > Parâmetros > Configuração de Impostos, na homologação,
em 22/12/2026. O valor 0 é gravado nos quatro campos que o card aponta, tanto no cadastro quanto na edição.

No cadastro, uma configuração com CST ICMS 0 grava e, reaberta em Visualizar, mostra o campo CST com 0 e a descrição
"Tributada integralmente" ao lado. O mesmo vale para o CST IPI 0, que volta com "Entrada com Recuperação de Crédito",
e para as duas modalidades de código 0 — "Margem valor agregado (%)" no ICMS e "Preço tabelado ou máximo sugerido"
no ICMS-ST —, que reaparecem selecionadas. Na edição, trocar o CST ICMS de 10 para 0 grava igual. Em todos os casos
o formulário enviou o valor digitado sem alterá-lo, e ele voltou gravado.

Também foi conferido o caso da RN-08, que é o que mostra que a correção pegou na rotina de alteração: abrir uma
configuração que já tinha o CST 00, mudar só a Natureza de Operação e salvar não apaga mais o valor.

Nenhuma das três não regressões do card quebrou. Com o CSOSN preenchido e o CST ICMS deixado em branco, o CST
continua vazio — não virou 0. A configuração da Reforma Tributária grava com CST ICMS, CSOSN, Base Cálculo e
Modalidade ICMS-ST vazios, com a aba IBS / CBS / IS preservada. E o CSOSN, o Enquadramento, o CST PIS e o CST COFINS
voltam exatamente como foram informados.

Três pontos foram levantados durante o teste e descartados pelo testador, porque nenhum deles tem causa nesta
correção e em nenhum a entrega gravou 0 onde o usuário não preencheu: o critério 6 fala em "nos quatro campos", mas
dois deles não chegam a ficar em branco pela tela (o CST IPI é obrigatório e a lista de Modalidade ICMS não tem opção
vazia, de modo que o formulário envia 3); o CT-06 descreve salvar a configuração da Reforma Tributária sem os
impostos antigos, e a tela exige os quatro campos de IPI/PIS/COFINS, avisando um a um — uma trava do formulário
(formValid, do common.js), anterior a esta entrega; e o campo exibe 0 onde o critério 1 diz "exibe 00", sendo que o
próprio card manda digitar 0 nos passos.

Vale registrar uma informação para o DV-01: pela tela, o código 0 é reconhecido tanto no CST ICMS quanto no CST IPI,
cada um com a sua descrição, e as duas tabelas de modalidade trazem a opção de código 0 na lista. A confirmação no
banco, que o card pede, continua de pé.

Ficou fora do teste o CT-08, a emissão da nota com a configuração corrigida: ele transmite NF-e de verdade à SEFAZ,
não se desfaz, e a homologação não tem a unidade em Regime Normal (CRT 3) que o card pede. Com isso, não foi medido
se o item sai com base de cálculo, alíquota e valor de ICMS calculados nem se o XML transmitido traz o grupo de ICMS.
A responsividade não se aplica: a tela é do legado. Os quatro registros de teste criados na rodada foram excluídos.
