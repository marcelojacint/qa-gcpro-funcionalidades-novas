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
| Resultado | NÃO CONFORME |

## Resumo

**Resultado:** NÃO CONFORME — o segmento "ESQUADRIAS" entrou na homolog e a unidade grava e reabre nele, mas o
critério 1 do card pede o id levantado e registrado também para produção, e o próprio dev registrou que isso falta.

**Contagem:** 1 falha (ALTA: 0 · MÉDIA: 1 · BAIXA: 0) · 0 itens a confirmar pendentes · 22 de 25 cenários verificados

- FAL-01 (MÉDIA) — O id do segmento não foi levantado nem registrado para produção
- Não verificados: CEN-06 (a unidade "ALUMINIO TESTE" do dev é do grupo "GCPro Demonstração", fora do alcance do
  `admin1`), CEN-13 (rodar o script duas vezes depende do banco — passo a passo M1 sem resposta) e CEN-22 (nenhuma
  unidade no segmento "VEÍCULOS" na base alcançável)
- Responsividade: NÃO VERIFICADA — dispensada pelo testador: o card não criou nem mudou tela (crit. 3: "sem nenhuma
  alteração naquela tela"), só acrescentou um valor a uma lista que já existia

<!-- No encerramento: o resultado em uma frase (a entrega faz ou não o que o card pediu, no padrão das telas novas),
a linha de contagem exatamente como o conferir_relatorio.py imprime e uma
lista com:
- uma linha por falha, da mais grave para a mais leve: "- FAL-01 (ALTA) — título";
- uma linha por item a confirmar pendente: "- Pendente de decisão: CONF-01 — título";
- os PAD: "- Padrão do card 2078, cobrado neste card: PAD-01 — título";
- o que ficou sem verificar, com o motivo: "- Não verificados: CEN-07, CEN-09 (sem pedido faturado na base)";
- a correlação que ficou em aberto: "- Correlação com a legado não confirmada: <parte> (CEN-NN) — testada só pelo card";
- a correlação que mudou durante a validação: "- Triagem corrigida: <parte>, SEM CORRELAÇÃO → TROCA DE TELA (foi para a
  paridade, no qa-gcpro)";
- no reteste, as corrigidas: "- Corrigidas da rodada anterior: r1 FAL-02, r1 FAL-04";
- por último, a responsividade: "- Responsividade: <RESULTADO> — <contagem do conferir_responsividade.py>". -->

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

### FAL-01 — O id do segmento não foi levantado nem registrado para produção

- **Severidade:** MÉDIA
- **Cenário:** CEN-23
- **Fonte do esperado:** Card (crit. 1: "Id do segmento levantado com o DBA e registrado no card, para homologação **e produção**"), que vem da PV-01 da User Story #3040: "O id do segmento *Esquadrias* precisa ser escolhido e reservado antes do script, porque a chave de `Administracao_Segmento` **não é identity**: o valor vai explícito no insert. **[A confirmar com o DBA]** qual id está livre em produção e em homologação."
- **Onde:** card 3041 → comentário de entrega de 21/12/2026
- **Como reproduzir:** abrir o card 3041 no Azure DevOps → ler o critério de verificação 1 → ler o comentário de entrega de 21/12.
- **Esperado:** o card registra o id do segmento e a confirmação do DBA de que ele está livre **nos dois ambientes**, homologação e produção.
- **Homolog (observado):** o id 7 está levantado e aplicado só em homologação — na lista "Segmento" da tela de Unidade de Negócio, "ESQUADRIAS" tem valor 7. Para produção, o próprio comentário de entrega diz o contrário do critério: "**Falta em produção**, onde precisa rodar antes de o código subir. **Confirmar se o id 7 está livre lá**".
- **Outras ocorrências:** nenhuma — é um item de registro, e os outros dois que o card exige (crit. 8, contrato com a view, e crit. 9, chaveamento das quatro opções) estão registrados.
- **Para considerar corrigido:** o card traz, em comentário, a resposta do DBA dizendo qual id está livre em **produção**; se não for o 7, o card diz qual é, e o script e a constante `SegmentoUnidadeNegocio.Esquadrias` passam a usá-lo.
- **Atenção:** a constante do código fixa o 7 (`SegmentoUnidadeNegocio.Esquadrias = 7`) e o script fixa o 7 no `INSERT`. Se produção já usa o 7 para outro segmento, não basta mudar o script: a constante vai junto, e com ela as Tasks 3042 a 3045.
- **Agrava se:** o id 7 estiver ocupado em produção. O script foi escrito com guarda e para sozinho nesse caso — "O id 7 ou o nome ESQUADRIAS já está em uso em `Administracao_Segmento`. Nada foi incluído." —, o que evita o estrago mas trava a implantação. É o risco que a própria User Story nomeia: "Se o script não rodar no ambiente, a aba não aparece e o card parece não entregue."

