# Funcionalidade — aba Esquadrias na Linha

O que a funcionalidade faz na homolog, confirmado em validações. É o ponto de partida do reteste e de todo card
que mexer na mesma área. Cada item traz a fonte: `(card NNNN rN, AAAA-MM-DD, testador)`.

## Onde fica

- Comercial > Desenv. de Produtos > Linha → "+ NOVO" ou "Editar" → janela "ADICIONAR LINHA" / "EDITAR LINHA" →
  barra de abas "DADOS" | "ESQUADRIAS", com "ESQUADRIAS" **em último** *(card 3043 r1, 2026-12-23, Matheus
  Nascimento)*.
- A aba só existe quando a **unidade de negócio ativa é do segmento ESQUADRIAS**. Fora dele, a janela abre sem
  barra de abas nenhuma — não é a aba desabilitada, é a barra inteira que não é renderizada (`.uk-tab` = 0 e
  nenhum elemento `esq-` no HTML) *(card 3043 r1)*.
- A troca de segmento vale **sem relogar**: mudar o segmento da unidade e reabrir a tela já muda a janela
  *(card 3043 r1)*.
- Ambiente do teste: unidade REPUBLICA INDUSTRIA DE ESQUADRIAS (id 149), segmento ESQUADRIAS, login `admin44`
  *(card 3042 r1 e card 3043 r1)*.

## Correlação com a legado

- **NOVA, sem troca de tela.** A tela de Linha já é a tela nova, e a paridade dela foi encerrada CONFORME no
  card 238 r2 do qa-gcpro (2026-12-16). Nenhum campo de esquadria existe na Linha da legado — o catálogo
  `padroes-legado/linha.md` do qa-gcpro lista os campos e nenhum é de esquadria *(card 3043 r1, triagem)*.

## Regras confirmadas

- A aba tem **cinco campos**: "Perfil de contramarco padrão" (lista), "Desconto do contramarco" → "Largura (mm)"
  e "Altura (mm)", "Acréscimo do arremate (mm)" e "Margem de lucro" *(card 3043 r1)*.
- A lista "Perfil de contramarco padrão" traz **só matéria-prima ativa**; a inativa não entra *(card 3043 r1)*.
- **Os cinco campos são opcionais.** Dá para cadastrar a linha sem abrir a aba, salvar com um campo só e apagar
  todos depois — tudo grava e relê *(card 3043 r1)*.
- "Margem de lucro" é uma escolha entre **"Usa a margem geral"** (valor `G`, vem marcado ao abrir, com o campo de
  percentual `disabled`) e **"Margem própria (%)"** (valor `P`, habilita o campo). Voltar para "G" desabilita e
  **limpa** o valor digitado. Cada escolha é relida como foi gravada *(card 3043 r1)*.
- **Os três campos de milímetros e o de margem se comportam de jeitos diferentes** — a r1 dizia que todos usavam a máscara de percentual, e isso estava errado *(corrigido no card 3043 r2, 2026-12-27, Matheus Nascimento)*:
  - "Largura (mm)", "Altura (mm)" e "Acréscimo do arremate (mm)" **não têm máscara de percentual**: digitar "2250" deixa "2250", e "12,5" deixa "12,5". Aceitam no máximo 4 dígitos, sem `maxlength` no HTML — a trava é do script. No banco são `DECIMAL(6, 2)`.
  - Só `esq-margem-lucro` usa a máscara da casa, com `maxlength` 6: "2250" vira "22,50" e "99999999" é cortado em "999,99". O campo "Comissão" dos Parâmetros de Comissão Vendedor se comporta igual.
- Letras não entram nos campos de medida; o sinal "-" é ignorado *(card 3043 r1)*.
- **O botão "SALVAR" não aceita dois cliques.** A função de gravação tem uma flag de reentrância e desabilita o `.gcpro-button-salvar` antes do POST, liberando no `.always()` — no sucesso e no erro. A validação de campo roda **antes** de desabilitar, então nome vazio não deixa o botão travado. Medido pelo número de requisições: duplo clique = 1 POST, no "+ NOVO" e no "Editar". A mesma trava foi aplicada na Etapa (3045) e nos Parâmetros da UN (3044) *(card 3043 r2, 2026-12-27, Matheus Nascimento)*.
- **O nome único também é validado no servidor**, não só na tela: duas abas do navegador salvando o mesmo nome ao mesmo tempo — uma grava, a outra recebe "Já existe uma Linha cadastrada com o nome informado, verifique." pelo `.fail` do POST, e a grid fica com um registro só *(card 3043 r2)*.
- **RN-03 cumprida:** tirar a unidade do segmento Esquadrias, salvar a linha e devolver o segmento traz os cinco
  valores de volta, intactos. Salvar fora do segmento não apaga nem cria dado de esquadria *(card 3043 r1)*.
