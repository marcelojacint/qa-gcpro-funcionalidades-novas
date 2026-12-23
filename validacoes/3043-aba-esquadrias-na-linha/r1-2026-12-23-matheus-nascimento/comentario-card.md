**QA — card 3043 · aba Esquadrias na Linha · rodada r1: REPROVADO**

@Rodrigo Diniz Favor ajustar

Validação da rodada r1 (2026-12-23), na homolog, unidade REPUBLICA INDUSTRIA DE ESQUADRIAS: 36 cenários, 35 verificados. **Responsividade: CONFORME** (1366×768, 768×1024 e 390×844, 15 de 15 itens). Os prints de cada item estão no PDF `card-3043-20261223-R1.pdf`, anexado a este card.

O que o card pediu e **está funcionando**: a aba "ESQUADRIAS" com os cinco campos, a gravação e releitura de cada um, os campos opcionais, a regra de exibição pelo segmento (RN-01/RN-02), a sobrevivência dos valores à saída e ao retorno do segmento (RN-03), os quatro ícones de ajuda com os textos do card, a não regressão do cadastro de Linha (RN-06) e as três travas de exclusão novas, além das três do CV-7, que continuam valendo. A tabela `Comercial_LinhaEsquadrias` existe no banco, 1:1 com `Comercial_Linha`, com as duas FKs.

**Falhas**

**Falha 01: dois cliques seguidos em "SALVAR" cadastram duas linhas iguais**

**Onde:** Comercial > Desenv. de Produtos > Linha → "+ NOVO" → janela "ADICIONAR LINHA" → botão "SALVAR"

**Como reproduzir:** Linha → "+ NOVO" → "Linha" = "QA LINHA 3043 B" → clicar duas vezes seguidas em "SALVAR" (dois cliques rápidos, sem esperar o aviso) → "BUSCAR"

**Fonte do esperado:** Modelo (`transversal-telas-novas.md`, T13 — duplo clique em gravar não pode gerar dois registros) · Modelo (regra universal: não gravar dado inválido — a própria tela proíbe nome de linha repetido)

**Esperado:** uma linha só é cadastrada, como quando se clica uma vez; a segunda submissão é ignorada ou barrada pela mesma validação de nome único que a tela já aplica ("Já existe uma Linha cadastrada com o nome informado, verifique.")

**Homolog (observado):** os dois cliques cadastram **duas** linhas com o mesmo nome, "QA LINHA 3043 B" — a grid passa de "Total: 2 registro(s)" para "Total: 3 registro(s)" —, com **uma só** mensagem "Linha salva com sucesso.". O duplicado contorna a validação de nome único da própria tela: pela tela, a segunda linha não poderia existir.

**Print:** no PDF `card-3043-20261223-R1.pdf`, anexado a este card.

**Pendentes de confirmação**

**Confirmação 02: "Margem própria (%)" aceita 999,99%: há um teto?**

**Onde:** Comercial > Desenv. de Produtos > Linha → "+ NOVO" / "Editar" → aba "ESQUADRIAS" → "Margem de lucro" → "Margem própria (%)" → campo `esq-margem-lucro`

**Esperado:** o card não diz. CV-5 e o comentário do dev de 22/12 descrevem a escolha entre "Usa a margem geral" e "Margem própria (%)", mas nenhum dos dois fixa mínimo ou máximo para o percentual.

**Homolog:** o campo aceita "999,99", grava e relê "999,99". A máscara é a mesma das outras telas novas (digitar "2250" resulta em "22,50"), e o limite da máscara é de cinco dígitos — ou seja, 999,99% é o maior valor possível. Nenhum aviso aparece.

**Pergunta:** a margem própria da linha deve ter teto (por exemplo 100%), ou qualquer percentual até 999,99% é válido para o negócio?

**Print:** no PDF `card-3043-20261223-R1.pdf`, anexado a este card.

**Observações**

**Observação 03: crase indevida em "vinculado à esta linha", nas três mensagens de trava de exclusão**

**Onde:** Comercial > Desenv. de Produtos > Linha → "Excluir" de uma linha que tem grupo, catálogo ou cliente vinculado → aviso da trava

**Como reproduzir:** Linha → "Excluir" em "QA LINHA 3043" com um grupo vinculado a ela → "EXCLUIR" na confirmação → ler o aviso. Repetir com catálogo vinculado e com cliente (Cliente → "Dados Adicionais" → "Linhas Liberadas").

**Observado:** as três mensagens de trava antigas trazem "à" com crase antes de "esta": "Existe um Grupo vinculado **à** esta linha, verifique.", "Existe um Catálogo vinculado **à** esta linha, verifique." e "Existe um Cliente vinculado **à** esta linha, verifique.". Não há crase antes de pronome demonstrativo "esta": o certo é "vinculado a esta linha". As mensagens não vieram nesta entrega — são as travas que o CV-7 só manda continuar valendo —, e as três mensagens novas do card já estão escritas certas, sem crase ("Existe uma matéria-prima vinculada a esta linha, verifique.", "…a este banho…", "Existe uma linha vinculada a esta matéria-prima, verifique."). É a mesma observação do card 3042, vista agora do lado da Linha.

**Sugestão ao dev:** tirar a crase das três mensagens antigas, para ficarem iguais às novas.

**Print:** no PDF `card-3043-20261223-R1.pdf`, anexado a este card.