| Esperado | Homolog |
|---|---|
| Critério 1 do card: "Id do segmento levantado com o DBA e registrado no card, para homologação **e produção**" | ![P10 homolog — a unidade "MN VARIEDADES" reaberta com "Segmento" = "ESQUADRIAS", o id 7 aplicado](prints/P10-homolog-reabrir-segmento-esquadrias.png) |

O desvio está no registro do card, não numa tela: em homologação o id 7 está aplicado e funcionando, como o print do
print acima mostra. O painel do achado, com os dois textos lado a lado, está em
`comparacoes/achado-01-id-producao.png`. O card não foi
capturado em print porque o Azure DevOps pede login da conta Microsoft no navegador do QA — os dois textos citados
acima estão literais.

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

<!-- Apague a frase abaixo ao registrar a primeira observação. -->
Nenhuma observação.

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
| CEN-06 | A unidade "ALUMINIO TESTE" (GCPro Demonstração) vem com "Segmento" = "ESQUADRIAS" | Card (comentário do dev 21/12) | o combo abre em "ESQUADRIAS" | a unidade não aparece para o usuário `admin1`: a tela lista 4 unidades, todas do grupo "MetalVale" ("METALVALE PRODUTOS PARA CALC LTDA", "L A MASO ME", "FERNANDA AOUDE MASO ME", "MN VARIEDADES"), "Total: 4 registro(s)", todas com "Segmento" = "GERAL". Falta um acesso ao grupo "GCPro Demonstração"; o testador decidiu não persegui-lo nesta rodada. O que este cenário mediria — marcar e gravar — foi medido na "MN VARIEDADES" (CEN-07 e CEN-08) | P01 + página | NÃO VERIFICADO |
| CEN-07 | Trocar o "Segmento" da "MN VARIEDADES" de "GERAL" para "ESQUADRIAS" e "SALVAR" (grava) | Card (crit. 4) | aviso de sucesso da tela nova | aviso verde "Atualizado com sucesso." (`data-tipo` `success`); `POST /Administracao/UnidadeNegocio/Atualizar` devolveu 200 e a modal fechou | P09 + página | CONFORME |
| CEN-08 | Reabrir a unidade pelo "Editar" e conferir campo a campo | Card (crit. 4: "ao reabrir, o segmento permanece") + Modelo (cadastro C10) | o segmento gravado no CEN-07 permanece | "Segmento" = "ESQUADRIAS" (valor 7). As quatro abas conferidas campo a campo contra o estado de antes: "Ativo", "Tipo Und. Negocio" ("FÁBRICA"), "Tipo Pessoa", "Nome", "Sigla", "CPF", "Data de Nascimento", e todo o endereço ("BRASIL", "58380-000", "RUA ALVARO MACHADO", "SN", "CENTRO", "Paraíba", "INGÁ", "2506806") iguais; a imagem da unidade continua lá e carrega (`/UnidadeNegocio/Imagem/146`, 179×45) — o reenvio do cadastro inteiro não perdeu nada | P10 + página | CONFORME |
| CEN-09 | Trocar o "Segmento" e sair sem salvar; reabrir | Modelo (cadastro C13) | o segmento de antes, nada gravado | escolhido "ESQUADRIAS", clicado "CANCELAR"; ao reabrir, "GERAL" — nada gravado | página | CONFORME |
| CEN-10 | Devolver a "MN VARIEDADES" ao "Segmento" de antes no fim (grava) | Modelo (parâmetro P10) | o "Segmento" volta a "GERAL", como estava antes do teste | "Atualizado com sucesso."; ao reabrir, "GERAL" (valor 1). A unidade da sessão também foi devolvida a "LOJA" — a base está como antes da rodada | P15 + página | CONFORME |
| CEN-11 | O que o "SALVAR" da tela de Unidade de Negócio envia | Modelo (navegador C18) | lido antes do clique; o relatório diz se a tela reenvia mais que o campo | **reenvia o cadastro inteiro** (`FormData` com Nome, NomeFantasia, Sigla, CpfCnpj, DataNascimento, IE, IM, Ativo, endereço completo, Cep, UF, IBGE, IdPais, IdSegmento, `Emails[]`, `Telefones[]` e imagem), mas tudo sai de campos que a própria modal mostra e carrega do registro — não há dado escondido como no C18 dos Parâmetros | leitura de `dist/js/areas/administracao.js` | CONFORME |