- Abaixo dos campos fica a frase cinza, literal: "Estes são os valores padrão da linha. Cada tipologia pode
  sobrescrevê-los na aba Opções." *(card 3043 r1)*.
- **Quatro ícones de ajuda** na aba, um por grupo (um só no par "Largura"/"Altura"), com os textos verbatim do
  card; os campos da aba "DADOS" não têm ícone *(card 3043 r1)*.

### Mensagens literais

- Sucesso ao salvar: "Linha salva com sucesso."
- Linha sem nome: "O preenchimento do campo “Linha” é obrigatório."
- Nome repetido: "Já existe uma Linha cadastrada com o nome informado, verifique."
- Confirmação de exclusão: "Deseja realmente excluir esta Linha?" (CANCELAR / EXCLUIR)
- Exclusão sem vínculo: "A linha foi excluída com sucesso."
- **Travas novas desta entrega** (escritas sem crase):
  - "Existe uma matéria-prima vinculada a esta linha, verifique." — excluir linha usada como linha de uma
    matéria-prima
  - "Existe uma matéria-prima vinculada a este banho, verifique." — excluir banho usado por uma matéria-prima
  - "Existe uma linha vinculada a esta matéria-prima, verifique." — excluir a matéria-prima usada como perfil de
    contramarco
- **Travas antigas, que o CV-7 manda continuar valendo** (as três com a crase indevida "à", OBS-01 do card 3043 r1):
  - "Existe um Grupo vinculado à esta linha, verifique."
  - "Existe um Catálogo vinculado à esta linha, verifique."
  - "Existe um Cliente vinculado à esta linha, verifique." — o vínculo do cliente é por "Linhas Liberadas"
    (caixas de marcar) na aba "Dados Adicionais" do cadastro de Cliente *(card 3043 r1)*.
- **As travas disparam em ordem, e a primeira esconde as outras.** Na Linha, a da matéria-prima vem antes das três do CV-7: para medir a do grupo, a do catálogo e a do cliente é preciso uma linha sem matéria-prima, ligando e desligando um vínculo de cada vez. No Banho, a trava da **etapa** ("Existe uma etapa vinculada a este banho, verifique.", da massa do card 3045) vem antes da trava da matéria-prima e esconde a mensagem esperada — isole com um banho novo, só seu *(card 3043 r2, 2026-12-27, Matheus Nascimento)*.
- O campo "Linha" corta em **50 caracteres** *(card 3043 r1)*.
- O "×" da janela fecha **sem perguntar**, descartando o que foi digitado *(card 3043 r1)*.

## Banco

- Os cinco campos ficam na tabela complementar **`Comercial_LinhaEsquadrias`**, não em `Comercial_Linha`:
  PK clustered `Comercial_LinhaEsquadrias_PK` em `IdLinha` (1:1 de verdade), FK para `Comercial_Linha (IdLinha)`
  com **delete Cascade** — é o que faz o complemento sair junto com a linha — e FK de `IdMateriaPrimaContramarco`
  para `Almoxarifado_MateriaPrima (IdMateriaPrima)` com No Action (a trava do contramarco é da aplicação). Tem
  auditoria própria (`IdUsuarioCadastro`, `DataCadastro`, `IdUsuarioUltimaAlteracao`, `DataUltimaAlteracao`)
  *(card 3043 r1, consulta do testador)*.
- **Salvar sem preencher nada cria o registro complementar com os cinco campos NULL**, em vez de não criar
  registro. Sem efeito para o usuário e sem fonte que diga o contrário — não virou item *(card 3043 r1)*.
- **`Comercial_Linha` continua com as 12 colunas de antes** — `IdLinha`, `IdGrupoEconomico`, `NomeLinha`, `Ativo`, `IdUsuarioCadastro`, `DataCadastro`, `IdUsuarioUltimaAlteracao`, `DataUltimaAlteracao`, `IdUnidadeNegocio`, `IdClassificacao`, `IdTipoLancamento` e `IdPrazoPagamento` —, nenhuma de esquadria *(card 3043 r2, 2026-12-27, consulta do testador)*.
- **O script é idempotente de verdade:** `scripts/Modelagem/20261221_LinhaEsquadrias.sql` é um `CREATE TABLE` único dentro de `IF OBJECT_ID('dbo.Comercial_LinhaEsquadrias', 'U') IS NULL`, sem `DROP` e sem `ALTER`. Rodado uma segunda vez na homolog: "Comandos concluídos com êxito.". Em 27/12/2026 ele ainda não estava na `main` — vive na branch `feat/3040-Esquadrias-Cadastro`, com os outros scripts do módulo Esquadrias *(card 3043 r2)*.
- **O teto de 999,99% da margem é da coluna, não de uma regra:** `MargemLucro DECIMAL(5, 2)`. Os três campos de mm são `DECIMAL(6, 2)` *(card 3043 r2)*.

