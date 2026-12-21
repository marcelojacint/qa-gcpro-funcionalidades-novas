# Triagem de correlação com a legado — card 3041 · Segmento Esquadrias e regra de exibicao da aba

| Campo | Valor |
|---|---|
| Card | 3041 |
| Funcionalidade | Segmento Esquadrias e regra de exibicao da aba |
| Tela | Unidade de Negocio |
| Tipo do card | Task (pai: User Story #3040 — "[Esquadrias] Cadastro dos dados de esquadria nas telas existentes") |
| Responsável (dev) | Rodrigo Diniz (rodrigo.diniz@smn.com.br) |
| Testador | Matheus Nascimento |
| Data | 2026-12-21 |
| Rodada | r1 |
| Status | CONFIRMADA |
| Classificação | NOVA |
| Rota | qa-funcionalidade-nova |
| Confirmada por | Matheus Nascimento, 2026-12-21 — não contestada (NOVA sem parte A CONFIRMAR; triagem mostrada e os testes seguiram na mesma mensagem) |

## O card

- **Título:** "[Task 1] [Base] Segmento Esquadrias e a regra de exibição da aba"
- **Coluna no board:** Resolved (Sprint 2; `System.BoardColumn` não veio preenchido no item)
- **Discriminante:** "ESQUADRIAS" na lista do combo "Segmento", em Administração > Cadastros > Unidade de Negócio.
  É o único efeito visível da entrega: sem ele na homolog, o script não chegou ao ambiente e o que falhar é ambiente,
  não produto. Nenhuma aba é entregue nesta task.

### Critérios de aceite

Critérios de verificação do card, na íntegra:

1. [ ] "Id do segmento levantado com o DBA e registrado no card, para homologação e produção"
2. [ ] "Script criado em `scripts/Modelagem/`, idempotente, e aplicado em homologação"
3. [ ] "*ESQUADRIAS* aparece no combo de Segmento da tela de Unidade de Negócio sem nenhuma alteração naquela tela"
4. [ ] "Unidade marcada com o segmento e salva; ao reabrir, o segmento permanece"
5. [ ] "A regra única existe, recebe o id da unidade **por parâmetro** e devolve booleano"
6. [ ] "A constante do segmento está declarada em um só lugar"
7. [ ] "Nenhum dos seis pontos do segmento Veículos foi alterado"
8. [ ] "Contrato com a view escolhido e registrado no card, para as Tasks 2 a 5 seguirem o mesmo"
9. [ ] "Estado do chaveamento das quatro opções de menu da República registrado no card (PV-04)"

Cenários de teste do card, na íntegra:

- **Massa:** "uma unidade de negócio da República (a confirmar com o analista de implantação) e uma unidade de outro
  cliente, no mesmo ambiente."
- **CT-01 — O segmento fica disponível:** "1. Aplicar o script em homologação. 2. Abrir Administração > Cadastros >
  Unidade de Negócio e editar uma unidade. 3. Abrir o combo Segmento. — **Esperado:** *ESQUADRIAS* na lista, junto
  dos segmentos que já existiam. Nenhum outro campo da tela mudou."
- **CT-02 — A marcação é gravada:** "1. Escolher *ESQUADRIAS*, salvar, reabrir a unidade. — **Esperado:** o segmento
  permanece *ESQUADRIAS*."
- **CT-03 — O script não duplica:** "1. Rodar o script duas vezes seguidas no mesmo ambiente. — **Esperado:** a
  segunda execução não insere nada e não falha."
- **CT-04 — A regra responde pelas duas unidades:** "1. Com teste unitário, chamar a regra com o id da unidade
  marcada e com o id da unidade de outro cliente. — **Esperado:** verdadeiro para a primeira, falso para a segunda.
  Unidade sem segmento também devolve falso."

Regras que o card declara aplicáveis: **RF-01** ("A unidade de negócio deve poder ser marcada como pertencente ao
segmento *Esquadrias*"); **RN-01** ("A aba *Esquadrias* só aparece quando a unidade de negócio pertence ao segmento
*Esquadrias*"); **RN-04** ("Na tela de Parâmetros - Unidade de Negócio, quem decide se a aba aparece é a **unidade
que está sendo editada**, não a unidade da sessão do usuário. *(A regra criada aqui recebe o id da unidade por
parâmetro, nunca o lê da sessão por conta própria — é isso que permite a Task 4 cumprir a RN-04.)*").

Da User Story #3040, o que alcança esta task: **RN-02** ("Para unidade de qualquer outro segmento, e para unidade
sem segmento, as quatro telas devem ficar **idênticas** às de hoje: nenhuma aba, nenhum campo, nenhuma coluna de
grid, nenhum filtro e nenhuma mensagem nova") e **PV-04** ("**[A confirmar]** se as quatro opções de menu já estão
chaveadas para o sistema novo no ambiente da República… **Não é formalidade:** o card **#2954**, de 08/12/2026,
registra que neste mesmo cliente *'é a tela legada que está sendo servida, embora a opção conste da lista de telas
chaveadas para o sistema novo'*. Conferir o que o ambiente serve, não o que a tabela diz").

### Relato do dev e comentários

Comentário de entrega de Rodrigo Diniz, 2026-12-21 15:07 (único comentário do card), na íntegra:

> @Matheus Nascimento **Segmento Esquadrias: pronto para validar em homologação**
>
> **Onde testar:** Administração > Cadastros > Unidade de Negócio, campo Segmento. Usei a unidade ALUMINIO TESTE
> (GCPro Demonstração), que ficou marcada com ESQUADRIAS.
>
> **O que mudou:** o segmento ESQUADRIAS (id 7) pode ser escolhido na unidade. Também foi criada a regra única que
> diz se a unidade é de esquadrias, que as tasks 3042 a 3045 vão usar.
>
> **Banco:** script `20261221_SegmentoEsquadrias.sql` aplicado em homologação. **Falta em produção**, onde precisa
> rodar antes de o código subir. Confirmar se o id 7 está livre lá.
>
> **Cenários:**
> - CT-01, segmento na lista: ok
> - CT-02, marcar, salvar e reabrir: ok
> - CT-03, rodar o script duas vezes: **não verificado**, depende de acesso ao banco
> - CT-04, regra: ok, por teste automático
>
> **Para as próximas tasks:** as quatro telas vão receber `ViewBag.SegmentoEsquadrias` (verdadeiro ou falso),
> calculado pelo `ISegmentoUnidadeNegocioService` a partir do id da unidade.
>
> **Versão das telas (PV-04):** Matéria-Prima, Linha, Parâmetros - Unidade de Negócio e Etapa abrem na versão nova em
> homologação e na **antiga** em produção, na República. Precisam ser viradas em produção para as abas aparecerem.
>
> **Não é falha:** nenhuma aba nova aparece ainda. Elas vêm nas tasks 3042 a 3045.

Não há comentário de QA anterior no card. Há um commit vinculado ("Fixed in Commit",
`01e42f4d8d7b3fc7e7dd125042d4b46ed3c2c354`, 2026-12-21 14:13).

### O que o card exclui

- **Nenhuma aba é entregue aqui** — "Nenhuma aba é entregue aqui" (card) e "nenhuma aba nova aparece ainda. Elas vêm
  nas tasks 3042 a 3045" (dev). Aba faltando não é falha desta task.
- **A tela de Unidade de Negócio não muda** — "o combo de segmento **já existe** e já grava `IdSegmento`. Nada a
  fazer: com o insert do script, *Esquadrias* passa a aparecer na lista sozinho."
- **Não refatorar os seis pontos do segmento Veículos** — "aqui o risco de regressão não se paga". O card pede o
  contrário: que nada lá tenha mudado.
- **As tabelas do banco não são alteradas** — `Administracao_Segmento` e a coluna `IdSegmento` de
  `Administracao_UnidadeNegocio` já existem; "é só dado".
- **Produção está fora desta rodada** — o próprio dev registra que o script "falta em produção". O QA não roda nada
  em produção (decisão do time: produção é só leitura, e quem consulta é o testador).
- **O sistema legado está fora da entrega inteira** (US #3040): "As quatro telas existem também no .NET Framework…
  Aqui não: nenhum outro cliente precisa destes campos e a República usa as telas novas."

## Partes da funcionalidade

| # | Parte | Tipo | Correlação | Onde na legado | Evidência | Destino | Modelos |
|---|---|---|---|---|---|---|---|
| 1 | "ESQUADRIAS" disponível no combo "Segmento" da Unidade de Negócio (CT-01) | parâmetro | SEM CORRELAÇÃO | — | catálogo sem nenhuma ocorrência de "segmento" em `padroes-legado/` (qa-gcpro, 2026-12-21, HEAD d5e08d07) e sem arquivo do cadastro de Unidade de Negócio; o segmento *Esquadrias* é criado por este card — US #3040: "A República Esquadrias calcula hoje suas esquadrias no **AlumiCalc**, um sistema à parte do GCPro" | aqui | parametro-e-configuracao.md, transversal-telas-novas.md |
| 2 | Marcar a unidade com "ESQUADRIAS", salvar e reabrir — a marcação permanece (CT-02) | cadastro | SEM CORRELAÇÃO | — | mesma evidência da parte 1: o valor não existia antes do card | aqui | cadastro.md, transversal-telas-novas.md |
| 3 | O script de implantação não duplica ao rodar duas vezes (CT-03) | parâmetro (dado de implantação) | SEM CORRELAÇÃO | — | script criado por este card (`scripts/Modelagem/20261221_SegmentoEsquadrias.sql`); nada equivalente na legado | aqui | parametro-e-configuracao.md |
| 4 | A regra única devolve verdadeiro/falso a partir do **id da unidade recebido por parâmetro** (CT-04, RN-04) | parâmetro (regra sem tela) | SEM CORRELAÇÃO | — | o card: "O que **não** existe e esta task cria: um ponto único. Hoje cada controller redeclara a sua propriedade e a sua constante" | aqui | parametro-e-configuracao.md |
| 5 | Nenhuma aba, campo, coluna, filtro ou mensagem nova nas quatro telas — Matéria-Prima, Linha, Parâmetros - Unidade de Negócio e Etapa —, nem na unidade marcada nem nas demais (RN-01, RN-02) | parâmetro (controle negativo) | COM CORRELAÇÃO | Comercial > Desenv. de Produtos > Linha; Administração > Parâmetros > Parâmetros - Unidade Negócio (as de Matéria-Prima e Etapa não estão no catálogo) | US #3040: "As quatro telas existem também no .NET Framework"; `padroes-legado/linha.md:10` e `padroes-legado/parametros-unidade-negocio.md:10` (qa-gcpro) | aqui (contexto, sem comparar) | parametro-e-configuracao.md, transversal-telas-novas.md |
| 6 | As telas do segmento Veículos continuam como estão (sem regressão) | parâmetro (regressão) | SEM CORRELAÇÃO | — | mecanismo que só existe no sistema novo (precedente `ProdutoTerceiroLegendaService.cs`, citado no card); correlação é com a legado, não com a homolog | aqui | parametro-e-configuracao.md |
| 7 | Os registros que o card exige no próprio card: id do segmento para homolog **e produção**, contrato com a view, e o estado do chaveamento das quatro opções de menu da República (critérios 1, 8 e 9; PV-01 e PV-04) | parâmetro (registro de implantação) | SEM CORRELAÇÃO | — | exigência do próprio card | aqui | — |

A parte 5 fica como **contexto**: o esperado dela vem do card (RN-01/RN-02 — as telas ficam idênticas às de **hoje,
na versão nova**), nunca da legado. Comparação de tela com a legado não se faz aqui.

## Conclusão

**NOVA.** Nenhuma parte é troca de tela: o card não entrega nem substitui tela nenhuma — cria um dado (o segmento
*ESQUADRIAS*) e uma regra de back-end, e a única tela que ele toca, a de Unidade de Negócio, já existia na versão nova
e o próprio card manda não alterá-la. As quatro telas que existem também na legado (Matéria-Prima, Linha, Parâmetros -
Unidade de Negócio e Etapa) entram aqui só como **controle negativo**: o que se confere é que nada apareceu nelas,
contra o card, não contra a legado. As abas delas vêm nas tasks 3042 a 3045 e serão triadas nos cards próprios.

Conferido: catálogo da legado do qa-gcpro (HEAD d5e08d07, em dia com o remoto) — zero ocorrência de "segmento" e
nenhum arquivo do cadastro de Unidade de Negócio; `conhecimento/_geral.md` (sem aviso para o testador);
`conhecimento/achados-conhecidos.md` (sem entradas); `evolucao/aprendizados.md` (sem regra promovida e sem débito
acumulado). **Não** foi aberta a legado no navegador: sem indício de correlação a confirmar, e a entrega não tem
antecessora lá.

Nenhuma parte ficou A CONFIRMAR. Fica uma pergunta ao testador que **não** muda a classificação e segue como CONF na
validação: a legado e a homolog usam o mesmo banco (`padroes-legado/parametros-unidade-negocio.md:11`), então a linha
nova de `Administracao_Segmento` passa a existir também para a legado — se o cadastro de Unidade de Negócio da legado
tiver combo de Segmento, "ESQUADRIAS" vai aparecer lá. A US #3040 põe a legado fora do escopo, então isso não é falha
desta task; é só para o testador saber e dizer se quer que se confira.

## Histórico

- 2026-12-21 — triagem aberta por Matheus Nascimento.
- 2026-12-21 — card 3041 e User Story pai #3040 lidos no Azure DevOps (só leitura); comentário de entrega de Rodrigo
  Diniz copiado na íntegra.
- 2026-12-21 — busca no catálogo da legado por "segmento, unidade de negocio, esquadrias, aba" e `grep -rin segmento
  padroes-legado/`: nenhuma ocorrência de "segmento".
- 2026-12-21 — classificada **NOVA**, rota `qa-funcionalidade-nova`. NOVA sem parte A CONFIRMAR: a triagem foi
  mostrada ao testador e os testes seguiram na mesma mensagem.
