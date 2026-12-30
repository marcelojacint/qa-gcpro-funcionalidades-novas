# Conhecimento promovido e terreno do GCPro

Ler no início de toda validação (triagem e funcionalidade), antes de montar os cenários. Este arquivo não recebe
observação direta de uma rodada: regra e terreno entram aqui pela manutenção (`qa-manutencao`), com proveniência. A
exceção é o **Débito de cobertura**, que o encerramento de cada rodada atualiza.

Cada regra e cada fato de terreno carrega `depende-de:` — o mecanismo do GCPro que o sustenta. Quando o mecanismo
mudar, `grep "depende-de: <mecanismo>"` lista o que revalidar. Vocabulário fechado (acrescentar só na manutenção):
`ambientes` (URLs, login), `mesmo-banco` (legado e homolog na mesma base), `legado-rede` (a legado só abre na rede do
trabalho ou na VM), `componentes-homolog` (aviso, confirmação, grid, paginação da tela nova), `catalogo-qa-gcpro`
(estrutura do `padroes-legado/`), `azure-devops`, `playwright`, `integracoes-externas` (SEFAZ, marketplace, e-mail),
`comunicacao` (a forma de falar com o testador e com o dev).

## Gatilhos de revalidação em bloco

- **Troca de endereço ou de login dos ambientes** → revalidar `depende-de: ambientes` (e a tabela do `navegador.md`).
- **Legado desligada, aposentada ou movida para fora da rede** → toda entrada `depende-de: legado-rede` e o passo 5.4
  da triagem; sem legado, a correlação passa a depender só do catálogo e do testador.
- **Bancos separados entre legado e homolog** → `depende-de: mesmo-banco` (o aviso de que o gravado na homolog aparece na
  legado deixa de valer).
- **Componente novo de aviso, confirmação ou grid nas telas novas** → `depende-de: componentes-homolog` e os
  "Tropeços conhecidos" do `navegador.md`.
- **Reorganização do `padroes-legado/` no qa-gcpro** → `depende-de: catalogo-qa-gcpro` e o `buscar_par_legado.py`.

## Regras promovidas

Regras que ainda não couberam no corpo de uma skill ou de um modelo (a promoção prefere sempre o texto da skill ou
do modelo). Formato: a regra em uma ou duas frases, `depende-de:` e a proveniência.

Nenhuma até agora.

## Terreno do GCPro

Fatos do ambiente que valem para as funcionalidades novas e não estão em outro arquivo. O terreno operacional do
navegador (login, avisos, PDF, sessão que cai, relatório pesado) está em
`.claude/skills/qa-funcionalidade-nova/references/navegador.md`, herdado do qa-gcpro — não repetir aqui.

- **A busca de código do MCP do Azure DevOps não responde no projeto GCPro** (`search_code` devolve
  `count: 0, infoCode: 15` para termo que existe no repositório). Para achar arquivo ou critério no código, navegue
  a árvore com `repo_repository` + `repo_file` (`list_directory`, recursivo, e `get_content`). **O repositório
  `GCPro` não tem branch `main`**: a branch vem do card ou do comentário do dev (ex.: `feat/3040-Esquadrias-Cadastro`),
  e `list_directory` numa pasta grande estoura o limite — liste por subpasta. Os scripts de migração de banco ficam
  em `scripts/Modelagem/`, com a data no nome; `Database/Tables/<área>/` guarda a definição espelho, que **não** é o
  script aplicado. **O arquivo de migração do card pode não estar na branch servida por padrão**: a `get_content`
  aceita `versionType: "Commit"`, e o commit vem da lista de relações do card (`wit_work_item` com
  `expand: "Relations"`, as entradas `ArtifactLink` com `name: "Fixed in Commit"`). `depende-de: azure-devops`
  *(CAND-002, virada terreno em 2026-12-28: 2955 r1, 3041 r1 e a manutenção de 28/12; 4ª ocorrência no card 3045
  r3, 2026-12-28, Matheus Nascimento — `search_code` por `EtapaAcompanhamentoEsquadrias` e por
  `Producao_EtapaEsquadrias` voltou `count: 0` com `infoCode` 15 e 17, e o
  `scripts/Modelagem/20261223_EtapaAcompanhamentoEsquadrias.sql` não estava na branch padrão, cuja pasta
  `Modelagem/` para no `20261207`; foi lido pelo commit `f142b79a`, vinculado ao card)*
- **Campo dentro de `<fieldset disabled>` mantém `disabled = false` no DOM.** É assim que a tela .NET Core trava o
  modo "Visualizar". Meça "travado" com `isEnabled()` do Playwright ou com `matches(':disabled')`, nunca pela
  propriedade `disabled` do campo. `depende-de: playwright` *(card 2674 r2, 2026-12-28, Matheus Nascimento — lida
  pela propriedade, a tela parecia ter 25 de 34 campos editáveis; os 34 estavam travados)*

## Débito de cobertura

Dimensões que ficaram **não medidas** em rodadas consecutivas que as tocavam. O encerramento de cada rodada
atualiza o contador: soma 1 na dimensão que o card tocava e ficou sem medir, zera a que foi medida, e deixa como
está (n/a) a que o card não toca. Ao chegar a 3, a síntese do encerramento a nomeia para o testador decidir quando
quitar; a montagem dos cenários seguinte propõe absorvê-la se cair no escopo do card.

| Dimensão | Conta quando o card… | Rodadas sem medir | Última atualização |
|---|---|---|---|
| Controle negativo de permissão (usuário sem a permissão) | tem ação restrita a perfil | 2 | 2026-12-30 (card 2674 r2, não medida — CEN-58/59, anti-IDOR por unidade de negócio: segue sem usuário restrito a uma unidade) |
| Persistência reaberta (reabrir e conferir campo a campo) | grava | 0 | 2026-12-30 (card 2674 r2, medida — 797 e 801 relidos campo a campo nas duas telas, e o bloco de IS lido do banco pelo CEN-48) |
| Impressão lida em todas as páginas | gera PDF | 0 | — |
| Responsividade (1366, tablet, celular) | tem tela nova ou mudada | 0 | 2026-12-30 (card 2674 r2, medida — 27/27, RESP-01 MÉDIA) |
| Integração externa real (SEFAZ de homologação, sandbox) | envia algo para fora | 0 | 2026-12-30 (card 2674 r2, medida — NF-e 22.175 e 22.176 transmitidas pelo testador e autorizadas; XML, DANFE e contas a receber conferidos) |
| Volume (lista longa, documento com várias páginas, arquivo grande) | lista, imprime ou importa | 0 | — |

**Saiu da tabela: celular físico (não emulado)** *(manutenção de 2026-12-28, Matheus Nascimento)*. Chegou a 6
rodadas sem medir, de 3041 r1 a 3044 r1. Em todas elas o modo dispositivo do navegador (F12 → Ctrl+Shift+M, com a
largura conferida pelo `innerWidth` e `devicePixelRatio` 1) mediu a responsividade sem deixar passar nada, e os
achados que surgiram apareceram no emulado. Uma dimensão que ninguém mede há 6 rodadas é um alarme que ninguém
atende: o emulado passa a ser o padrão aceito aqui, e o aparelho real entra só se um achado específico pedir (um
gesto, o teclado do sistema por cima do campo, a barra do navegador comendo altura).