### Parte 3 — O script de implantação

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-12 | "ESQUADRIAS" aparece uma vez só na lista (o insert não duplicou) | Card (CT-03) | uma única ocorrência de "ESQUADRIAS" na lista | uma só | P02 + página | CONFORME |
| CEN-13 | Rodar `20261221_SegmentoEsquadrias.sql` duas vezes seguidas na homolog | Card (CT-03) | a segunda execução não insere nada e não falha | sem acesso ao banco de homologação — passo a passo M1, com o testador. Pela leitura do script no commit vinculado, ele tem guarda (`IF EXISTS … RAISERROR` para id ou nome já em uso; `IF NOT EXISTS … INSERT`), e uma 2ª execução não insere nem falha — falta rodar | leitura de `scripts/Modelagem/20261221_SegmentoEsquadrias.sql` | NÃO VERIFICADO |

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
| CEN-22 | Unidade do segmento Veículos: a legenda do Produto de Terceiro continua como está | Card (crit. 7: "Nenhum dos seis pontos do segmento Veículos foi alterado") | a legenda aparece como antes da entrega | nenhuma unidade do segmento "VEÍCULOS" na base alcançável: as 4 do grupo MetalVale estão em "GERAL". Pela leitura do commit, `ProdutoTerceiroLegendaService.cs` continua com a sua própria `private const int IdSegmentoVeiculos = 3` e o seu `SegmentoVeiculosAsync` — não foi refatorado, como o card manda | leitura do commit `01e42f4d` | NÃO VERIFICADO |

### Parte 7 — Os registros que o card exige

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-23 | Id do segmento registrado no card para homologação **e produção** (PV-01) | Card (crit. 1: "Id do segmento levantado com o DBA e registrado no card, para homologação e produção") | o card registra o id e que ele está livre nos dois ambientes | o card registra o id 7 e a aplicação em homologação, mas não a produção: "**Falta em produção**, onde precisa rodar antes de o código subir. Confirmar se o id 7 está livre lá" | comentário do dev 21/12 | FALHA (FAL-01) |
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
- 2026-12-21 — validação encerrada: **NÃO CONFORME** (1 falha MÉDIA, 22 de 25 cenários verificados).
- 2026-12-21 — artefatos gerados: `relatorio-dev.md` (Falha 01 = FAL-01), `anexos-dev/`, `checklist-dev.json`, página de correções e `card-3041-20261221-R1.pdf`. Página da rodada: https://claude.ai/artifact/4HhPR6NUEBFceVgeoFLbZH (link do Claude, **não vai para o Azure**).
- 2026-12-21 — comentário de resultado publicado no card 3041: **id 3409667** (REPROVADO). O PDF `card-3041-20261221-R1.pdf` precisa ser anexado ao card pelo testador — o MCP só publica texto.
- 2026-12-21 — atrito: uma modal aberta bloqueou a navegação e a leva seguinte (Matéria-Prima, Linha e Etapa) voltou com a tela anterior nos prints, sem erro nenhum. Os prints P12, P13 e P14 foram apagados e a leva refeita; se não tivesse conferido o título de cada tela, teria virado achado falso.
- 2026-12-21 — atrito: o `gerar_pagina_dev.py` grava o HTML começando em `<title>`, sem `<!DOCTYPE html>` nem a `<meta name="claude:search">` que o Artifact exige, então a página precisou ser remendada à mão antes de publicar.
- 2026-12-21 — com o OK do testador ("grava os candidatos e sobe"), os três atritos foram gravados em `evolucao/candidatos.md` como CAND-001 (modal aberta trava a navegação sem erro), CAND-002 (busca de código do MCP do Azure sem resposta no GCPro) e CAND-003 (página do `gerar_pagina_dev.py` sem DOCTYPE nem a meta do Artifact). Nenhum atinge o critério de promoção — 1 ocorrência cada; nenhum duplicado.
