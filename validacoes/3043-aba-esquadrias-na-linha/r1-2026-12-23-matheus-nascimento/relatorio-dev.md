@Rodrigo Diniz Favor ajustar

**Falhas**

**Falha 01: dois cliques seguidos em "SALVAR" cadastram duas linhas iguais**

**Onde:** Comercial > Desenv. de Produtos > Linha → "+ NOVO" → janela "ADICIONAR LINHA" → botão "SALVAR"

**Como reproduzir:** Linha → "+ NOVO" → "Linha" = "QA LINHA 3043 B" → clicar duas vezes seguidas em "SALVAR" (dois cliques rápidos, sem esperar o aviso) → "BUSCAR"

**Fonte do esperado:** Modelo (`transversal-telas-novas.md`, T13 — duplo clique em gravar não pode gerar dois registros) · Modelo (regra universal: não gravar dado inválido — a própria tela proíbe nome de linha repetido)

**Esperado:** uma linha só é cadastrada, como quando se clica uma vez; a segunda submissão é ignorada ou barrada pela mesma validação de nome único que a tela já aplica ("Já existe uma Linha cadastrada com o nome informado, verifique.")

**Homolog (observado):** os dois cliques cadastram **duas** linhas com o mesmo nome, "QA LINHA 3043 B" — a grid passa de "Total: 2 registro(s)" para "Total: 3 registro(s)" —, com **uma só** mensagem "Linha salva com sucesso.". O duplicado contorna a validação de nome único da própria tela: pela tela, a segunda linha não poderia existir.

Tela homologação: ![P15 homolog — as duas linhas "QA LINHA 3043 B" na grid, contornadas](comparacoes/achado1-duplo-clique.png)

**Pendentes de confirmação**

**Confirmação 02: "Margem própria (%)" aceita 999,99%: há um teto?**

**Onde:** Comercial > Desenv. de Produtos > Linha → "+ NOVO" / "Editar" → aba "ESQUADRIAS" → "Margem de lucro" → "Margem própria (%)" → campo `esq-margem-lucro`

**Esperado:** o card não diz. CV-5 e o comentário do dev de 22/12 descrevem a escolha entre "Usa a margem geral" e "Margem própria (%)", mas nenhum dos dois fixa mínimo ou máximo para o percentual.

**Homolog:** o campo aceita "999,99", grava e relê "999,99". A máscara é a mesma das outras telas novas (digitar "2250" resulta em "22,50"), e o limite da máscara é de cinco dígitos — ou seja, 999,99% é o maior valor possível. Nenhum aviso aparece.

**Pergunta:** a margem própria da linha deve ter teto (por exemplo 100%), ou qualquer percentual até 999,99% é válido para o negócio?

Tela homologação: ![P16 homolog — "Margem própria (%)" com 999,99 gravado e relido, contornado](comparacoes/achado2-margem-teto.png)

**Observações**

**Observação 03: crase indevida em "vinculado à esta linha", nas três mensagens de trava de exclusão**

**Onde:** Comercial > Desenv. de Produtos > Linha → "Excluir" de uma linha que tem grupo, catálogo ou cliente vinculado → aviso da trava

**Como reproduzir:** Linha → "Excluir" em "QA LINHA 3043" com um grupo vinculado a ela → "EXCLUIR" na confirmação → ler o aviso. Repetir com catálogo vinculado e com cliente (Cliente → "Dados Adicionais" → "Linhas Liberadas").

**Observado:** as três mensagens de trava antigas trazem "à" com crase antes de "esta": "Existe um Grupo vinculado **à** esta linha, verifique.", "Existe um Catálogo vinculado **à** esta linha, verifique." e "Existe um Cliente vinculado **à** esta linha, verifique.". Não há crase antes de pronome demonstrativo "esta": o certo é "vinculado a esta linha". As mensagens não vieram nesta entrega — são as travas que o CV-7 só manda continuar valendo —, e as três mensagens novas do card já estão escritas certas, sem crase ("Existe uma matéria-prima vinculada a esta linha, verifique.", "…a este banho…", "Existe uma linha vinculada a esta matéria-prima, verifique."). É a mesma observação do card 3042, vista agora do lado da Linha.

**Sugestão ao dev:** tirar a crase das três mensagens antigas, para ficarem iguais às novas.

Tela homologação: ![P24 homolog — "Existe um Grupo vinculado à esta linha, verifique.", com a crase, ao lado da mensagem nova da entrega, já sem crase](comparacoes/achado3-crase-mensagens.png)
