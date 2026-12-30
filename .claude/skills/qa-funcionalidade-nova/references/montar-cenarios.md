# Montar os cenários de uma funcionalidade nova

Ler antes da primeira montagem da conversa. A matéria-prima é a `triagem.md` da rodada: os critérios do card,
as partes novas e os modelos de teste indicados. As partes que a triagem deu como troca de tela não entram: são da
`qa-paridade-legado`, no qa-gcpro. Nenhum cenário compara com a legado.

## Por que tanto cuidado aqui

Na paridade, a legado dá a lista pronta: tudo o que ela tem vira item. Na funcionalidade nova, a lista é o
trabalho — e o que não vira cenário não é testado. Os defeitos que voltam do cliente costumam morar no que
ninguém escreveu: o critério composto que foi testado pela metade, a edição que não recebeu a regra da
inclusão, a impressão que não mostra o campo novo da tela.

## Ordem de montagem

1. **Discriminante** (`CEN-01`, parte "Discriminante"). Um comportamento que só existe com a entrega, visível
   numa ação: o item de menu novo, o botão novo, a coluna nova. Esperado: ele aparece. Sem ele, o ambiente não
   recebeu a entrega: diga ao testador, e os demais cenários esperam — nenhum vira falha.
2. **Critérios do card.** Um cenário por afirmação verificável. Critério composto se divide: "ao aprovar, o
   pedido muda para Aprovado e o vendedor recebe e-mail" são dois cenários, porque podem dar resultados
   diferentes. A fonte é `Card (crit. N)`; a descrição sem critério numerado vira `Card (descrição)`.
3. **Modelos de teste** (`modelos-de-teste/<tipo>.md`) de cada parte. Copie os cenários que se aplicam, adaptando
   ao caso concreto (o campo, o registro, a mensagem). Fonte `Modelo (<arquivo>)` quando o esperado é a regra
   universal do modelo (sem erro do sistema, sem dado perdido, não grava inválido); quando o modelo só diz "conferir
   o que acontece", o esperado vem do card ou do padrão — sem nenhum dos dois, o cenário fica com `Sem fonte` e
   qualquer comportamento estranho vira CONF.
4. **Transversal das telas novas** (`modelos-de-teste/transversal-telas-novas.md`) para toda parte com tela. Fonte
   `Padrão (<decisão>)`.
5. **Pares espelho** (abaixo).
6. **O que o dev entregou** — o comentário de entrega na triagem: cada coisa que ele diz ter feito vira cenário
   (fonte `Card (comentário do dev dd/mm)`), e o que ele diz ter mexido além do card ganha o cenário de que o
   vizinho continua funcionando (fonte `Modelo`).
7. **QA anterior no card** (comentário com lista de ajustes): cada ajuste vira cenário, com fonte
   `Card (comentário dd/mm)`.
8. **Correlação em aberto.** Cada parte que a triagem deixou `A CONFIRMAR` ganha um cenário na parte
   "Correlação com a legado": `Conferir se a legado tem <a parte>`, fonte `Triagem (A CONFIRMAR)`, esperado com a
   hipótese da triagem ("a legado não tem (hipótese)" ou "é a tela X da legado (hipótese)"). Ele só pergunta se há
   correlação — não compara nada — e fecha quando o testador responder ou a legado for vista: `CONFORME` com
   "relato do testador" ou o print `T01-legado-…`. Se a resposta for "é troca de tela", a parte sai daqui para a
   `qa-paridade-legado`. Enquanto ninguém responder, fica `NÃO VERIFICADO` — a dúvida não some calada num CONFORME.

## Pares espelho

Quem implementa testa o caminho que fez; a operação simétrica, que não produziu sintoma, costuma ficar sem o
mesmo tratamento. Para cada operação da entrega, procure o par e derive o cenário:

| A entrega faz | Conferir também |
|---|---|
| incluir | editar (a mesma validação vale?), duplicar/clonar, importar |
| editar | o que fica bloqueado na edição; editar e cancelar não grava |
| aprovar, liberar, finalizar | reprovar, estornar, cancelar, reabrir |
| validar na tela | o mesmo dado chegando por outro caminho (importação, outra tela, edição em lote) |
| mostrar o dado na tela | a grid, o detalhe, a impressão, a exportação — todos mostram o mesmo valor e formato? |
| gravar | reabrir e conferir campo a campo; o registro aparece onde deveria (grid, relatório, outra tela) |
| permitir a quem tem acesso | barrar quem não tem — pelo menu, pela URL, pelo botão da grid |
| campo novo | onde ele aparece depois (detalhe, impressão, filtro, exportação, relatório) |
| regra numa unidade de negócio | a mesma regra noutra unidade, ou com o parâmetro da unidade desligado |

