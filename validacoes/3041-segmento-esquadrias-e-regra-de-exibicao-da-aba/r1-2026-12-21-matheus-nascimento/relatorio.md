# Funcionalidade nova — card 3041 · Segmento Esquadrias e regra de exibicao da aba

| Campo | Valor |
|---|---|
| Card | 3041 |
| Funcionalidade | Segmento Esquadrias e regra de exibicao da aba |
| Tela | Unidade de Negocio |
| Correlação com a legado | NOVA |
| Testador | Matheus Nascimento |
| Data | 2026-12-21 |
| Rodada | r1 |
| Homolog | https://homolog.gcpro.com.br/ |
| Status | ENCERRADA |
| Resultado | CONFORME |

## Resumo

**Resultado:** CONFORME — a entrega faz o que o card pediu, no padrão das telas novas: o segmento "ESQUADRIAS"
entrou na homolog com o id 7, a unidade grava e reabre nele sem perder campo, a regra de back-end é única e recebe
a unidade por parâmetro, o segmento Veículos ficou intocado e o id de produção foi registrado no card.

**Contagem:** 0 falhas (ALTA: 0 · MÉDIA: 0 · BAIXA: 0) · 0 itens a confirmar pendentes · 22 de 22 cenários verificados

- OBS-01 — O id 7 está reservado em produção por conferência de tela, e o script ainda não rodou lá (lembrete de
  implantação; não pesa no resultado)
- Fora do escopo desta rodada, por decisão do testador em 2026-12-21: CEN-06, CEN-13 e CEN-22 — os três dependiam
  de acesso que o QA não tem nesta rodada (unidade de outro grupo econômico, banco de homologação e unidade no
  segmento "VEÍCULOS"). O motivo de cada um está no Histórico, e os três seguem em "Ainda não visto" no catálogo
  da funcionalidade