## Parâmetros que mudam o comportamento

- **Segmento da unidade de negócio** (Administração > unidade de negócio → "Segmento"): só `ESQUADRIAS` faz a
  barra de abas e a aba "ESQUADRIAS" existirem na janela de Linha. Qualquer outro segmento: janela sem abas
  *(card 3043 r1)*.

## Decisões do testador

- Achado "duplo clique em SALVAR cria duas linhas" → **FAL-01 (MÉDIA)** *(card 3043 r1, 2026-12-23, Matheus
  Nascimento)*. **Corrigida e conferida na r2** *(2026-12-27)*.
- Achado "margem própria aceita 999,99%" → CONF-01, que ficou pendente na r1 e foi decidida na r2: **ACEITO — só este card**. Qualquer percentual até 999,99% vale; margem acima de 100% é legítima em formação de preço por markup, e o teto é o da coluna, não uma regra. Outro card pode fixar teto se o negócio pedir *(card 3043 r2, 2026-12-27, Matheus Nascimento)*.
- Achado "crase nas três mensagens antigas" → **OBS-01**, não pesa no resultado *(card 3043 r1, 2026-12-23,
  Matheus Nascimento)*. Na r2 o testador decidiu pedir a correção **só nesta tela**, sem varrer Grupo, Unidade de Medida e Tipo Documento *(2026-12-27)*.
- **Massa preservada:** a exclusão da "QA PERFIL CONTRAMARCO 3043" não é refeita a cada rodada — ela é o perfil da massa, e o mesmo controle positivo se mede no banho *(card 3043 r2, 2026-12-27, Matheus Nascimento)*.
- **POST forjado está fora do escopo:** a limpeza do DTO fora do segmento (CV-5) se mede pelo olhar do usuário — o cliente manda `"esquadrias":null` e o dado gravado sobrevive —, não forjando requisição *(card 3043 r2, 2026-12-27, Matheus Nascimento)*.

## Massa útil

Deixada na homolog para o reteste, por decisão do testador *(card 3043 r1, 2026-12-23)*, na unidade REPUBLICA
INDUSTRIA DE ESQUADRIAS:

- **QA LINHA 3043** — com os cinco campos preenchidos: perfil = "QA PERFIL CONTRAMARCO 3043", largura 15,00,
  altura 8,00, arremate 25,00, margem própria 22,50
- **QA LINHA 3043 F** — linha livre, sem nenhum vínculo: serve para medir cada trava de exclusão isoladamente, sem mexer na massa do catálogo *(card 3043 r2)*. A "QA LINHA 3043 B" da r1 foi excluída na r2, junto com as linhas C, D, E e G criadas para os testes.
- **QA PERFIL CONTRAMARCO 3043** — matéria-prima ativa, tipo "QA ESQUADRIAS 3042", Perfil, linha =
  "QA LINHA 3043", cor = "QA BANHO 3043"
- **QA BANHO 3043** — banho usado pela matéria-prima acima
- **QA GRUPO 3043**, **QA CATALOGO 3043**, **QA CLIENTE 3043** — serviram às três travas do CV-7; os vínculos com
  a linha foram desfeitos no fim do teste, os registros continuam na base
- **Cuidado com a massa do card 3045** (QA ETAPA 3045 A/B/C): há uma etapa ligada ao "QA BANHO 3043", e a trava da etapa dispara antes da trava da matéria-prima. Para medir a do banho, crie um banho próprio ("QA BANHO 3043 R2"), aponte a cor da matéria-prima para ele, meça e devolva a cor — sem tocar na massa do 3045 *(card 3043 r2)*.

## Ainda não visto

- A aba "Opções" da tipologia, que sobrescreve estes valores padrão: o card 3043 a cita na frase de ajuda, mas
  não a entrega nem a toca *(fez falta: card 3043 r1)*.
- Comportamento com **mais de uma matéria-prima ativa** na lista de perfil: a unidade tinha só uma
  *(fez falta: card 3043 r1)*.