Cada par vira cenário com a fonte do lado que já está decidido ("a inclusão barra; a edição deve barrar igual" →
`Card (crit. 2)` se o critério não distingue inclusão de edição; senão, `Sem fonte`).

## Pré-condições e massa

Antes do primeiro passo, levante o que a funcionalidade exige que exista — e entregue ao testador **uma lista
ordenada, na sequência de criação, com o motivo de cada item**: o cadastro que mora noutra tela, o parâmetro da
unidade que liga a função, o perfil com a permissão nova, o registro na situação certa (pedido faturado, nota
autorizada). Descobrir no meio do teste custa uma interrupção; antes, quinze minutos.

- Registro criado para o teste leva o prefixo `QA` no nome ou na observação, para ser achado e limpo.
- Parâmetro que o teste muda: anote o valor de antes e devolva no fim (`references/navegador.md`: o "Salvar" de
  uma tela de parâmetros pode reenviar o formulário inteiro).
- A homolog é compartilhada com a legado e com o resto do time: nada de massa em volume sem combinar.
- Massa que se mostrou útil vai para o catálogo da funcionalidade no encerramento.
- **Olhe o terreno antes de escrever o esperado que depende dele.** Cenário cujo esperado depende do estado da base
  (grade que já tem linha, registro que já existe, cadastro de apoio) não sai sem antes olhar esse estado na
  homolog, nem que seja abrindo a tela. O relato do dev sobre o que está na base é contexto, não evidência: a base
  dele não é a da homolog. Em consulta ao banco, a de **estrutura** (`INFORMATION_SCHEMA.COLUMNS`) vem antes da de
  **dado** — nome de coluna suposto é a forma mais barata de gastar uma ida ao testador. *(CAND-019, promovida em
  2026-12-30: 3041 r1, 2955 r1, 3044 r1 — Matheus Nascimento)*

## Escrever o cenário

| Coluna | O que vai |
|---|---|
| ID | `CEN-NN`, em sequência; não muda entre rodadas |
| Cenário | a ação, curta, com o elemento entre aspas: `"SALVAR" sem "Vendedor" (grava)` |
| Fonte | `Card (crit. 3)` · `Card (descrição)` · `Card (comentário 05/12)` · `Padrão (moeda numa linha)` · `Modelo (cadastro)` · `Testador` · `Triagem (A CONFIRMAR)` · `Sem fonte` |
| Esperado | **um** desfecho, escrito antes de executar, com o texto literal da tela quando houver; com `Sem fonte`, a hipótese, marcada "(hipótese)" |
| Homolog | o que aconteceu; no NÃO VERIFICADO, o motivo e o que falta |
| Evidência | os prints (`P05`), "P05 + página" quando a leitura veio da página, ou "relato do testador" |
| Status | `CONFORME` · `FALHA (FAL-NN)` · `A CONFIRMAR (CONF-NN)` · `ACEITO (CONF-NN)` · `PADRONIZAÇÃO (PAD-NN)` · `NÃO VERIFICADO` |

O esperado é um desfecho, não uma tabela "se X, então Y": quem prevê tudo nunca erra, e a comparação deixa de ser
objetiva. Errar a previsão é informação.

## Tamanho

Cenário que não pode falhar de jeito nenhum é ruído; cenário que testa três coisas não diz qual falhou. Um card
médio fica entre 15 e 40 cenários. Passou disso, agrupe as variações do mesmo aspecto numa linha ("valores
inválidos em 'Comissão': -1, 101, 'abc'") e mantenha separado o que tem fonte ou resultado diferente.

## Revisão com o testador

Mostre a lista uma vez — `ID · cenário · fonte`, agrupada por parte — e pergunte se falta algo do negócio. Ele
sabe o que o usuário faz de verdade (o caso da filial que fatura para a outra, o pedido com 200 itens). O que ele
acrescentar entra com a fonte `Testador` quando a regra vier dele.
