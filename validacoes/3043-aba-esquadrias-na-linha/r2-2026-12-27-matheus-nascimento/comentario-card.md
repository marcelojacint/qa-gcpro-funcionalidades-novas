**QA — card 3043 · aba Esquadrias na Linha · rodada r2: APROVADO**

@Rodrigo Diniz Card aprovado. Fica um ajuste de texto, que não reprova o card.

**O que foi corrigido (comentário de 23/12, 6 pontos)**

- ☑ c01a — o "SALVAR" do "+ NOVO" de Linha desabilitado até a resposta voltar: corrigido. Dois cliques seguidos disparam **uma** requisição só, no "+ NOVO" e no "Editar", e a grid recebe uma linha só. O botão volta a funcionar quando dá erro: com o nome vazio e com o nome repetido, dá para corrigir e salvar na sequência, sem reabrir a janela.
- ☑ c01b — a validação de nome único no servidor: corrigido. Duas abas do navegador salvando "QA LINHA 3043 G" ao mesmo tempo: uma gravou e a outra recebeu "Já existe uma Linha cadastrada com o nome informado, verifique.", com uma linha só na grid. Como a mensagem chega pelo retorno do POST, ela vem do servidor.
- ☑ c02a — o teto da "Margem própria (%)": respondido, e o testador decidiu que **não há teto** — qualquer percentual até 999,99% vale, porque margem acima de 100% é legítima em formação de preço por markup. Nada a mexer na tela nem no servidor.
- ☐ c03a — "Existe um Grupo vinculado à esta linha, verifique.": a crase continua — ver Observação 01.
- ☐ c03b — "Existe um Catálogo vinculado à esta linha, verifique.": idem.
- ☐ c03c — "Existe um Cliente vinculado à esta linha, verifique.": idem.

Os 38 cenários do card e a conferência de responsividade (1366×768, 768×1024 e 390×844) não apontaram mais nada. A tabela `Comercial_LinhaEsquadrias` e o `20261221_LinhaEsquadrias.sql` também foram conferidos no banco de homologação: a `Comercial_Linha` continua com as colunas de antes e o script roda uma segunda vez sem erro.

**O que precisa ser ajustado (1 ponto)**

**Observações**

**Observação 01: crase indevida em "vinculado à esta linha", nas três mensagens de trava de exclusão (persiste)**

**Onde:** Comercial > Desenv. de Produtos > Linha → "Excluir" de uma linha que tem grupo, catálogo ou cliente vinculado → aviso da trava

**Como reproduzir:** Grupo → "Editar" em "QA GRUPO 3043" → "Linha" = a linha de teste → "SALVAR" → Comercial > Desenv. de Produtos > Linha → "Excluir" nessa linha → "EXCLUIR" na confirmação → ler o aviso. Repetir com o catálogo (Comercial > Desenv. de Produtos > Catálogo, campo "Linha") e com o cliente (Comercial > Cliente → "Editar" → aba "DADOS ADICIONAIS" → "Linhas Liberadas").

**Observado:** as três mensagens antigas continuam com "à" antes de "esta": "Existe um Grupo vinculado **à** esta linha, verifique.", "Existe um Catálogo vinculado **à** esta linha, verifique." e "Existe um Cliente vinculado **à** esta linha, verifique.". Não há crase antes do pronome demonstrativo "esta": o certo é "vinculado a esta linha". As três mensagens novas desta entrega já estão escritas certas, sem crase.

**Sugestão ao dev:** tirar a crase das três mensagens antigas desta tela — "Existe um Grupo vinculado a esta linha, verifique.", "Existe um Catálogo vinculado a esta linha, verifique." e "Existe um Cliente vinculado a esta linha, verifique." —, para ficarem iguais às três novas da entrega.

Tela homologação:

_(print 01-observacao-01-homolog-trava-linha-com-grupo.png — nos anexos da rodada)_