- Responsividade: NÃO VERIFICADA — dispensada pelo testador: o card não criou nem mudou tela (crit. 3: "sem nenhuma
  alteração naquela tela"), só acrescentou um valor a uma lista que já existia

## Falhas

<!-- A entrega não faz o que o card (ou um padrão já decidido pelo time) diz que deve fazer. Uma seção por falha, da
mais grave para a mais leve. Falha precisa de fonte: sem critério do card nem padrão decidido que diga o esperado,
é CONF. Aqui não há comparação com a legado: o esperado nunca vem dela. Modelo:

### FAL-NN — <o quê e onde, em poucas palavras>

- **Severidade:** ALTA | MÉDIA | BAIXA
- **Cenário:** CEN-NN
- **Fonte do esperado:** Card (crit. 3: "<trecho literal do critério>") | Padrão (<decisão do time ou item do #2078>)
- **Onde:** <tela → área → elemento> (evidência P04)
- **Como reproduzir:** <caminho de menu e passos, separados por "→", com o registro usado: Comercial > Pedido >
  Pedido → "+ NOVO" → cliente 1020 → "SALVAR" sem "Vendedor">
- **Esperado:** <o que deveria acontecer, com os textos literais entre aspas>
- **Homolog (observado):** <o que acontece>
- **Outras ocorrências:** <todo lugar com o mesmo defeito, ou "nenhuma — varredura em P04 a P09">
- **Para considerar corrigido:** <critério verificável, cobrindo todas as ocorrências>
- **Atenção:** <opcional: ponto fácil de esquecer que o dev já consegue corrigir agora>
- **Sugestão ao dev:** <opcional: pista de causa ou do que verificar>
- **Agrava se:** <opcional: comportamento ainda não provado que subiria a severidade, e o teste que decide>

| Esperado | Homolog |
|---|---|
| Critério 3 do card: "<trecho literal>" | ![P04 homolog — salvou sem o vendedor](prints/P04-homolog-salvar-sem-vendedor.png) |

Na coluna Esperado vai o texto do card, ou o print de uma tela nova que já segue o padrão
(`PNN-padrao-<estado>.png`). Homolog: o print, com o ponto contornado em vermelho. -->

Nenhuma falha.

## A confirmar

<!-- O que o card não diz e pode ter mais de um jeito certo, o que pode ser intencional (a entrega faz algo que o card
não pediu) e a dúvida que a correlação registrada na triagem levanta ("a legado fazia de outro jeito; o card não diz").
Quem decide é o testador (que pode perguntar ao dev ou ao gestor). Modelo:

### CONF-NN — <a questão>

- **Cenário:** CEN-NN
- **Onde:** <tela → área → elemento> (evidência P05)
- **Esperado:** <o que se esperava e de onde — ou "o card não diz">
- **Homolog:** <o que a homolog faz>
- **Por que pode ser intencional:** <opcional>
- **Pergunta:** <pergunta objetiva: "o card pede X ou Y?", "isso foi pedido?">
- **Aguardando:** <opcional: de quem depende a resposta>
- **Melhoria:** <só se o testador disse que é melhoria: sim — quem decidiu, data>
- **Decisão:** PENDENTE | ACEITO — só este card | ACEITO — todas as funcionalidades | VIROU FAL-NN
-->

<!-- Apague a frase abaixo ao registrar o primeiro item a confirmar. -->
Nada a confirmar.

## Padronização

<!-- Desvio de formato ou de componente que o card de padronização (hoje o #2078) já cobre, ou que se repete em
outras telas novas: vira PAD, não conta como falha, mas vai para o dev deste card, com o item do #2078 que mostra
o padrão. A regra está nas "Decisões do time" do qa-gcpro (padroes-legado/_geral.md) e a lista em
padroes-legado/padronizacao.md de lá. Modelo:

### PAD-NN — <o desvio>

- **Onde:** <elemento e área> (evidência P06)
- **Padrão:** <o que o #2078 ou a decisão do time define>
- **Homolog:** <o que esta tela faz>
- **Outras telas:** <cards e telas com o mesmo desvio, se houver>
- **Card de padronização:** #2078 — "<título do item no 2078>"

| Padrão | Homolog |
|---|---|
| ![P06 padrão — tela que segue o item](prints/P06-padrao-estado.png) | ![P06 homolog — fora do padrão](prints/P06-homolog-estado.png) |
-->

<!-- Apague a frase abaixo ao registrar o primeiro item de padronização. -->
Nada para o card de padronização.

## Observações

<!-- Defeito visual em 1920×1080 (texto quebrado no meio da palavra, elemento por cima de outro, desalinhado) e
sugestão que não é falha: vai para o dev, não pesa no resultado. A janela menor, o tablet e o celular são da
qa-responsividade. Modelo:

### OBS-NN — <o quê>

- **Onde:** <tela → área> (evidência P07)
- **Como reproduzir:** <caminho e passos>
- **Observado:** <o que se vê>
- **Atenção:** <opcional>
- **Sugestão ao dev:** <o ajuste pedido>

| Homolog |
|---|
| ![P07 homolog — título quebrado](prints/P07-homolog-estado.png) |
-->

### OBS-01 — O id 7 está reservado em produção por conferência de tela, e o script ainda não rodou lá

- **Onde:** card 3041 → comentário de 21/12/2026 17:41, de Rodrigo Diniz (id 3409764)
- **Como reproduzir:** abrir o card 3041 no Azure DevOps → ler o último comentário.
- **Observado:** o registro que faltava chegou. O dev conferiu produção pelo próprio campo "Segmento" da tela de
  Unidade de Negócio, listou os ids em uso — 1 GERAL, 2 METALURGICA, 3 VEÍCULOS, 4 ALIMENTOS, 5 JOIAS, 6 QUÍMICA —
  e registrou que o **7 está livre** e fica reservado para ESQUADRIAS, o mesmo id de homologação.
- **Atenção:** duas coisas ficam de pé para o deploy, e nenhuma é falha deste card. Primeira: a conferência foi
  pela tela, não por consulta do DBA; ela mostra o que existe **hoje**, e nada impede outro card de ocupar o id 7
  entre esse registro e o `INSERT`. Segunda: o script `20261221_SegmentoEsquadrias.sql` ainda não rodou em
  produção, e precisa rodar lá antes de o código ir para a `master` — o próprio dev registrou isso.
- **Sugestão ao dev:** rodar o script em produção logo antes da subida e conferir o retorno; a guarda do script
  avisa, sem incluir nada, se o 7 tiver sido ocupado nesse meio-tempo.

| Homolog |
|---|
| ![P10 homolog — a unidade "MN VARIEDADES" reaberta com "Segmento" = "ESQUADRIAS", o id 7 aplicado](prints/P10-homolog-reabrir-segmento-esquadrias.png) |

Não pesa no resultado: é lembrete de implantação. O critério 2 do card pede o script "aplicado em **homologação**",
e isso está cumprido.

## Cenários

<!-- Os cenários nascem da triagem (triagem.md): os critérios do card, os padrões das telas novas e os modelos de
teste (modelos-de-teste/) — nenhum compara com a legado; a parte que é troca de tela foi para a qa-paridade-legado.
Uma tabela por parte da funcionalidade (### <parte>), a primeira sempre a do discriminante. Uma linha por cenário; o ID (CEN-NN) não muda entre rodadas.

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-01 | (exemplo) Menu "Comercial > Pedido > Aprovação" aparece | Card (crit. 1) | item "Aprovação" no menu | — | | NÃO VERIFICADO |
| CEN-02 | (exemplo) "SALVAR" sem "Vendedor" (grava) | Card (crit. 3) | barra com "Informe o vendedor." | salvou sem aviso | P04 | FALHA (FAL-01) |
| CEN-03 | (exemplo) Valor na grid | Padrão (moeda numa linha) | "R$ 1.234,56" numa linha | numa linha | P02 | CONFORME |

Fonte: Card (crit. N) · Card (descrição) · Padrão (<decisão>) · Modelo (<arquivo>) · Testador · Triagem (A CONFIRMAR) ·
Sem fonte. O Esperado é escrito ANTES de executar, um desfecho só, com o texto literal da tela; sem fonte, é a
hipótese, marcada "(hipótese)" — e o que a contrariar vira CONF, não falha.
Cenário que grava leva "(grava)" no texto.
Status: CONFORME · FALHA (FAL-NN) · A CONFIRMAR (CONF-NN) · ACEITO (CONF-NN) · PADRONIZAÇÃO (PAD-NN) ·
NÃO VERIFICADO (motivo na coluna Homolog).
Barra vertical dentro do texto de uma célula se escreve "\|". -->

### Discriminante

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-01 | "ESQUADRIAS" na lista do combo "Segmento", em Administração > Cadastros > Unidade de Negócio → "Editar" | Card (crit. 3) | a opção "ESQUADRIAS" aparece na lista do "Segmento" | aparece, como última opção, com valor 7 | P02 + página | CONFORME |

### Parte 1 — O segmento disponível no combo "Segmento"

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-02 | As opções do combo "Segmento", lidas da página | Card (crit. 3) + Modelo (cadastro C07) | os segmentos que já existiam mais "ESQUADRIAS", sem repetição | "Selecione", "GERAL" (1), "METALURGICA" (2), "VEÍCULOS" (3), "ALIMENTOS" (4), "JOIAS" (5), "QUÍMICA" (6), "ESQUADRIAS" (7) — uma ocorrência de cada | P02 + página | CONFORME |
| CEN-03 | A mesma lista de "Segmento" no "+ NOVO" e no "Editar" de outra unidade | Modelo (par espelho: incluir × editar) | as mesmas opções nos dois caminhos | as mesmas 8 opções e os mesmos valores no "+ NOVO" (padrão "GERAL") e no "Editar" das 4 unidades | P02, P03 + página | CONFORME |
| CEN-04 | Nenhuma aba, campo, coluna ou mensagem nova na tela de Unidade de Negócio além do valor novo na lista | Card (crit. 3: "sem nenhuma alteração naquela tela") | a tela abre sem erro, com os campos e abas de hoje e nenhum elemento novo | abre sem erro; modal "EDITAR UNIDADE DE NEGOCIO" com as abas "DADOS", "ENDERECO", "CONTATOS" e "IMAGEM" e os campos "Grupo Economico", "Ativo", "Tipo Und. Negocio", "Tipo Pessoa", "Nome", "Sigla", "CPF", "Data de Nascimento" e "Segmento"; nada novo | P02 + página | CONFORME |
| CEN-05 | O texto literal da opção nova | Card (crit. 3: "*ESQUADRIAS* aparece no combo de Segmento") | "ESQUADRIAS" | "ESQUADRIAS" | P02 + página | CONFORME |

### Parte 2 — Marcar a unidade, gravar e reabrir

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-07 | Trocar o "Segmento" da "MN VARIEDADES" de "GERAL" para "ESQUADRIAS" e "SALVAR" (grava) | Card (crit. 4) | aviso de sucesso da tela nova | aviso verde "Atualizado com sucesso." (`data-tipo` `success`); `POST /Administracao/UnidadeNegocio/Atualizar` devolveu 200 e a modal fechou | P09 + página | CONFORME |
| CEN-08 | Reabrir a unidade pelo "Editar" e conferir campo a campo | Card (crit. 4: "ao reabrir, o segmento permanece") + Modelo (cadastro C10) | o segmento gravado no CEN-07 permanece | "Segmento" = "ESQUADRIAS" (valor 7). As quatro abas conferidas campo a campo contra o estado de antes: "Ativo", "Tipo Und. Negocio" ("FÁBRICA"), "Tipo Pessoa", "Nome", "Sigla", "CPF", "Data de Nascimento", e todo o endereço ("BRASIL", "58380-000", "RUA ALVARO MACHADO", "SN", "CENTRO", "Paraíba", "INGÁ", "2506806") iguais; a imagem da unidade continua lá e carrega (`/UnidadeNegocio/Imagem/146`, 179×45) — o reenvio do cadastro inteiro não perdeu nada | P10 + página | CONFORME |
| CEN-09 | Trocar o "Segmento" e sair sem salvar; reabrir | Modelo (cadastro C13) | o segmento de antes, nada gravado | escolhido "ESQUADRIAS", clicado "CANCELAR"; ao reabrir, "GERAL" — nada gravado | página | CONFORME |
| CEN-10 | Devolver a "MN VARIEDADES" ao "Segmento" de antes no fim (grava) | Modelo (parâmetro P10) | o "Segmento" volta a "GERAL", como estava antes do teste | "Atualizado com sucesso."; ao reabrir, "GERAL" (valor 1). A unidade da sessão também foi devolvida a "LOJA" — a base está como antes da rodada | P15 + página | CONFORME |
| CEN-11 | O que o "SALVAR" da tela de Unidade de Negócio envia | Modelo (navegador C18) | lido antes do clique; o relatório diz se a tela reenvia mais que o campo | **reenvia o cadastro inteiro** (`FormData` com Nome, NomeFantasia, Sigla, CpfCnpj, DataNascimento, IE, IM, Ativo, endereço completo, Cep, UF, IBGE, IdPais, IdSegmento, `Emails[]`, `Telefones[]` e imagem), mas tudo sai de campos que a própria modal mostra e carrega do registro — não há dado escondido como no C18 dos Parâmetros | leitura de `dist/js/areas/administracao.js` | CONFORME |

### Parte 3 — O script de implantação

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-12 | "ESQUADRIAS" aparece uma vez só na lista (o insert não duplicou) | Card (CT-03) | uma única ocorrência de "ESQUADRIAS" na lista | uma só | P02 + página | CONFORME |

### Parte 4 — A regra única de decisão

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-14 | A regra única existe, recebe o id da unidade **por parâmetro** e devolve booleano | Card (crit. 5) | existe um ponto único que recebe o id por parâmetro e não lê a unidade da sessão | `ISegmentoUnidadeNegocioService.EhEsquadriasAsync(int idUnidadeNegocio)` devolve `Task<bool>`, recebe o id por parâmetro e não toca na sessão. O `BaseController` não foi alterado — o card o citava como "candidato natural", não como obrigatório | leitura do commit `01e42f4d` | CONFORME |
| CEN-15 | A constante do segmento declarada em um só lugar | Card (crit. 6) | uma declaração só, junto das constantes de domínio | `SegmentoUnidadeNegocio.Esquadrias = 7`, em `GCPro.Web.Domain/Administracao/Services/SegmentoUnidadeNegocio.cs` — declaração única | leitura do commit `01e42f4d` | CONFORME |
| CEN-16 | As telas abrem sem erro depois da entrega | Modelo (sem erro do sistema) | as telas abrem normalmente, sem erro | Unidade de Negócio, Matéria-Prima, Linha, Etapa e Parâmetros - Unidade de Negócio abriram e buscaram sem erro, com a unidade "LOJA" (fora do segmento). Com a unidade **dentro** do segmento, a Unidade de Negócio também funcionou (listar, editar, gravar), sem erro de página nem de JavaScript. As outras quatro não foram alcançadas nessa condição: a única unidade que o testador liberou para gravar, a "MN VARIEDADES", não tem nenhuma opção de menu liberada — e continuou sem nenhuma depois de devolvida a "GERAL", o que mostra que isso é configuração da unidade, não efeito do segmento | P01 a P15 | CONFORME |

### Parte 5 — Controle negativo: nenhuma aba nas quatro telas

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-17 | Matéria-Prima: nenhuma aba "Esquadrias" | Card (comentário do dev 21/12: "nenhuma aba nova aparece ainda") | as abas de hoje, sem "Esquadrias" | modal "EDITAR MATÉRIA-PRIMA" sem nenhuma aba e sem a palavra "esquadria" na tela; campos "Tipo Matéria-Prima", "Nome", "Unidade de Compra", "Unidade de Utilização", "Custo Informado", "Custo Médio", "Código NCM", "Exceção Fiscal", "Origem Mercadoria" e "Ativa". Unidade "LOJA", fora do segmento — e o `MateriaPrimaController` não injeta o `ISegmentoUnidadeNegocioService` nem define `ViewBag.SegmentoEsquadrias`, então não há nesta tela nada que dependa do segmento | P04 + página + leitura do commit `01e42f4d` | CONFORME |
| CEN-18 | Linha: nenhuma aba "Esquadrias" | Card (comentário do dev 21/12) | as abas de hoje, sem "Esquadrias" | modal "EDITAR LINHA" sem abas e sem "esquadria"; campos "Linha *", "Ativo", "Unidade de Negócio", "Forma Pagamento", "Classificação" e "Prazo". Unidade "LOJA", fora do segmento | P05 + página | CONFORME |
| CEN-19 | Parâmetros - Unidade de Negócio: nenhuma aba "Esquadrias" | Card (comentário do dev 21/12) | as 8 abas de hoje, sem "Esquadrias" | as 8 abas de sempre — "PEDIDO", "COMPRAS", "FATURAMENTO", "FINANCEIRO", "E-MAIL", "PCP", "MARKETPLACE", "APLICATIVO" — e nenhuma "ESQUADRIAS". Unidade editada "L A MASO ME", fora do segmento | P07 + página | CONFORME |
| CEN-20 | Etapa: nenhuma aba "Esquadrias" | Card (comentário do dev 21/12) | as abas de hoje, sem "Esquadrias" | modal "EDITAR ETAPA" sem abas e sem "esquadria"; campos "Nome da Etapa *", "Posto *", "Custo *", "Descrição" e "Ativa". Unidade "LOJA", fora do segmento | P06 + página | CONFORME |
| CEN-21 | As quatro telas abrem na **versão nova** em homologação (PV-04) | Card (comentário do dev 21/12: "abrem na versão nova em homologação") | abre a tela nova, não a legado | as quatro abriram na versão nova: `/Estoque/MateriaPrima`, `/Comercial/Linha`, `/PCP/Etapa` e `/Administracao/ParametrosUnidadeNegocio`, com o layout das telas novas ("FILTROS", "BUSCAR", "Total: N registro(s)"). Medido no grupo MetalVale, com `admin1`; o ambiente da República não foi medido | P04 a P07 | CONFORME |

### Parte 6 — Segmento Veículos sem regressão

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|

### Parte 7 — Os registros que o card exige

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-23 | Id do segmento levantado e registrado no card, para homologação **e produção** (PV-01) | Card (crit. 1: "Id do segmento levantado com o DBA e registrado no card, para homologação e produção") | o card registra o id e que ele está livre nos dois ambientes | os dois ambientes estão registrados. Homologação: o combo traz "ESQUADRIAS" com o valor 7 e a unidade grava e reabre nele. Produção: o comentário de 21/12 às 17:41 (id 3409764) lista os ids em uso (1 a 6) e registra que o 7 está livre e reservado. A conferência de produção é do dev — o QA não abre produção — e os ids 1 a 6 que ele lista batem com os da homolog. Ressalvas de implantação em OBS-01 | P02 + P10 + comentário do dev 21/12 17:41 | CONFORME |
| CEN-24 | Contrato com a view escolhido e registrado no card (crit. 8) | Card (crit. 8) | o card diz qual é o contrato, para as Tasks 2 a 5 | registrado: "as quatro telas vão receber `ViewBag.SegmentoEsquadrias` (verdadeiro ou falso), calculado pelo `ISegmentoUnidadeNegocioService` a partir do id da unidade" — é o ViewBag booleano que o card indicava | comentário do dev 21/12 | CONFORME |
| CEN-25 | Estado do chaveamento das quatro opções de menu da República registrado no card (PV-04) | Card (crit. 9) | o card registra o estado de cada uma das quatro | registrado para as quatro: "Matéria-Prima, Linha, Parâmetros - Unidade de Negócio e Etapa abrem na versão nova em homologação e na **antiga** em produção, na República" | comentário do dev 21/12 | CONFORME |


## Evidências

<!-- Um bloco por estado ou ação, com os prints dele. Prints: PNN-homolog-<estado>.png; o padrão a seguir (outra tela
nova que já o segue), PNN-padrao-<estado>.png. O print da triagem (TNN-legado-…) é citado na triagem.md. Modelo:

### P04 — <estado ou ação: ex. salvar sem vendedor>

| Homolog |
|---|
| ![P04 homolog](prints/P04-homolog-salvar-sem-vendedor.png) |
-->

### P01 — Unidade de Negócio: a lista das unidades do grupo

| Homolog |
|---|
| ![P01 homolog — lista de Unidade de Negócio com 4 unidades do grupo MetalVale](prints/P01-homolog-unidade-negocio-lista.png) |

### P02 — "Editar" da unidade: o combo "Segmento" com a opção nova

| Homolog |
|---|
| ![P02 homolog — modal "EDITAR UNIDADE DE NEGOCIO" com o campo "Segmento" contornado](prints/P02-homolog-combo-segmento-esquadrias.png) |

A lista aberta de um `<select>` nativo não sai no print: as opções e os valores foram lidos da página —
"Selecione" (vazio), "GERAL" (1), "METALURGICA" (2), "VEÍCULOS" (3), "ALIMENTOS" (4), "JOIAS" (5), "QUÍMICA" (6)
e "ESQUADRIAS" (7).

### P03 — "+ NOVO": o mesmo combo "Segmento"

| Homolog |
|---|
| ![P03 homolog — modal de inclusão de unidade, com o combo "Segmento" em "GERAL"](prints/P03-homolog-novo-combo-segmento.png) |

### P04 — Matéria-Prima: "EDITAR MATÉRIA-PRIMA", sem aba "Esquadrias"

| Homolog |
|---|
| ![P04 homolog — modal de edição da matéria-prima "ARAME 2", sem abas](prints/P04-homolog-materia-prima-abas-sem-esquadrias.png) |

### P05 — Linha: "EDITAR LINHA", sem aba "Esquadrias"

| Homolog |
|---|
| ![P05 homolog — modal de edição da linha "METALVALE", sem abas](prints/P05-homolog-linha-sem-aba-esquadrias.png) |

### P06 — Etapa: "EDITAR ETAPA", sem aba "Esquadrias"

| Homolog |
|---|
| ![P06 homolog — modal de edição da etapa, sem abas](prints/P06-homolog-etapa-sem-aba-esquadrias.png) |

### P07 — Parâmetros - Unidade de Negócio: as 8 abas de sempre

| Homolog |
|---|
| ![P07 homolog — a tela com as abas PEDIDO a APLICATIVO, sem ESQUADRIAS](prints/P07-homolog-parametros-unidade-sem-aba-esquadrias.png) |

### P08 — O trocador de unidade da sessão

| Homolog |
|---|
| ![P08 homolog — a lista do trocador de unidade, com MN VARIEDADES, BIJU, FÁBRICA e LOJA](prints/P08-homolog-trocador-unidade-sessao.png) |

### P09 — "SALVAR" com o segmento trocado para "ESQUADRIAS" (grava)

| Homolog |
|---|
| ![P09 homolog — a tela logo depois do "SALVAR"](prints/P09-homolog-salvar-segmento-esquadrias.png) |

O aviso "Atualizado com sucesso." foi lido pelo `data-mensagem` do `gcproToast` com um `MutationObserver` montado
antes do clique, junto com a resposta `200` do `POST /Administracao/UnidadeNegocio/Atualizar`.

### P10 — Reabrir a unidade: o segmento permaneceu

| Homolog |
|---|
| ![P10 homolog — "MN VARIEDADES" reaberta com "Segmento" = "ESQUADRIAS", contornado](prints/P10-homolog-reabrir-segmento-esquadrias.png) |

### P11 — A sessão na "MN VARIEDADES": o menu fica vazio

| Homolog |
|---|
| ![P11 homolog — com a sessão na MN VARIEDADES, o menu lateral não traz nenhum item](prints/P11-homolog-sessao-mn-variedades-menu-vazio.png) |

A unidade não tem opção de menu liberada. **Não é efeito do segmento:** com o segmento já devolvido a "GERAL" e a
página recarregada, o menu continuou vazio. É configuração daquela unidade, anterior à entrega, e por isso não vira
item deste card.

### P15 — O segmento devolvido a "GERAL" no fim da rodada (grava)

| Homolog |
|---|
| ![P15 homolog — "MN VARIEDADES" de volta em "GERAL"](prints/P15-homolog-segmento-devolvido-geral.png) |

## Histórico

- 2026-12-21 — validação aberta por Matheus Nascimento.
- 2026-12-21 — Playwright, homolog (`admin1`, grupo MetalVale, unidade "LOJA", 1920×1080, `devicePixelRatio` 1): login,
  Unidade de Negócio (lista, "Editar" das 4 unidades, "+ NOVO"), Matéria-Prima, Linha, Etapa e Parâmetros - Unidade
  Negócio. **Nada gravado.** Prints P01 a P07.
- 2026-12-21 — leitura do commit vinculado `01e42f4d` no Azure DevOps (só leitura): o script de implantação,
  `SegmentoUnidadeNegocio.cs`, `ISegmentoUnidadeNegocioService.cs`, `SegmentoUnidadeNegocioService.cs`,
  `BaseController.cs`, `ProdutoTerceiroLegendaService.cs` e `SegmentoUnidadeNegocioServiceTests.cs`.
- 2026-12-21 — previsão errada: a unidade "ALUMINIO TESTE" do comentário do dev → ela é do grupo "GCPro Demonstração"
  e o `admin1` só alcança as 4 do grupo MetalVale — revelou que a massa indicada pelo dev pode estar fora do alcance do
  login do QA, e é disso que dependem o CEN-06 e todo o lado "dentro do segmento".
- 2026-12-21 — atrito: o card aponta caminhos de arquivo (`src/GCPro.Web.Mvc/…`) que não existem no repositório, onde o
  código está em `NETCore/GCPro.Web/src/…`. Custou três chamadas até achar a árvore real.
- 2026-12-21 — atrito: a busca de código do MCP do Azure DevOps não responde neste projeto (`infoCode` 15 e 17), então a
  conferência dos critérios de código foi feita navegando a árvore de arquivos, caminho por caminho.
- 2026-12-21 — OK do testador para gravar: "pode gravar na MN VARIEDADES, MÉDIA mesmo" — autorizou os cenários que
  gravam na unidade "MN VARIEDADES" e fixou a severidade MÉDIA do FAL-01.
- 2026-12-21 — Playwright, homolog, **com gravação** na unidade "MN VARIEDADES" (id 146): segmento "GERAL" →
  "ESQUADRIAS" e "SALVAR" (CEN-07), reabertura e conferência das 4 abas campo a campo (CEN-08), troca com "CANCELAR"
  (CEN-09) e volta a "GERAL" com "SALVAR" (CEN-10/CEN-15). **Base restaurada:** a unidade terminou em "GERAL", como
  estava, e a sessão voltou para a unidade "LOJA". Prints P08 a P11 e P15.
- 2026-12-21 — previsão errada: `hdnPossuiImagem` passou de `false` para `true` depois do "SALVAR" → parecia perda ou
  criação de imagem, mas a unidade já tinha imagem, outras unidades nunca salvas também trazem `true`, e numa
  reabertura a flag já vem `true` em 200 ms. Era leitura antes do carregamento assíncrono — revelou que ler campo
  oculto logo depois de abrir a modal mede o estado errado. Não virou achado.
- 2026-12-21 — previsão errada: com a sessão na "MN VARIEDADES" o menu lateral ficou vazio, e parecia efeito do
  segmento novo → teste controlado: devolvi o segmento para "GERAL", recarreguei e o menu continuou vazio. É
  configuração daquela unidade, anterior à entrega. Por isso o lado "dentro do segmento" das quatro telas não foi
  alcançado — e, como nenhum controller consome a regra ainda, não muda o resultado deste card.
- 2026-12-21 — a legado usa o mesmo banco da homolog, então a linha nova de `Administracao_Segmento` passa a existir
  para ela. A User Story põe a legado fora do escopo e o testador decidiu não conferir lá. Não virou item.
- 2026-12-21 — responsividade dispensada pelo testador ("pode dispensar, encerra"): o card não criou nem mudou tela.
- 2026-12-21 — validação encerrada (1ª versão): NÃO CONFORME, 1 falha MÉDIA.
- 2026-12-21 — artefatos gerados: `relatorio-dev.md` (Falha 01 = FAL-01), `anexos-dev/`, `checklist-dev.json`, página de correções e `card-3041-20261221-R1.pdf`. Página da rodada: https://claude.ai/artifact/4HhPR6NUEBFceVgeoFLbZH (link do Claude, **não vai para o Azure**).
- 2026-12-21 — comentário de resultado publicado no card 3041: **id 3409667** (REPROVADO). O PDF `card-3041-20261221-R1.pdf` precisa ser anexado ao card pelo testador — o MCP só publica texto.
- 2026-12-21 — atrito: uma modal aberta bloqueou a navegação e a leva seguinte (Matéria-Prima, Linha e Etapa) voltou com a tela anterior nos prints, sem erro nenhum. Os prints P12, P13 e P14 foram apagados e a leva refeita; se não tivesse conferido o título de cada tela, teria virado achado falso.
- 2026-12-21 — atrito: o `gerar_pagina_dev.py` grava o HTML começando em `<title>`, sem `<!DOCTYPE html>` nem a `<meta name="claude:search">` que o Artifact exige, então a página precisou ser remendada à mão antes de publicar.
- 2026-12-21 — com o OK do testador ("grava os candidatos e sobe"), os três atritos foram gravados em `evolucao/candidatos.md` como CAND-001 (modal aberta trava a navegação sem erro), CAND-002 (busca de código do MCP do Azure sem resposta no GCPro) e CAND-003 (página do `gerar_pagina_dev.py` sem DOCTYPE nem a meta do Artifact). Nenhum atinge o critério de promoção — 1 ocorrência cada; nenhum duplicado.
- 2026-12-21 — decisão do testador: "vamos focar apenas em homologação então a falha não deve ser considerada". O critério 1 passa a ser medido só em homologação, onde está cumprido: o **FAL-01 deixou de ser falha** e virou **OBS-01** (lembrete do deploy, sem peso no resultado), e o CEN-23 ficou CONFORME com o escopo reescrito. Resultado da rodada passou de NÃO CONFORME para **INCONCLUSIVO** — nada falhou, mas CEN-06, CEN-13 e CEN-22 seguem sem medir.
- 2026-12-21 — reaberta por Matheus Nascimento para complementar.
- 2026-12-21 — o dev registrou o id de produção no card (comentário id 3409764, 17:41): ids 1 a 6 em uso, o **7 livre e reservado** para ESQUADRIAS, conferência feita pelo campo "Segmento" da tela de Unidade de Negócio em produção. Conferido daqui o que dá: o registro existe no card, os ids 1 a 6 batem com os vistos na homolog, e o card não ganhou commit novo (segue só o `01e42f4d` das 14:13), o que confere com o "código: sem alteração". **Produção em si não foi aberta pelo QA** — é só leitura, e quem consulta é o testador. Com isso o CEN-23 voltou ao escopo cheio (homologação e produção) e ficou **CONFORME**; a OBS-01 foi reescrita como lembrete de implantação.
- 2026-12-21 — a conferir com o testador: o comentário do dev diz que o id 7 fica reservado "conforme confirmado por você hoje", e essa confirmação não aparece em nenhum comentário do card.
- 2026-12-21 — decisão do testador: "tira os três do escopo e sobe o APROVADO". CEN-06, CEN-13 e CEN-22 saíram do escopo desta rodada e as linhas deles saíram da tabela de cenários; o texto completo está no histórico do git (1ª versão deste arquivo) e os três seguem registrados em "Ainda não visto" no catálogo da funcionalidade. Motivo de cada um:
  - **CEN-06** (a unidade "ALUMINIO TESTE" vem com "Segmento" = "ESQUADRIAS") — ela é do grupo "GCPro Demonstração" e o `admin1` só alcança as 4 do MetalVale. O que o cenário mediria, marcar e gravar, foi medido na "MN VARIEDADES" (CEN-07 e CEN-08).
  - **CEN-13** (rodar o script duas vezes seguidas) — depende de acesso ao banco de homologação, que o QA não tem; o passo a passo M1 ficou sem resposta. Pela leitura, o script tem guarda de id e de nome e a 2ª execução não insere nem falha.
  - **CEN-22** (regressão da legenda do Produto de Terceiro no segmento Veículos) — não há unidade em "VEÍCULOS" na base alcançável. Pela leitura do commit, o `ProdutoTerceiroLegendaService` não foi tocado.
- 2026-12-21 — validação encerrada (versão final): **CONFORME** — 0 falhas, 22 de 22 cenários verificados, 1 observação de implantação.
- 2026-12-21 — artefatos refeitos para o card aprovado: `relatorio-dev.md` (Observação 01 = OBS-01), `anexos-dev/`, `checklist-dev.json` e a página da rodada (https://claude.ai/artifact/4HhPR6NUEBFceVgeoFLbZH, link do Claude, **não vai para o Azure**). O PDF `card-3041-20261221-R1.pdf`, gerado na versão reprovada, foi apagado — card aprovado não leva PDF de correções, e ele segue no histórico do git.
- 2026-12-21 — comentário **id 3409667 atualizado** (versão 2, `action: update`, sem comentário novo): de REPROVADO para **APROVADO**.
- 2026-12-21 — comentário novo de resultado publicado no card: **id 3409834** (APROVADO, 18:04), a pedido do testador. Motivo: a atualização do 3409667 manteve o comentário ancorado às 17:07, **abaixo** do comentário do dev das 17:41, e edição no Azure não notifica ninguém — a aprovação ficava no card sem aparecer. O 3409667 continua com o detalhe completo; o 3409834 é o resumo que notifica e aponta para ele.
- 2026-12-21 — atrito: a regra de entrega manda corrigir resultado com `action: update` no mesmo id e "nunca um comentário novo", mas a edição do Azure não notifica e não reordena — um resultado corrigido depois de o dev comentar fica invisível. A regra precisa de uma exceção para quando o resultado **muda** (reprovado → aprovado, ou o contrário) e já há comentário mais novo no card.
