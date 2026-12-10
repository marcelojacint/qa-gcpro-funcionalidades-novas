# Classificação dos achados — funcionalidade nova

Um achado só se classifica depois do resultado visto (print, leitura da página, relato do testador) e da
decisão do testador no formato "Achado N". Esta página diz qual proposta levar.

## Qual tipo

Pergunte, nesta ordem:

1. **É deste card?** Defeito noutra tela, que já existia antes da entrega, não é: vai para
   `conhecimento/achados-conhecidos.md` (AC-NN), com o OK do testador, e fica fora do relatório.
2. **De onde vem o esperado?**
   - Legado (parte MESMA ou PARECIDA NA LEGADO) → **DIV**, com o critério da paridade (AUSENTE, DIFERENTE, EXTRA).
   - Card, padrão decidido, regra universal do modelo ou regra informada pelo testador → **FAL**.
   - Formato ou componente que o #2078 padroniza (máscara, moeda, número, paginação, título de coluna, aviso de
     obrigatório, busca com sugestões…) → **PAD**, com o item do #2078. Defeito funcional nunca é PAD.
   - Ninguém → **CONF**.
3. **Pode ser intencional?** A homolog acrescenta algo, troca um recurso da legado por outro que cumpre o mesmo
   papel, ou o card permite mais de uma leitura → **CONF**, com a pergunta ("é melhoria?", "o card pede X ou Y?").
4. **É só visual, em 1920×1080?** Texto quebrado no meio da palavra, elemento por cima de outro, desalinhado →
   **OBS** com "Sugestão ao dev". Janela menor, tablet e celular → `qa-responsividade`.

## FAL — falha

A entrega não faz o que a fonte diz que deve fazer. Campos obrigatórios: Severidade, Cenário, Fonte do esperado,
Onde, Como reproduzir, Esperado, Homolog (observado), Outras ocorrências, Para considerar corrigido.

Severidade — pergunte "o que o usuário perde?" e classifique pelo que foi **provado**:

- **ALTA** — o critério do card não é cumprido no caminho principal; o dado sai errado, se perde ou grava
  diferente; erro do sistema (500, tela branca, carregamento sem fim); a ação passa sem a permissão que o card exige;
  valor ou cálculo errado; o fluxo trava (não dá para seguir para o próximo passo).
- **MÉDIA** — cumpre, mas não do jeito pedido: validação ausente num caso secundário, mensagem que diz outra coisa
  ou não diz o que fazer, obrigatório sem indicação, valor padrão diferente do pedido, formato fora do padrão das telas
  novas (que não seja do #2078), opção que falta numa lista.
- **BAIXA** — detalhe que não muda o uso: texto com erro de digitação, dica diferente, tamanho máximo maior que o
  pedido.

Quando um comportamento ainda sem prova pode agravar (o obrigatório sumiu — e a gravação sem ele?), anote em
"**Agrava se:**" e proponha o teste que decide. Não suba a severidade pela suspeita.

## DIV — divergência da legado

Só nas partes que a triagem deu como MESMA ou PARECIDA NA LEGADO. Mesmo critério e mesma severidade da
`qa-paridade-legado`: ALTA quando some algo com que o usuário trabalha ou o dado sai diferente para o mesmo registro;
MÉDIA quando está lá, mas não do mesmo jeito; BAIXA quando é detalhe. Valem as "Decisões do time" do qa-gcpro (layout
livre; texto diferente só se mudar o sentido; ordem das listas livre; filtros sempre visíveis; sair sem salvar sem
confirmação…). Na PARECIDA, o que conta é o resultado (valor, dado, documento), não o caminho.

## CONF — a confirmar

Uma pergunta objetiva que o testador decide (ou leva ao dev, ao gestor). Uma CONF por questão; a mesma questão em
outro cenário amplia a CONF existente. Decisões: `PENDENTE` · `ACEITO — só este card` · `ACEITO — todas as
funcionalidades` (vira regra em `conhecimento/_geral.md`) · `VIROU FAL-NN` · `VIROU DIV-NN`.

Recomende sempre, com o que o usuário ganha ou perde:

- **melhoria** — cumpre o papel, protege o dado, deixa o uso mais simples;
- **falta de sintonia** — o usuário perde algo que usa, ou o dado sai errado → recomende FAL (ou DIV).

## PAD — padronização

O desvio é do padrão das telas novas que o card de padronização (hoje o #2078) documenta. Não conta como falha, mas
vai para o dev deste card, no topo do comentário, com o item do #2078. Fonte das regras e da lista: "Decisões do
time" e `padroes-legado/padronizacao.md` do qa-gcpro. Sugestão nova para o #2078 (desvio que se repete e o card de
padronização ainda não cobre): avise o testador — quem registra a sugestão é o fluxo do qa-gcpro.

## OBS — observação

Defeito visual em 1920×1080 ou sugestão que não é falha. Vai para o dev, com "Sugestão ao dev"; não pesa no
resultado.

## Um item, um desvio

Desvio é o mesmo aspecto com o mesmo problema. O mesmo desvio em vários elementos é um item só, com todas as
ocorrências ("todos os campos de valor sem 'R$'"). Aspectos diferentes do mesmo elemento são itens diferentes
(o campo sem obrigatoriedade **e** sem máscara são dois), porque o dev pode corrigir um e esquecer o outro.
Numere `FAL-01`, `DIV-01`, `CONF-01`, `PAD-01`, `OBS-01` na ordem em que surgem e não renumere. No relatório, FAL e
DIV ficam da mais grave para a mais leve.

## Resultado

- `NÃO CONFORME` — ao menos uma FAL ou DIV (ou a responsividade NÃO CONFORME: o card volta).
- `INCONCLUSIVO` — nenhuma FAL nem DIV, mas CONF pendente ou cenário NÃO VERIFICADO.
- `CONFORME` — nenhum dos dois.

PAD e OBS não mudam o resultado, mas vão para o dev.
