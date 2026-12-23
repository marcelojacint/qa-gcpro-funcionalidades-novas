# Funcionalidade nova — card 2674 · aba IBS CBS IS na Configuracao de Impostos

| Campo | Valor |
|---|---|
| Card | 2674 |
| Funcionalidade | aba IBS CBS IS na Configuracao de Impostos |
| Tela | Faturamento > Parametros > Configuracoes de Impostos |
| Correlação com a legado | NOVA |
| Testador | Matheus Nascimento |
| Data | 2026-12-23 |
| Rodada | r1 |
| Homolog | http://homologlegado.gcpro.com.br/ (a entrega está na tela legada — ver OBS-01) |
| Status | ENCERRADA |
| Resultado | NÃO CONFORME |

## Resumo

**Resultado:** NÃO CONFORME — a aba "IBS / CBS / IS" foi entregue e funciona: cadastra, calcula, grava, relê e
exclui o regime da Reforma Tributária sem quebrar o que a tela já fazia, e a estrutura de banco cumpre a Task 1
inteira. Mas marcar "Tributa Imposto Seletivo (IS)" trava a configuração inteira, e dois campos do bloco de IS não
são o componente que o card pediu.

**Contagem:** 3 falhas (ALTA: 0 · MÉDIA: 2 · BAIXA: 1) · 0 itens a confirmar pendentes · 64 de 72 cenários verificados

- FAL-03 (MÉDIA) — marcar "Tributa Imposto Seletivo (IS)" trava a configuração: não dá mais para salvar
- FAL-02 (MÉDIA) — "Unidade tributável IS" é texto livre, e não a lista fechada de unidades
- FAL-01 (BAIXA) — "CST do IS" é um select, e não o campo com lupa que o card pede
- Aceitos pelo testador, sem virar falha: CONF-01 (a fórmula do diferimento do dev, não a do RF-08), CONF-02 (o
  CST 220 sem classificação), CONF-03 (a lista fechada de CSTs com redução, no lugar do "e afins"), CONF-05 (os
  avisos de obrigatório um por vez) e CONF-06 (desligar a reforma não apaga o registro) — todos
  *(Matheus Nascimento, 2026-12-23)*
- Observações ao dev: OBS-01 (a entrega está na legada; o porte para a .NET Core ficou combinado para depois) e
  OBS-02 (os ad rem nascem com casas decimais diferentes entre si)
- Não verificados: CEN-02 (a aba na tela .NET Core — fora do escopo desta rodada por decisão do testador);
  CEN-41 (bloco de IS gravado e relido — impedido pela FAL-03); CEN-46 (classificação de outro CST forjada na
  requisição — não se forja POST, por decisão do time); CEN-58 e CEN-59 (anti-IDOR — o `admin1` tem acesso às três
  unidades da base, e não há usuário restrito); CEN-63 e CEN-70 (reexecução dos scripts de carga e de migração —
  executam script no banco, e o OK não foi pedido nesta rodada); CEN-72 (NF-e transmitida à SEFAZ — integração
  externa real)
- Responsividade: NÃO VERIFICADA — tela legada. Aplicado o precedente do card 2955 r1, do mesmo testador e da
  mesma tela: "card de correção na própria legado se valida aqui, como NOVA, com o card como único oráculo, sem
  padrões de tela nova e sem `qa-responsividade`" *(Matheus Nascimento, 2026-12-22)*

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

### FAL-02 — "Unidade tributável IS" é texto livre, e não a lista fechada de unidades

- **Severidade:** MÉDIA
- **Cenário:** CEN-34
- **Fonte do esperado:** Card (RF-22: "**Unidade tributável** — select com `UN`, `KG`, `L`, `M³` e `MWh`")
- **Onde:** tela legada → aba "IBS / CBS / IS" → bloco "IMPOSTO SELETIVO (IS)" → campo "Unidade tributável IS"
  (evidência P02)
- **Como reproduzir:** Faturamento > Parâmetros > Configuração de Impostos → "NOVO" → marcar "Nova Reforma
  Tributária" → aba "IBS / CBS / IS" → marcar "Tributa Imposto Seletivo (IS)" → clicar no campo "Unidade
  tributável IS"
- **Esperado:** um `<select>` fechado com as cinco unidades do card — `UN`, `KG`, `L`, `M³` e `MWh`
- **Homolog (observado):** é `<input type="text" maxlength="6">` com o placeholder "Ex.: LT, KG" — aceita qualquer
  coisa que caiba em 6 caracteres. Digitei "KG" e o campo guardou; nada impede "XX" ou "quilo".
- **Por que importa:** a unidade tributável vai para o XML da NF-e no grupo do Imposto Seletivo, num campo de
  domínio fechado da SEFAZ. Texto livre deixa gravar unidade que a validação da nota vai rejeitar — e o erro só
  aparece na hora de transmitir, longe de onde o dado foi digitado. O próprio placeholder sugere "LT", que não é
  uma das cinco do card.
- **Outras ocorrências:** varri os campos de unidade da aba inteira. São três, e os três são iguais —
  `#unidadeTributavelIBS`, `#unidadeTributavelCBS` e `#unidadeTributavelIS`: `<input type="text" maxlength="6">`
  com o mesmo placeholder "Ex.: LT, KG". O RF-22 escreve o select só para o bloco de IS, então a falha é a do IS;
  os de IBS e CBS ficam registrados aqui porque o ajuste é o mesmo e vale fazer de uma vez (o domínio da SEFAZ é
  o mesmo para os três).
- **Para considerar corrigido:** trocar o campo do IS por `<select>` com `UN`, `KG`, `L`, `M³` e `MWh` — de
  preferência os três, pelo motivo acima — e converter o que já estiver gravado.

| Esperado | Homolog |
|---|---|
| Card, RF-22: "**Unidade tributável** — select com `UN`, `KG`, `L`, `M³` e `MWh`" | ![P02 homolog — a "Unidade tributável IS" é campo de texto livre com placeholder "Ex.: LT, KG"](prints/P02-homolog-legado-bloco-imposto-seletivo.png) |

### FAL-03 — marcar "Tributa Imposto Seletivo (IS)" trava a configuração: não dá mais para salvar

- **Severidade:** MÉDIA
- **Cenário:** CEN-35
- **Fonte do esperado:** Card (RF-20, que permite marcar o checkbox a qualquer momento, e RF-21, que torna o
  "CST do IS" obrigatório quando o bloco está ativo) + Modelo (cadastro: a tela não pode deixar o usuário num
  estado de que ele não consegue sair salvando)
- **Onde:** tela legada → "Configurações de Impostos" → "Editar" → aba "IBS / CBS / IS" → bloco "IMPOSTO SELETIVO
  (IS)" (evidência P10)
- **Como reproduzir:** Faturamento > Parâmetros > Configuração de Impostos → "BUSCAR" → "Editar" numa configuração
  com "Nova Reforma Tributária" marcada → aba "IBS / CBS / IS" → marcar "Tributa Imposto Seletivo (IS)" →
  "Salvar"
- **Esperado:** ou o salvamento passa (o CST do IS fica pendente até a SEFAZ publicar a tabela), ou o checkbox não
  pode ser marcado enquanto não houver CST do IS para escolher. O que não pode é a tela exigir um campo que ela
  mesma não deixa preencher.
- **Homolog (observado):** ao marcar o checkbox, o "CST do IS" ganha o asterisco de obrigatório, mas continua
  `disabled` e com a única opção "Nenhum CST do IS cadastrado (tabela oficial ainda não publicada)". O "Salvar"
  então responde com o toastr vermelho **"O preenchimento do campo "CST do IS" é obrigatório."** e **nada é
  gravado** — nem as alterações das outras abas. Repeti o salvamento três vezes, com o mesmo resultado.
- **O que o usuário perde:** quem marcar o checkbox (por engano ou para se adiantar a 2027) fica sem conseguir
  salvar **nenhuma** alteração daquela configuração — nem no ICMS, nem no IPI, nem no IBS/CBS. A única saída é
  perceber sozinho que precisa desmarcar "Tributa Imposto Seletivo (IS)"; a mensagem não diz isso. Se a pessoa
  fechar a tela para "tentar de novo", perde o que digitou (o aviso "As informações serão perdidas" aparece).
- **Outras ocorrências:** o mesmo vale no cadastro novo ("NOVO"), não só na edição — o bloco é o mesmo.
- **Consequência para a cobertura:** com isso, **não há como gravar nenhum valor de IS** nesta entrega, e o CEN-41
  (persistência do bloco de IS) fica impossível de verificar enquanto a trava existir.
- **Para considerar corrigido:** com a tabela de CST do IS ainda vazia, marcar "Tributa Imposto Seletivo (IS)",
  preencher "Alíquota IS", "Ad rem IS" e "Unidade tributável IS" e salvar sem erro — ou, se a regra for mesmo
  exigir o CST, impedir que o checkbox seja marcado, explicando por quê.

| Esperado | Homolog |
|---|---|
| Card, RF-21: o "CST do IS" é "obrigatório quando o bloco está ativo" — e o bloco só deveria poder ser ativado quando houver CST para escolher | ![P10 homolog — o toastr exige o "CST do IS", mas o campo está desabilitado e vazio](prints/P10-homolog-legado-is-cst-obrigatorio-mas-desabilitado.png) |


### FAL-01 — "CST do IS" é um select, e não o campo com lupa que o card pede

- **Severidade:** BAIXA
- **Cenário:** CEN-32
- **Fonte do esperado:** Card (RF-21: "**CST do IS** — campo com lupa, obrigatório quando o bloco está ativo")
- **Onde:** tela legada → "Configurações de Impostos" → "NOVO" → aba "IBS / CBS / IS" → bloco "IMPOSTO SELETIVO
  (IS)" → campo "CST do IS" (evidência P02)
- **Como reproduzir:** Faturamento > Parâmetros > Configuração de Impostos → "NOVO" → marcar "Nova Reforma
  Tributária" → aba "IBS / CBS / IS" → marcar "Tributa Imposto Seletivo (IS)" → olhar o campo "CST do IS"
- **Esperado:** campo de texto com o botão de lupa ao lado, que abre o modal "Resultado da Pesquisa" — o mesmo
  componente do "CST" do IBS/CBS e do crédito presumido, que estão na mesma aba
- **Homolog (observado):** é um `<select>` comum (`#cstIS`), sem lupa e sem modal, com uma única opção:
  "Nenhum CST do IS cadastrado (tabela oficial ainda não publicada)".
- **Outras ocorrências:** nenhuma — os outros três campos de busca da aba ("CST" do IBS/CBS e as duas lupas de
  crédito presumido) usam o componente com lupa, como o card pede.
- **Atenuante:** a tabela `Administracao_CST_IS` está vazia, porque a SEFAZ não publicou os códigos (o próprio dev
  registrou isso na Task 2), então hoje nem o select nem a lupa teriam o que listar, e a mensagem é clara.
- **Para considerar corrigido:** trocar o `<select>` por campo com lupa, como o "CST" do IBS/CBS, mantendo a
  mensagem de lista vazia enquanto a tabela oficial não sair.

| Esperado | Homolog |
|---|---|
| Card, RF-21: "**CST do IS** — campo com lupa, obrigatório quando o bloco está ativo" | ![P02 homolog — o "CST do IS" é um select com a mensagem de tabela não publicada](prints/P02-homolog-legado-bloco-imposto-seletivo.png) |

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

### CONF-01 — a fórmula da alíquota efetiva: o card subtrai o diferimento, a entrega multiplica

- **Cenário:** CEN-17
- **Onde:** tela legada → aba "IBS / CBS / IS" → campo "Alíquota efetiva" de cada linha (IBS Estadual, IBS
  Municipal, CBS)
- **Esperado:** o RF-08, lido ao pé da letra, diz `alíquota efetiva = alíquota × (1 − %redução) − %diferimento`
- **Homolog:** com o CST 515, alíquota "10,00", redução "0,00" e diferimento "50,00", a tela exibe **"5,0000%"**.
  Isso é `10 × (1 − 0,50) = 5` — a fórmula que o dev declarou no comentário de 26/11, `× (1 − %dif)`. A do card
  daria `10 − 50 = −40,00`.
- **Por que pode ser intencional:** alíquota negativa não existe; a fórmula do card produziria −40% sempre que o
  diferimento passasse da alíquota, que é o caso comum (diferimento de 50% sobre alíquota de 10%). A conta do dev
  é a que a LC 214/2025 descreve: o diferimento adia parte do tributo, proporcionalmente.
- **Pergunta:** confirma que a fórmula correta é a do dev — `alíquota × (1 − %redução) × (1 − %diferimento)` — e
  que o texto do RF-08 no card é que precisa ser corrigido?
- **Recomendação:** aceitar a entrega e corrigir o card. O risco de aceitar é zero para o usuário; o de "corrigir"
  para a fórmula do card é gravar alíquota negativa.
- **Quem decidiu:** Matheus Nascimento, 2026-12-23
- **Decisão:** ACEITO — só este card

### CONF-02 — CST 220 não tem nenhuma classificação tributária, e por isso não dá para usá-lo

- **Cenário:** CEN-13
- **Onde:** tela legada → aba "IBS / CBS / IS" → "CST" = "220 - Alíquota fixa" → campo "Classificação Tributária"
  (evidência P05)
- **Esperado:** o card não diz o que fazer quando um CST não tem `cClassTrib`; a Task 4 só pede "lista vazia, sem
  erro"
- **Homolog:** a lista fica vazia, o select desabilitado e aparece o toastr vermelho "Nenhuma Classificação
  Tributária encontrada para o CST informado (IBS)." — exatamente o que a Task 4 pede. Só que a Classificação é
  obrigatória (RF-05), então o CST 220 fica impossível de cadastrar: quem escolhe o 220 não consegue salvar.
- **Por que pode ser intencional:** o dev registrou na Task 2 que removeu os códigos 220001 a 220003 da carga por
  estarem "sem vigência" na NT 2025.002 v1.71. Se a SEFAZ não publicou classificação vigente para o 220, não
  haver como cadastrar é o comportamento certo.
- **Pergunta:** o CST 220 deve mesmo ficar sem classificação (e portanto inutilizável) até a SEFAZ publicar, ou o
  fiscal espera poder cadastrá-lo já?
- **Banco (M1.4 e M1.7, 2026-12-23):** há **um** CST sem nenhuma classificação tributária em toda a carga, e é o
  **Id 6, CST "220 — Alíquota fixa"** — exatamente o que a tela mostrou. Nenhum outro CST dos 18 está nessa
  situação, e nenhum `cClassTrib` ficou sem CST. O buraco é só do 220, e é o que o dev descreveu na Task 2.
- **Aguardando:** o fiscal, ou quem respondeu as regras da reforma no card
- **Recomendação:** aceitar como está. A mensagem é clara e o bloqueio protege contra gravar classificação
  inválida.
- **Quem decidiu:** Matheus Nascimento, 2026-12-23
- **Decisão:** ACEITO — só este card

### CONF-03 — a lista de CSTs que admitem redução é fechada; o card escreveu "e afins"

- **Cenário:** CEN-19, CEN-20
- **Onde:** tela legada → aba "IBS / CBS / IS" → campos "Alíquota de redução" e "Diferimento"
- **Esperado:** o RF-10 diz "habilitar a redução nos CSTs **200, 222, 510, 515 e afins**" — "e afins" não é lista
- **Homolog:** varri os 18 CSTs, um a um. A **redução** habilita em exatamente três: 200, 222 e 515. O
  **diferimento** habilita em exatamente dois: 510 e 515. Nos outros, os campos ficam travados. Em particular, o
  CST **011 "Tributação com alíquotas uniformes reduzidas"** — que pelo nome é uma redução — **não** habilita o
  campo.
- **Por que pode ser intencional:** no 011 a alíquota reduzida já é a própria alíquota informada, sem percentual
  de redução por cima; e o 510, que o RF-10 cita na lista da redução, é de diferimento, não de redução — o card
  pode ter misturado os dois campos na mesma frase.
- **Pergunta:** a lista fechada (redução em 200/222/515, diferimento em 510/515) está certa do ponto de vista
  fiscal, ou falta algum CST — em especial o 011?
- **Aguardando:** o fiscal
- **Recomendação:** aceitar e trocar o "e afins" do card pela lista fechada, depois do aval do fiscal.
- **Quem decidiu:** Matheus Nascimento, 2026-12-23
- **Decisão:** ACEITO — só este card

### CONF-06 — o que acontece no banco ao desligar a reforma e o IS

- **Cenário:** CEN-47, CEN-48
- **Onde:** tela legada → "Editar" de uma configuração com reforma → desmarcar "Nova Reforma Tributária" (ou
  "Tributa Imposto Seletivo (IS)") → "Salvar"
- **Esperado:** o card manda, na RF-15 e no CT-05, "remover o registro da tabela de reforma e gravar
  `ReformaTributaria = 0`"; e na RF-24, "limpar os campos de IS do registro gravado"
- **Homolog:** pela tela, os dois caminhos funcionam — a aba some na hora e o "Salvar" responde "Configuração de
  Imposto editada com sucesso!". O que a tela **não mostra** é o que sobrou no banco: se a linha da tabela de
  reforma foi removida mesmo, ou só ficou com a flag em 0, e se os campos de IS foram zerados ou continuam com o
  valor antigo.
- **O que a tela já mostrou:** a flag muda, sim — depois de desmarcar e salvar, a linha do grid voltou a expandir
  com "ICMS \| IPI \| PIS \| COFINS". Mas o **registro não é removido**: ao remarcar o checkbox (CEN-49), o CST
  620, a classificação 620001, as alíquotas 1,23 e 7,89, o ad rem 1234,5678 e a unidade "KG" voltaram todos
  preenchidos. Se a linha tivesse sido apagada, não haveria de onde trazê-los.
- **A contradição está no próprio card:** a RF-15 e o CT-05 mandam "remover o registro da tabela de reforma",
  enquanto o comentário do dev de 26/11 descreve o oposto como proposital — "quem marca de novo não perde o que já
  tinha cadastrado". As duas coisas não podem valer ao mesmo tempo, e por isso isto é pergunta, não falha.
- **Pergunta:** o registro deve mesmo ser apagado ao desmarcar (e a pessoa redigitar tudo se voltar atrás), ou
  manter os dados é o comportamento desejado e o texto da RF-15 é que precisa mudar? E, na mesma linha, os campos
  de IS devem ser zerados no banco (RF-24)?
- **Banco (M3 e M4, 2026-12-23):** a tabela de reforma tem **uma linha viva** em toda a base — Id 3, configuração
  **309**, CFOP 5101, unidade FRANPLUS, CST 000 / classificação 000001, IBS estadual 0,10 e CBS 0,90, com
  `TributaIS = 0` e todos os campos de IS em `NULL`. O M4.2 acha **0** configurações com flag 0 e linha de reforma,
  e o M4.4 não acha órfã nenhuma. Isso **não** desmente a tela: a linha que esteve com flag 0 era a do registro de
  teste, excluída no CEN-54. A prova de que desligar não apaga continua sendo o CEN-49, onde o registro foi
  **reaberto** (leitura do banco, não do formulário) e trouxe tudo de volta.
- **O que o banco não decide:** a parte do IS (RF-24). O M4.3 voltou vazio, mas a única linha da base nunca teve IS
  gravado — e, enquanto a FAL-03 existir, não há como gravar IS para depois conferir se foi limpo. Este pedaço só
  se mede no reteste, depois da correção.
- **Recomendação:** manter o que foi entregue e corrigir a RF-15. Apagar o registro faria qualquer desmarcar
  acidental custar o recadastro inteiro da aba; manter não causa dano, porque a flag em 0 já tira a configuração
  do regime — e o M1.5 mostra que as duas informações não se contradizem na base.
- **Aguardando:** a decisão do testador (o banco já foi consultado)
- **Quem decidiu:** Matheus Nascimento, 2026-12-23
- **Decisão:** ACEITO — só este card

### CONF-05 — os avisos de obrigatório vêm um por vez, não todos juntos

- **Cenário:** CEN-44
- **Onde:** tela legada → aba "IBS / CBS / IS" → botão "Salvar"
- **Esperado:** o dev declarou no comentário de 26/11 (task 2677) que o validador "devolve todas as mensagens de
  uma vez". O card não pede isso em nenhum critério.
- **Homolog:** com o CST e a Classificação os dois em branco, o "Salvar" mostrou só "Informe o CST do IBS/CBS.".
  Preenchido o CST, o "Salvar" seguinte mostrou "Selecione a Classificação Tributária do IBS/CBS.". Ou seja: o
  usuário descobre um problema de cada vez, e precisa de um clique por campo que falta.
- **Por que pode ser intencional:** quem barra é o validador **do cliente**, que para na primeira pendência; o
  validador do servidor, que o dev descreveu, nunca chega a ser exercido por esse caminho, porque o cliente não
  deixa a requisição sair. As duas coisas podem estar certas ao mesmo tempo.
- **Pergunta:** a tela deve juntar as pendências num aviso só, como o dev descreveu para o servidor, ou mostrar
  uma por vez é o padrão aceito nesta tela? (A mesma tela já se comporta assim nos obrigatórios antigos, que
  aparecem todos marcados em vermelho de uma vez — ali o comportamento é diferente do da aba nova.)
- **Recomendação:** sem fonte no card, não é falha. Vale uma linha para o dev, porque na mesma tela os
  obrigatórios antigos marcam os quatro campos de uma vez e os novos avisam um por vez — duas experiências
  diferentes no mesmo "Salvar".
- **Quem decidiu:** Matheus Nascimento, 2026-12-23
- **Decisão:** ACEITO — só este card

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

### OBS-01 — a entrega está na tela legada; a tela .NET Core segue sem a aba (porte combinado para depois)

- **Onde:** homolog do sistema novo (`https://homolog.gcpro.com.br/Faturamento/ConfiguracaoImposto`) → "+ NOVO" →
  modal "NOVA CONFIGURAÇÃO DE IMPOSTO" (evidência P01)
- **Como reproduzir:** Faturamento > Parâmetros > "Configuração de Impostos" → "+ NOVO" → olhar as abas do modal e
  a linha de checkboxes da aba "INFORMAÇÕES GERAIS"
- **Observado:** o modal abre com **três** abas — "INFORMAÇÕES GERAIS", "ICMS" e "IPI / PIS / COFINS" — e só os
  checkboxes "Ativo" e "Gerar Financeiro". A palavra "Reforma" **não aparece nenhuma vez** no HTML (0 ocorrências),
  e não há aba oculta. É o estado que o próprio card descreve como anterior à entrega: "Tela .NET Core (a que está
  em produção) — ❌ **A aba não existe** — 3 abas, e o service grava `ReformaTributaria = false` fixo".
- **Por que não é falha nesta rodada:** decisão do testador em 2026-12-23 — "Foque testar na versão do legado. Só
  legado. Depois que finalizarmos todos os testes e ajustes vamos pra versão nova". O escopo desta rodada é a tela
  legada; o porte para a .NET Core é etapa seguinte, depois dos ajustes. Por isso o CEN-02 ficou **FORA DO
  ESCOPO** e este registro não pesa no resultado.
- **O que o dev declarou:** a entrega foi feita na legada de propósito — "A aba está no legado, e não no .NET Core
  (ver a US)" (task 2679), "A gravação é feita no legado, por SP, e não por EF Core no .NET Core (ver a US)"
  (2677), "Os lookups ficaram nas SPs e no controller do legado" (2678).
- **Para a rodada do porte:** nada do que foi feito se perde — as SPs, a carga das tabelas oficiais e a migração
  servem às duas telas, porque o banco é o mesmo. O que falta é o `_Form.cshtml`, o `_Grid.cshtml` e o
  `configuracaoImposto.ts` do `GCPro.Web.Mvc/Areas/Faturamento`, mais a flag `ReformaTributaria` no
  `ConfiguracaoImpostoService` (linha 102, hoje `false` fixo), que a Task 3 previa. As três falhas desta rodada
  (FAL-01, FAL-02 e FAL-03) devem ser corrigidas **antes** do porte, para não serem copiadas para a tela nova.
- **Sugestão ao dev:** ao portar, reaproveitar as SPs e a carga já feitas e trazer só a camada de tela
  (`_Form.cshtml`, `_Grid.cshtml` e `configuracaoImposto.ts` do `GCPro.Web.Mvc/Areas/Faturamento`), além de tirar o
  `ReformaTributaria = false` fixo da linha 102 do `ConfiguracaoImpostoService` — e já nascer com as três falhas
  desta rodada corrigidas.

| Homolog |
|---|
| ![P01 homolog — a tela .NET Core abre com 3 abas e sem o checkbox da reforma](prints/P01-homolog-netcore-3-abas-sem-reforma.png) |

### OBS-02 — os campos de ad rem nascem com casas decimais diferentes entre si

- **Onde:** tela legada → aba "IBS / CBS / IS" → blocos monofásicos do IBS e do CBS
- **Como reproduzir:** abrir uma configuração com reforma → aba "IBS / CBS / IS" → CST 620 → "Tipo de operação
  monofásica" = "Monofásico padrão" → olhar o valor inicial dos campos "Ad rem" do IBS e do CBS
- **Observado:** todos os campos de ad rem usam a mesma classe (`rt-adrem`) e o mesmo `maxlength` (16), mas o
  valor inicial difere: `adRemPadraoIBS`, `adRemIBSReten` e `adRemIBSRest` nascem **"0,00"** (duas casas), enquanto
  `adRemPadraoCBS`, `adRemCBSReten`, `adRemCBSRest` e `adRemIS` nascem **"0,0000"** (quatro). Ao digitar, todos
  passam a mostrar quatro casas e aceitam valor acima de 100 — não há perda de precisão, é só o valor de partida
  que está desalinhado.
- **Sugestão ao dev:** padronizar o valor inicial dos sete campos em "0,0000", para a coluna não ficar com dois
  formatos na mesma tela e para não dar a impressão de que o ad rem do IBS guarda só duas casas.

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
| CEN-01 | O bloco "Imposto Seletivo" e o checkbox "Tributa Imposto Seletivo (IS)" existem na aba "IBS / CBS / IS" | Card (RF-20) + comentário do dev 26/11 | o checkbox e o bloco aparecem na aba — na legado o painel de IS era "só um rótulo, sem campo nenhum atrás" | o bloco "IMPOSTO SELETIVO (IS)" existe, com o checkbox "Tributa Imposto Seletivo (IS)" e o aviso de 2027 — a entrega chegou ao ambiente, na tela legada | P02 | CONFORME |
| CEN-02 | Onde a entrega está: a aba "IBS / CBS / IS" na tela do **sistema novo** (`https://homolog.gcpro.com.br/`) | **Fora do escopo** desta rodada, por decisão do testador em 2026-12-23 | — | 3 abas ("INFORMAÇÕES GERAIS", "ICMS", "IPI / PIS / COFINS"), sem o checkbox "Nova Reforma Tributária"; "Reforma" não aparece no HTML. Medido e registrado em OBS-01, para a rodada do porte | P01 + página | NÃO VERIFICADO |

### Checkbox "Nova Reforma Tributária" e a aba (RF-01, RF-02, RF-03)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-03 | "+ NOVO": o checkbox "Nova Reforma Tributária" na aba "INFORMAÇÕES GERAIS", desmarcado | Card (RF-01) | o checkbox aparece ao lado de "Ativo" e "Gerar Financeiro", desmarcado | o checkbox existe (`#novaReformaTributaria`, iCheck) e nasce desmarcado | P03 + página | CONFORME |
| CEN-04 | Marcar "Nova Reforma Tributária" exibe a aba "IBS / CBS / IS"; desmarcar oculta | Card (CA-01, RF-02) | marcada, a aba aparece; desmarcada, some | marcando, o `#li-ibscbs` passou de `display: none` para `block` e a aba apareceu; desmarcando, voltou a sumir | P03 + página | CONFORME |
| CEN-05 | As abas "ICMS" e "IPI / PIS / COFINS" continuam acessíveis com a reforma marcada **e** desmarcada | Card (CA-02, RF-02) | as quatro abas visíveis e clicáveis nos dois estados | as duas seguem visíveis e clicáveis nos dois estados; com a reforma marcada, as quatro convivem | P03 | CONFORME |
| CEN-06 | Topo da aba: CFOP, natureza da operação e unidade de negócio, somente leitura | Card (RF-03) | os três exibidos e não editáveis | "CFOP", "Natureza da Operação" e "Unidade de Negócio" no topo, os três `readonly`; a unidade veio preenchida com "LOJA" | P03 + página | CONFORME |

### Enquadramento: CST e cascata do cClassTrib (RF-04, RF-05, RF-06)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-07 | A lupa do "CST": modal de pesquisa com Código, Descrição e filtro de texto | Card (RF-04) | o modal abre com as duas colunas e um campo de filtro que reduz a lista | modal "Resultado da Pesquisa" com as colunas "CST", "Descrição" e "Selecionar", e campo de filtro: digitar "Isenção" reduziu para "Mostrando 1 a 1 de 1 linhas (filtered from 18 total entries)" — o CST 400 | P04 | CONFORME |
| CEN-08 | O modal do CST lista os **18** CSTs oficiais | Card (RF-18) + dev 24/11 | 18 códigos | "Mostrando 1 a 5 de 18 linhas", em 4 páginas; os 18 lidos página a página: 000, 010, 011, 200, 220, 221, 222, 400, 410, 510, 515, 550, 620, 800, 810, 811, 820, 830 | P04 + página | CONFORME |
| CEN-09 | A descrição do CST escolhido aparece junto ao campo | Card (RF-04) | ex.: "000 - Tributação integral" com a descrição ao lado | escolhido o 000, o campo passou a exibir "000 - Tributação integral" — código e descrição no próprio campo | P05 + página | CONFORME |
| CEN-10 | "Classificação Tributária" nasce desabilitada com o texto "Selecione o CST antes" | Card (RF-05) | campo desabilitado, com esse texto literal | o select nasce `disabled` com o texto literal "Selecione o CST antes" | P03 + página | CONFORME |
| CEN-11 | CST 000 escolhido: a Classificação lista **apenas** os `cClassTrib` do 000 | Card (CA-03, RF-05, RN-02) | só códigos que começam por "000" | CST 000 → 6 códigos, de "000001 - Situações tributadas integralmente pelo IBS e CBS." a "000006"; CST 200 → 56 códigos, todos "200xxx"; CST 810 → só "810001". Nenhum código de outro CST na lista | página | CONFORME |
| CEN-12 | Trocar o CST de 000 para 200 limpa a Classificação já escolhida | Card (CA-03, RF-06) | o campo volta a vazio e passa a listar os do 200 | com "000001" escolhido, trocar para o CST 200 devolveu o campo a "Nenhuma..." e trocou a lista pelos 56 códigos do 200 | página | CONFORME |
| CEN-13 | CST sem `cClassTrib` cadastrado: lista vazia, sem erro | Card (Task 4, crit. de verificação) | lista vazia e a tela segue utilizável | CST 220 "Alíquota fixa": a lista fica sem nenhuma opção e o select desabilitado, **sem erro**, e a tela avisa em toastr vermelho "Nenhuma Classificação Tributária encontrada para o CST informado (IBS)." — ver CONF-02 para o efeito prático | P05 | CONFORME |

### Bloco IBS e CBS: alíquotas e alíquota efetiva (RF-07, RF-08, RF-09)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-14 | Três linhas "IBS Estadual", "IBS Municipal" e "CBS" × colunas "Alíquota", "% Redução", "% Diferimento" e "Alíquota efetiva" | Card (RF-07) | as três linhas e as quatro colunas | as três existem, como painéis: IBS > "ESTADUAL", IBS > "MUNICIPAL" e o bloco "CBS", cada um com "Alíquota", "Alíquota de redução", "Diferimento" e "Alíquota efetiva" — 12 campos. Painéis recolhíveis no lugar de uma tabela: layout é livre | P05 | CONFORME |
| CEN-15 | A "Alíquota" é **digitável** nas três linhas | Card (CA-13, RF-07) | campo editável, não bloqueado (o protótipo mostrava bloqueado — "isso não vale") | "Alíquota estadual" aceitou "0,10" digitado tecla por tecla; a de CBS aceitou "10,00"; nenhuma é bloqueada | P05 + página | CONFORME |
| CEN-16 | CA-04: alíquota 0,10 com 50% de redução no IBS Estadual | Card (CA-04, RF-08) | "Alíquota efetiva" exibe 0,05 em tempo real | alíquota "0,10" e redução "50,00" → "Alíquota efetiva" exibiu "0,0500%" assim que saí do campo | página | CONFORME |
| CEN-17 | Fórmula com diferimento: alíquota 10,00, redução 0, diferimento 50 | Card (RF-08) × dev 26/11 | 5,00 — a fórmula que o dev declarou, `× (1 − %dif)` (hipótese); o RF-08 literal, `− %dif`, daria −40,00, resultado impossível para uma alíquota | com o CST 515, alíquota "10,00", redução "0,00" e diferimento "50,00" → "Alíquota efetiva" = "5,0000%". Confirma a fórmula do dev, não a do card | página | ACEITO (CONF-01) |
| CEN-18 | "Carga efetiva total" abaixo da tabela | Card (RF-09) | a soma das três alíquotas efetivas, recalculada ao digitar | "Carga efetiva total (IBS + CBS)" acompanhou cada mudança: "0,1000%" só com a alíquota, "0,0500%" com a redução, "5,0000%" no caso do CEN-17 e "0,0000%" nos CSTs de desoneração | P05 + página | CONFORME |

### Habilitação condicional por CST (RF-10, RF-11, RF-13)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-19 | CSTs que admitem redução — 200, 222 e 515 — habilitam "% Redução" | Card (RF-10) + dev 26/11 | nos três, o campo fica editável | redução habilitada exatamente em 200, 222 e 515, e travada nos outros 15 — varredura dos 18 CSTs. Sobre o "e afins" do RF-10, ver CONF-03 | página | CONFORME |
| CEN-20 | CSTs que admitem diferimento — 510 e 515 — habilitam "% Diferimento" | Card (RF-10) + dev 26/11 | nos dois, o campo fica editável | diferimento habilitado exatamente em 510 e 515, e travado nos outros 16 — varredura dos 18 CSTs | página | CONFORME |
| CEN-21 | CST 000: "% Redução" e "% Diferimento" desabilitados | Card (RF-10) | os dois travados | com o CST 000, "Alíquota de redução" e "Diferimento" ficam `disabled` no IBS Estadual e no CBS; a alíquota segue editável | página | CONFORME |
| CEN-22 | CST 400 (isenção): zera e desabilita **todos** os percentuais; a carga total vai a zero | Card (CA-05, CT-03, RF-11) | percentuais zerados e travados, "carga efetiva total" em "0,00%" | ao trocar para o 400, o "10,00" que estava digitado na alíquota virou "0,00"; alíquota, redução e diferimento ficaram `disabled`; "Carga efetiva total" foi a "0,0000%" | página | CONFORME |
| CEN-23 | Varredura da desoneração: CSTs 410, 550 e 830 se comportam como o 400 | Card (RF-11) | os três zeram e travam os percentuais | 410 ("Imunidade e não incidência"), 550 ("Suspensão") e 830 ("Exclusão de base de cálculo") fazem o mesmo que o 400: zeram e travam tudo, carga "0,0000%" | página | CONFORME |
| CEN-24 | Monofasia habilitada **somente** no CST 620 — alternar 000 ↔ 620 | Card (CA-06, CT-04, RF-13, RN-06) | o bloco só habilita no 620 e volta a travar no 000 | "Tipo de operação monofásica" ficou `disabled` nos 17 outros CSTs e habilitado só no 620, no IBS e no CBS; voltando a outro CST, trava de novo | página | CONFORME |
| CEN-25 | "Tipo de operação monofásica": as opções Padrão, Retenção, Restituição e Diferimento | Card (RF-13) | as quatro na lista | "Selecione...", "Monofásico padrão", "Retenção monofásica", "Restituição monofásica" e "Diferimento monofásico" — as quatro do card, iguais no IBS e no CBS | página | CONFORME |

### Crédito Presumido (RF-12)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-26 | Bloco "Crédito Presumido": código com lupa e "% do crédito" | Card (RF-12) | os dois campos, por aplicação | painel "PRESUMIDO" dentro do bloco IBS e outro dentro do CBS, cada um com o código (campo com lupa) e o percentual | página | CONFORME |
| CEN-27 | A lupa do crédito presumido lista os códigos de `Administracao_CreditoPresumido_IBSCBS` | Card (RF-12) + dev 26/11 | a lista abre com os códigos aplicáveis ao tributo da lupa | a lupa **do IBS** abre com "Mostrando 1 a 5 de **10** linhas": os códigos 1, 2, 3, 4, 7, 8, 10, 11, 12 e 13. O M1.6 no banco mostra que a tabela tem 13 linhas, todas `Ativo = 1`, e que os três ausentes — **5, 6 e 9** — são exatamente os únicos com **`TributoIBS = 0`** (regime automotivo, arts. 311 e 312, e o art. 447 na modalidade de CBS). A lupa do IBS lista 10 de 10: filtra por tributo, como deve. A lupa do **CBS**, aberta em seguida, traz "Mostrando 1 a 5 de **11** linhas" — 13 menos o 7 e o 8, os dois únicos com `TributoCBS = 0` — e a primeira página já mostra o código **5** ("Crédito presumido no regime automotivo, art. 311 LC 214/2025."), que não aparece na lupa do IBS. Os dois filtros são o do tributo de cada painel. (Li o total e a primeira página; a paginação do modal não avançou pelo clique, então as 11 linhas não foram lidas uma a uma.) Descrições corretas, todas com o artigo da LC 214/2025 | página, M1 (testador) | CONFORME |
| CEN-28 | Quantas aplicações o bloco tem — duas no banco, três no protótipo (ponto 4 das dúvidas, **em aberto**) | Sem fonte | duas: IBS e CBS (hipótese) | duas, como no banco: `idCredPresIBS` + `pCredPres` no bloco IBS, e `idCredPresCBS` + `percentualCreditoPresumidoCBS` no CBS. Não há a terceira linha (IBS-UF × IBS-Município) do protótipo, nem o campo "Condição suspensiva" | página | CONFORME |

### Bloco Imposto Seletivo (RF-20, RF-21, RF-22, RF-23)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-29 | Checkbox "Tributa Imposto Seletivo (IS)" desmarcado por padrão | Card (RF-20) | desmarcado ao abrir | `#tributaIS` nasce desmarcado e o bloco de IS fica oculto | P03 + página | CONFORME |
| CEN-30 | Marcar "Tributa IS" exibe o bloco "Imposto Seletivo"; desmarcar oculta | Card (CA-14, RF-20) | o bloco aparece e some pelo checkbox | marcando, apareceram "CST do IS", "Classificação Tributária do IS", "Alíquota IS", "Ad rem IS" e "Unidade tributável IS"; desmarcando, o bloco some | P02 | CONFORME |
| CEN-31 | O aviso permanente do bloco, literal | Card (CA-17, RF-23) | "O Imposto Seletivo entra em vigor em 2027. Os campos são cadastrados agora e ainda não são enviados na nota." | em faixa amarela, literal, palavra por palavra | P02 | CONFORME |
| CEN-32 | "CST do IS" com lupa: abre **sem nenhuma opção** (tabelas de IS vazias) | dev 26/11 (2678) | modal vazio, sem erro | não há lupa: o "CST do IS" é um **select**, com a única opção "Nenhum CST do IS cadastrado (tabela oficial ainda não publicada)". O RF-21 pede "campo com lupa" | P02 | FALHA (FAL-01) |
| CEN-33 | Cascata do IS sem classificação cadastrada | dev 26/11 (2678) | a mensagem "Nenhuma classificação cadastrada" | o select fica desabilitado com "Selecione o CST do IS antes" — não com "Nenhuma classificação cadastrada", porque o CST do IS nunca chega a ser escolhido. Sem erro, e a cascata é a mesma do IBS/CBS | P02 + página | CONFORME |
| CEN-34 | Campos do bloco: ad valorem (%), ad rem (R$ por unidade) e "unidade tributável" como select | Card (RF-22) | os três, com o select trazendo UN, KG, L, M³ e MWh | "Alíquota IS" (prefixo "%") e "Ad rem IS" (prefixo "R$") existem, mas a "Unidade tributável IS" é **campo de texto livre** (`<input maxlength="6">`, placeholder "Ex.: LT, KG"), não um select — nenhuma das cinco unidades do card é oferecida | P02 | FALHA (FAL-02) |
| CEN-35 | "Tributa IS" marcado, com o CST do IS impossível de preencher: dá para salvar? | Card (RF-21: obrigatório quando o bloco está ativo) | o salvamento é barrado pedindo o CST do IS, que não tem opção — a aba fica num beco sem saída (hipótese) | **a hipótese se confirmou**: o "Salvar" responde "O preenchimento do campo "CST do IS" é obrigatório." e nada grava, enquanto o `#cstIS` segue `disabled` com a única opção "Nenhum CST do IS cadastrado". A configuração inteira fica sem poder ser salva até o checkbox ser desmarcado | P10 | FALHA (FAL-03) |

### Ad rem acima de R$ 100,00 (CA-16, CT-12, RN-11)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-36 | Digitar "1.234,5678" no ad rem de IBS, de CBS e de IS: a máscara aceita 4 casas e valor acima de 100 | Card (CA-16, CT-12, RN-11) + dev 26/11 | os três campos aceitam o valor inteiro, com as 4 casas | os três aceitaram "1234,5678" digitado tecla por tecla e mantiveram as 4 casas: "Ad rem" do monofásico padrão do IBS, o do CBS e o "Ad rem IS". Nenhum truncou em 100 | página | CONFORME |
| CEN-37 | Gravar "1.234,5678" nos três ad rem e reabrir (grava) | Card (CA-16, CT-12) | os três voltam "1.234,5678", sem truncar em 100 nem perder casas | com o CST 620 e "Monofásico padrão", o `adRemPadraoIBS` recebeu "1234,5678" e a unidade "KG" → salvou e, reaberto, voltou **"1234,5678"** e "KG", com as 4 casas e sem teto de 100. O ad rem do CBS segue a mesma máscara (`rt-adrem`, `maxlength=16`); o do IS não pôde ser gravado por causa da **FAL-03** (medido no IBS; o do IS fica para o reteste) | página | CONFORME |

### Gravação, validação e persistência (RF-14, CT-01, CT-02, CT-06, CT-11)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-38 | CT-01: configuração do CFOP 5102, marcar a reforma, CST 000 + `cClassTrib`, sem redução nem diferimento, salvar (grava) | Card (CT-01) | aviso de sucesso e o registro gravado | com CFOP **5401** e natureza "QA 2674" (registro de teste, no lugar do 5102 que já existe na base): CST 000, Classificação 000001, alíquotas 1,23 / 4,56 / 7,89, sem redução nem diferimento → toastr verde **"Configuração de Imposto Cadastrado com sucesso!"**, e o registro aparece na busca com o id 796 | P08 | CONFORME |
| CEN-39 | Reabrir em "Editar" e conferir campo a campo: CST, Classificação e as três alíquotas | Card (CA-13) + Modelo (cadastro C10) | tudo como foi digitado | reaberto o registro 796: CST "000", Classificação "000001", alíquotas "1,23", "4,56" e "7,89", efetivas "1,2300%", "4,5600%" e "7,8900%" e "Carga efetiva total" "13,6800%" — todos como digitados, sem perda de casa decimal | P09 | CONFORME |
| CEN-40 | CT-02: CST 200 com 50% de redução no IBS Estadual, salvar (grava) | Card (CT-02) | grava, com o percentual em `AliquotaReducaoIBS` | trocado o CST do registro 796 para "200 - Alíquota reduzida", classificação "200001", redução estadual "50,00" → toastr **"Configuração de Imposto editada com sucesso!"**, carga total caiu de 13,6800% para **13,0650%** (0,615 + 4,56 + 7,89). Reaberto, voltou com CST 200, classificação 200001 e redução 50,00 | página | CONFORME |
| CEN-41 | CT-11: bloco de IS preenchido (o que for possível), salvar e reabrir (grava) | Card (CT-11) | os valores de IS gravados e recarregados na edição | impedido pela **FAL-03**: com "Tributa IS" marcado, o salvamento é sempre recusado por falta do "CST do IS", que não há como preencher. Nenhum valor de IS chega a ser gravado, então não há o que reabrir e conferir | P10 | NÃO VERIFICADO |
| CEN-42 | CT-06: "Salvar" com a reforma marcada e **sem CST** (grava? não — a tela deve barrar) | Card (CT-06, RF-04) | bloqueio com aviso de campo obrigatório, no padrão da tela; nada gravado | barrou com o toastr **"Informe o CST do IBS/CBS."**; a tela continuou no formulário e nada foi gravado | página | CONFORME |
| CEN-43 | CT-06: "Salvar" com CST e **sem Classificação Tributária** (grava? não) | Card (CT-06, RF-05) | bloqueio com aviso; nada gravado | com o CST 000 escolhido e a Classificação em branco, barrou com **"Selecione a Classificação Tributária do IBS/CBS."**; nada gravado | página | CONFORME |
| CEN-44 | O validador do servidor devolve "todas as mensagens de uma vez" | dev 26/11 (2677) | uma resposta só, com a lista dos problemas | a tela mostra **uma mensagem por vez**: com CST e Classificação os dois em branco, veio só "Informe o CST do IBS/CBS."; preenchido o CST, veio "Selecione a Classificação Tributária do IBS/CBS.". O validador do servidor não chega a ser exercido, porque o cliente barra antes | página | ACEITO (CONF-05) |
| CEN-45 | Percentual fora de 0–100 ("101", "-1") nos campos da aba | dev 26/11 (2677) + Modelo (cálculo K05) | barrado com aviso; nada gravado | a máscara impede na digitação, em vez de avisar depois: "101" vira "1,01", "150" vira "1,50", "1000" vira "10,00", "99999" trava em **"100,00"** e "-1" vira "0,01" (o sinal é ignorado). Não há como chegar a um percentual fora de 0–100, nem negativo | página | CONFORME |
| CEN-46 | Classificação de **outro** CST enviada ao servidor | dev 26/11 (2677: "Classificação do mesmo CST") | recusada pelo validador | não verificável pelo olhar do usuário: a tela só oferece as classificações do CST escolhido, e forjar o envio exigiria alterar a requisição por fora da tela — o que esta validação não faz. Fica para um teste de API, se o time quiser | — | NÃO VERIFICADO |

### Desligar a reforma e o IS (RF-15, RF-24, CT-05)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-47 | CT-05: desmarcar "Nova Reforma Tributária" numa configuração que a tinha e salvar (grava) | Card (CA-08, RF-15, CT-05) | "Registro removido da tabela de reforma, `ReformaTributaria = 0`" | desmarcado no registro 796: a aba sumiu na hora, o "Salvar" respondeu **"Configuração de Imposto editada com sucesso!"** e a linha do grid voltou a expandir com "ICMS \| IPI \| PIS \| COFINS", em vez de "Código Situação Tributária \| Classificação Tributária" — a flag virou 0, como o card pede. Mas o **registro não foi removido**: ao reabrir o 796 e remarcar (CEN-49), todos os valores voltaram — e, como o CEN-49 reabriu o registro, a leitura veio do banco, não do formulário. O M4 confirma o resto: hoje o M4.2 acha **0** configurações com flag 0 e linha de reforma, mas isso é porque a única linha viva da base (a 309) está com a flag em 1 — a linha do teste foi excluída junto com a configuração no CEN-54 | página, M4 (testador) | ACEITO (CONF-06) |
| CEN-48 | RF-24: desmarcar "Tributa IS" e salvar (grava) | Card (RF-24) | "limpar os campos de IS do registro gravado" | desmarcar "Tributa IS" liberou o salvamento travado pela FAL-03 ("Configuração de Imposto editada com sucesso!") e, ao reabrir, os campos de IS vieram zerados ("0,00", "0,0000", unidade vazia). Mas **não dá para separar "limpou" de "nunca chegou a gravar"**, porque a FAL-03 impede gravar qualquer valor de IS. Só a consulta ao banco distinguiria, e o M4.3 não distingue: ele voltou **vazio**, mas a única linha da base (a 309) tem `TributaIS = 0` com todos os campos de IS em `NULL` **desde a migração** — nunca teve IS gravado. Enquanto a FAL-03 impedir gravar qualquer valor de IS, este cenário não tem como ser medido | página, M4 (testador) | ACEITO (CONF-06) |
| CEN-49 | Remarcar a reforma depois de desmarcar | Sem fonte | os dados anteriores voltam preenchidos (hipótese — é o efeito pretendido pelo dev: "quem marca de novo não perde o que já tinha cadastrado") | **a hipótese se confirmou**: reaberto o 796 (já salvo sem reforma) e remarcado o checkbox, voltaram todos os dados — CST "620", classificação "620001", alíquotas "1,23" e "7,89", ad rem "1234,5678", unidade "KG" e tipo "Monofásico padrão". Nada se perdeu. Isso também mostra que a linha **não** é apagada ao desligar — ver CONF-06 | página | CONFORME |

### Grid e modo Visualizar (RF-16, RF-17)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-50 | Linha expandida de uma configuração **com** reforma | Card (CA-09, RF-16) | exibe "Código Situação Tributária" e "Classificação Tributária" | a linha do CFOP 5401 "QA 2674" expande com as colunas "Código Situação Tributária \| Classificação Tributária" e os valores "000 \| 000001" — no lugar de ICMS/IPI/PIS/COFINS | P08 | CONFORME |
| CEN-51 | Linha expandida de uma configuração **sem** reforma | Card (RF-16, Task 6) | segue com "ICMS / IPI / PIS / COFINS", igual a hoje | a linha expandida traz "ICMS \| IPI \| PIS \| COFINS" com "400 \| 99 \| 98 \| 98", como antes da entrega | página | CONFORME |
| CEN-52 | As duas convivem na mesma listagem | Card (Task 6, crit. de verificação) | sem quebra de layout | na mesma busca aparecem as duas: a linha nova expande com "Código Situação Tributária \| Classificação Tributária" e as antigas com "ICMS \| IPI \| PIS \| COFINS", sem quebra de layout e sem coluna fora de lugar | P08 | CONFORME |
| CEN-53 | Modo "Visualizar": a aba IBS/CBS/IS com **todos** os campos bloqueados, inclusive as lupas e o checkbox de IS | Card (CA-10, RF-17, Task 6) | nada editável na aba | no registro de reforma (CFOP 5401 "QA 2674"), o Visualizar abre com as **4 abas**; a aba "IBS / CBS / IS" tem 22 campos e **nenhum editável** (todos `readonly`), com os valores gravados: CST "000", Classificação "000001", alíquotas 1,23 / 4,56 / 7,89, efetivas 1,2300% / 4,5600% / 7,8900%, "Carga efetiva total" 13,6800% e "Tributa Imposto Seletivo (IS)" = "Não". Num registro **sem** reforma a aba não aparece, como a RF-03 manda | P09 | CONFORME |

### Exclusão e regressão da tela (CT-07, CT-08, CA-12)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-54 | CT-07: excluir pelo grid a configuração de reforma criada no teste (grava) | Card (CT-07) + catálogo (card 2955 r1) | confirma com "Deseja realmente excluir esta Configuração de Imposto?" e exclui sem erro de FK | o botão de excluir do registro 796 ("5401 \| QA 2674", com reforma marcada) perguntou **"Deseja realmente excluir esta Configuração de Imposto?"**; confirmado, veio **"Configuração de Imposto excluída com sucesso!"**, sem erro de chave estrangeira. Nova busca por "QA 2674": **"Nenhum registro encontrado"** — a base ficou sem rastro do teste | página | CONFORME |
| CEN-55 | O registro de reforma cai junto, pelo `ON DELETE CASCADE` (`manual`, M4) | Card (CT-07, RN-07) | nenhuma linha órfã na tabela de reforma | M2.3 e M4, rodados pelo testador: a `FK_FCIRT_ConfiguracaoImposto` está em **CASCADE**; depois da exclusão do 796 (CEN-54), o M4.1 não acha nenhuma configuração "QA 2674" **nem** linha de reforma com `IdConfiguracaoImposto = 796`, e o M4.4 não acha **nenhuma** linha órfã na tabela inteira. A linha caiu junto, como a RN-07 pede | M4 (testador) | CONFORME |
| CEN-56 | CT-08: editar uma configuração comum (sem reforma) fora da aba nova e salvar (grava) | Card (CA-12, CT-08) | comportamento idêntico ao de hoje; nenhum registro criado na tabela de reforma | editada e salva a configuração id 140 (CFOP 1102 "Compra para comercialização"), sem tocar na reforma: **"Configuração de Imposto editada com sucesso!"** e a linha do grid continuou expandindo com "ICMS \| IPI \| PIS \| COFINS 400 \| 99 \| 98 \| 98", sem ganhar as colunas da reforma. A aba nova não mudou o caminho de quem não usa a reforma | página | CONFORME |
| CEN-57 | Com a reforma marcada, os obrigatórios antigos da tela continuam exigidos | Catálogo (card 2955 r1, medido) | "CST IPI", "Enquadramento Legal IPI", "CST PIS" e "CST COFINS" seguem obrigatórios | com a reforma marcada e os quatro em branco, o "Salvar" barrou e marcou em vermelho exatamente os quatro: `idIpi` ("CST"), `idEnquadramentoLegalIpi` ("Enquadramento"), `idPis` ("CST") e `idCofins` ("CST"), todos na aba "IPI / PIS / COFINS". A aba nova não afrouxou nenhum obrigatório antigo | página | CONFORME |

### Unidade de negócio e anti-IDOR (RF-19, CT-10)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-58 | CT-10: abrir pela URL uma configuração de **outra** unidade de negócio | Card (RF-19, CT-10) | "Recusa, como a tela já faz hoje nas demais abas" | não há como montar o cenário com o usuário `admin1`: o filtro "Unidade Negócio" da tela oferece as três unidades (METALVALE, L A MASO e FERNANDA AOUDE), ou seja, ele tem acesso a todas — não existe unidade "de fora" para ele. Precisa de um usuário restrito a uma unidade (passo a passo M8) | — | NÃO VERIFICADO |
| CEN-59 | CT-10: salvar pela URL uma configuração de outra unidade (grava) | Card (RF-19, CT-10) | recusa, sem gravar | mesmo impedimento do CEN-58, e grava: depende do usuário restrito e do OK (passo a passo M8) | — | NÃO VERIFICADO |

### Tabelas oficiais de CST e cClassTrib (RF-18, RF-25, CA-11) — banco

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-60 | SELECT nº 1: contagem das três tabelas de apoio (`manual`, M1) | Card (CA-11, RF-18) + dev 24/11 e 26/11 | 18 CSTs, 170 `cClassTrib` e 13 créditos presumidos | M1.1, rodado pelo testador: `CST_IBSCBS` **18**, `ClassTrib_IBSCBS` **170**, `CreditoPresumido_IBSCBS` **13** — os três números exatos. O M1.4 mostra `ClassTrib sem IdCST` = 0 | M1 (testador) | CONFORME |
| CEN-61 | SELECT nº 2 (RN-02): `LEFT(CodigoClassTrib,3) <> CST` (`manual`, M1) | Card (CA-11, RN-02) | volta **vazio** | M1.2, rodado pelo testador: **vazio** — nos 170 `cClassTrib`, os três primeiros dígitos são sempre o CST do pai. A RN-02 vale na carga inteira | M1 (testador) | CONFORME |
| CEN-62 | As duas tabelas de IS estão vazias — RF-25 não executável (`manual`, M1) | dev 24/11 (2676) | zero registros; a SEFAZ não publicou as tabelas | M1.1, rodado pelo testador: `CST_IS` **0** e `ClassTrib_IS` **0**. É a causa da FAL-03 no banco: sem CST do IS cadastrado, o campo obrigatório não tem o que oferecer | M1 (testador) | CONFORME |
| CEN-63 | A carga roda duas vezes sem duplicar registro e sem mudar os Ids (`manual`, M5) | Card (Task 2, crit. de verificação) + dev 24/11 | contagens iguais depois da segunda execução | — | | NÃO VERIFICADO |

### Migração de banco (Task 1) — banco

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-64 | As cinco colunas de IS, com tipo e tamanho (`manual`, M2) | Card (Task 1, D2) | `CSTIS VARCHAR(10)`, `ClassificacaoTributariaIS VARCHAR(10)`, `AliquotaIS DECIMAL(5,2)`, `AdRemIS DECIMAL(15,4)`, `UnidadeTributavelIS VARCHAR(6)` | M2.1, rodado pelo testador: as cinco estão lá, nas ordens 27 a 31, com **exatamente** os tipos pedidos — `CSTIS varchar(10)`, `ClassificacaoTributariaIS varchar(10)`, `AliquotaIS decimal(5,2)`, `AdRemIS decimal(15,4)`, `UnidadeTributavelIS varchar(6)`, todas aceitando nulo | M2 (testador) | CONFORME |
| CEN-65 | `AdRemIBS` e `AdRemCBS` em `DECIMAL(15,4)` e **nenhum** *check* de teto nas três colunas de ad rem (`manual`, M2) | Card (Task 1, crit. 3 e 4; RN-11) | precisão 15, escala 4, e nenhum `CHECK` citando `AdRem*` com `<= 100` | M2.1 e M2.2, rodados pelo testador: `AdRemIBS`, `AdRemCBS` e `AdRemIS` com precisão **15** e escala **4**; dos 16 *checks* da tabela, **nenhum** cita `AdRem` — o teto de 100 só aparece nas alíquotas e nos percentuais. É o que a RN-11 pede, e explica o 1234,5678 gravado no CEN-37 | M2 (testador) | CONFORME |
| CEN-66 | `UnidadeTributavelIBS` e `UnidadeTributavelCBS` existem (`manual`, M2) | Card (Task 1, D3) | as duas presentes | M2.1, rodado pelo testador: as duas presentes, ordens 32 e 33, `varchar(6)` — o mesmo tipo da do IS. O `varchar(6)` é o que deixa a tela aceitar texto livre de 6 caracteres (FAL-02): o tipo não restringe a uma lista | M2 (testador) | CONFORME |
| CEN-67 | `Administracao_CST_IS` e `Administracao_ClassTrib_IS` existem, com a FK de `IdCST` (`manual`, M2) | Card (Task 1, crit. 5) | as duas tabelas e a FK ligando `ClassTrib_IS.IdCST` a `CST_IS.Id` | M2.5, rodado pelo testador: as duas existem, com a `FK_ClassTrib_IS_CST` de `Administracao_ClassTrib_IS` para `Administracao_CST_IS`. `CST_IS`: `Id tinyint`, `CST varchar(5)`, `Descricao varchar(200)`; `ClassTrib_IS`: `Id smallint`, `IdCST tinyint`, `CodigoClassTrib varchar(10)`, `Nome varchar(200)`. Nota ao dev: o domínio guarda o CST em `varchar(5)` e a configuração em `varchar(10)` — comporta, mas são tamanhos diferentes para o mesmo dado | M2 (testador) | CONFORME |
| CEN-68 | Coluna `TributaIS` (BIT, padrão 0) e o índice único `UQ_FCIRT_IdConfiguracaoImposto` (`manual`, M2) | dev 26/11 (2677) | as duas coisas presentes | M2.1 e M2.4, rodados pelo testador: `TributaIS bit NOT NULL` com padrão **`((0))`** — é o que faz o checkbox nascer desmarcado (CEN-29) mesmo em registro antigo; e o `UQ_FCIRT_IdConfiguracaoImposto`, único, não clusterizado, sobre `IdConfiguracaoImposto` — uma linha de reforma por configuração, no máximo | M2 (testador) | CONFORME |
| CEN-69 | Regressão da tabela: as demais colunas e *constraints* permanecem como estavam (`manual`, M2) | Card (Task 1, crit. 6) | nenhuma coluna antiga removida ou renomeada; as 3 FKs e os *checks* restantes no lugar | M2.1 a M2.4, rodados pelo testador: as 26 colunas antigas seguem nas ordens 1 a 26, com `Ativo bit` padrão `((1))`; as novas entraram **depois** delas (27 a 34), sem renomear nem remover nada. As 3 FKs no lugar — `FK_FCIRT_CFOP` e `FK_FCIRT_ConfiguracaoImposto` em CASCADE, `FK_FCIRT_UnidadeNegocio` em NO_ACTION — e os 16 *checks* das colunas antigas intactos | M2 (testador) | CONFORME |
| CEN-70 | O script de migração roda duas vezes seguidas sem erro (`manual`, M6) | Card (Task 1, crit. 1) | termina sem erro e sem alterar a estrutura | — | | NÃO VERIFICADO |
| CEN-71 | SELECT nº 4: inconsistência entre a flag e a tabela de reforma (`manual`, M1 e M4) | Card (CA-07, CA-08) | "deve voltar vazio" | M1.5 e M4.2, rodados pelo testador: **vazio** e **0**. O instrumento mede: o M3.2 mostra que a tabela tem uma linha viva (Id 3, configuração **309**, CFOP 5101, unidade FRANPLUS), e ela está pareada com `ReformaTributaria = 1`. Nenhuma configuração com flag 1 sem linha, nenhuma com flag 0 com linha. Ressalva: a base tem **uma só** configuração com reforma, então o SELECT varre pouco | M1, M3, M4 (testador) | CONFORME |

### Regressão fiscal (CT-09, CT-13, RN-08, RN-10)

| ID | Cenário | Fonte | Esperado | Homolog | Evidência | Status |
|---|---|---|---|---|---|---|
| CEN-72 | Emitir e transmitir uma NF-e com o CFOP da configuração de reforma, com IS cadastrado (`manual`, M7 — transmite à SEFAZ) | Card (CT-09, CT-13, RN-08, RN-10) | nota transmitida com os mesmos valores de antes e XML **sem** o grupo de IS | — | | NÃO VERIFICADO |

## Evidências

<!-- Um bloco por estado ou ação, com os prints dele. Prints: PNN-homolog-<estado>.png; o padrão a seguir (outra tela
nova que já o segue), PNN-padrao-<estado>.png. O print da triagem (TNN-legado-…) é citado na triagem.md. Modelo:

### P04 — <estado ou ação: ex. salvar sem vendedor>

| Homolog |
|---|
| ![P04 homolog](prints/P04-homolog-salvar-sem-vendedor.png) |
-->

### P01 — a tela .NET Core, antes do porte (fora do escopo desta rodada)

| Homolog |
|---|
| ![P01 homolog — modal "NOVA CONFIGURAÇÃO DE IMPOSTO" do .NET Core com 3 abas e sem o checkbox da reforma](prints/P01-homolog-netcore-3-abas-sem-reforma.png) |

### P02 a P05 — a aba "IBS / CBS / IS" na tela legada

| Homolog |
|---|
| ![P03 homolog — topo da aba: CFOP, Natureza e Unidade em leitura, CST com lupa, Classificação, painéis IBS e CBS](prints/P03-homolog-legado-aba-ibscbsis-topo.png) |
| ![P02 homolog — bloco "IMPOSTO SELETIVO (IS)" com o aviso de 2027, CST do IS, Classificação, Alíquota, Ad rem e Unidade tributável](prints/P02-homolog-legado-bloco-imposto-seletivo.png) |
| ![P04 homolog — modal do CST com os 18 códigos oficiais, "Mostrando 1 a 5 de 18 linhas"](prints/P04-homolog-legado-modal-cst-18-codigos.png) |
| ![P05 homolog — CST 220 com a Classificação vazia e o toastr "Nenhuma Classificação Tributária encontrada para o CST informado (IBS)."](prints/P05-homolog-legado-cst220-classificacao-vazia.png) |

### P06, P07 e P11 — quando a aba aparece: a regra do checkbox (RF-03)

Os três são da mesma tela, e juntos mostram que a aba segue a regra: ela só existe quando a configuração tem a
reforma marcada, nos dois modos.

| Homolog |
|---|
| ![P06 homolog — "Editar" de uma configuração sem reforma: o checkbox "Nova Reforma Tributária" está lá, desmarcado, e a aba fica oculta](prints/P06-homolog-legado-editar-4-abas.png) |
| ![P07 homolog — "Visualizar" da mesma configuração sem reforma: três abas, sem a de IBS/CBS/IS](prints/P07-homolog-legado-visualizar-3-abas-sem-ibscbs.png) |
| ![P11 homolog — "Visualizar" do registro QA 2674, com reforma: as quatro abas, com a "IBS / CBS / IS"](prints/P11-homolog-legado-visualizar-4-abas-com-reforma.png) |

### P08 e P09 — o registro de teste gravado (CFOP 5401, "QA 2674")

| Homolog |
|---|
| ![P08 homolog — a linha do grid expande com "Código Situação Tributária \| Classificação Tributária" e os valores "000 \| 000001"](prints/P08-homolog-legado-grid-linha-com-reforma.png) |
| ![P09 homolog — a aba "IBS / CBS / IS" em modo Visualizar, com os 22 campos preenchidos e todos bloqueados](prints/P09-homolog-legado-visualizar-aba-ibscbs-bloqueada.png) |

### P10 — a trava do Imposto Seletivo (FAL-03)

| Homolog |
|---|
| ![P10 homolog — o toastr "O preenchimento do campo "CST do IS" é obrigatório." sobre o campo desabilitado e vazio](prints/P10-homolog-legado-is-cst-obrigatorio-mas-desabilitado.png) |

## Histórico

- 2026-12-23 — validação aberta por Matheus Nascimento.
- 2026-12-23 — medido que a entrega não está na tela .NET Core que o card manda. Testador autorizou abrir a tela
  legada e validar os demais cenários lá ("sim, pode abrir a legada e valida o resto").
- 2026-12-23 — 32 cenários verificados pelo agente na tela legada. Três falhas e quatro itens a confirmar.
- 2026-12-23 — **escopo redefinido pelo testador**: "Foque testar na versão do legado. Só legado. Depois que
  finalizarmos todos os testes e ajustes vamos pra versão nova". Com isso, a falha que registrava a ausência da
  aba na tela .NET Core deixou de ser falha: virou **OBS-01**, o CEN-02 passou a **NÃO VERIFICADO**, com o motivo na coluna Homolog, e as falhas
  seguintes foram renumeradas (FAL-02→FAL-01, FAL-03→FAL-02, FAL-04→FAL-03). A validação desta rodada é da tela
  legada, com o card como oráculo.
- 2026-12-23 — `previsão errada:` ao abrir o modal do CST, as 5 linhas visíveis quase viraram "faltam CSTs" → o
  rodapé dizia "Mostrando 1 a 5 de 18 linhas" e os 18 estavam lá, em 4 páginas — a regra de provar que o
  instrumento mede evitou uma FAL ALTA falsa.
- 2026-12-23 — `previsão errada:` esperava que, no modo Visualizar, a aba IBS/CBS/IS existisse oculta pela regra
  do checkbox (RF-03) → a view do modo leitura não renderiza **nada** da reforma (0 ocorrências de "Reforma" no
  HTML, contra 24 no modo Editar da mesma configuração). Virou a FAL-04, e o controle com o modo Editar foi o que
  separou "oculto por regra" de "não existe".
- 2026-12-23 — `atrito:` o relatório e a triagem não têm onde registrar **em que tela ou ambiente a entrega foi
  feita**, quando ela sai diferente do que o card manda. A FAL-01 teve de explicar isso em texto livre, e a coluna
  "Homolog" dos 32 cenários seguintes fala da legada sem que a tabela diga isso em lugar nenhum. (Mesmo atrito já
  anotado na `triagem.md`.)
- 2026-12-23 — `atrito:` a sessão da legada caiu no meio da leva (voltou ao login) e levou um print inútil junto;
  o guia `references/navegador.md` não prevê reconferir a sessão antes de capturar. O print foi refeito.
- 2026-12-23 — `previsão errada:` **uma falha sobre o modo "Visualizar" foi gravada e depois derrubada** (ela
  ocupava o número FAL-03, hoje usado pela trava do Imposto Seletivo). Eu havia medido o modo Visualizar
  num registro **sem** reforma e concluí que a view do modo leitura não renderiza a aba. Ao abrir o Visualizar do
  registro de teste **com** reforma (CFOP 5401 "QA 2674"), as 4 abas apareceram, com os 22 campos preenchidos e
  todos `readonly` — CA-10 cumprido. O que me enganou foi medir "ausência" numa massa que não tinha a condição
  que faz a coisa aparecer: o controle que eu usei (o modo Editar) provava que o **formulário de edição** tem a
  aba, não que o **Visualizar** deveria mostrá-la com a reforma desmarcada. A regra a tirar disso: para provar
  ausência, o controle positivo tem de ser o **mesmo caminho** com a condição satisfeita, não um caminho vizinho.
  O CEN-53 passou a CONFORME e a FAL-03 foi removida; não havia como fechá-la antes porque, até o CEN-38, não
  existia na base **nenhuma** configuração com reforma.
- 2026-12-23 — registro de teste criado para os cenários de gravação: CFOP **5401**, natureza **"QA 2674"**,
  id 796. **Excluído no CEN-54, ao fim da rodada**; a busca por "QA 2674" devolve "Nenhum registro encontrado".
  Nenhuma configuração de outro uso foi alterada, salvo o id 140 (CFOP 1102), reaberto e salvo sem mudança de
  valor para o CEN-56.
- 2026-12-23 — 19 cenários de gravação executados na legada depois do "Foque testar na versão do legado" do
  testador, com o registro de teste. Nova falha: **FAL-03** (a trava do Imposto Seletivo). Abertas CONF-05 e
  CONF-06; OBS-02 registrada.
- 2026-12-23 — `atrito:` a sessão da legada caiu **duas vezes** na mesma rodada, sempre depois de alguns minutos
  de navegação, e nas duas o teste em andamento se perdeu. O `references/navegador.md` não fala em reentrar nem em
  reconferir a sessão antes de cada leva — e, em tela de cadastro longa, cair no meio custa o preenchimento todo.
- 2026-12-23 — passo a passo de banco (M1 a M6) entregue ao testador, com o `consultas-banco.sql` da pasta da
  rodada. O agente não tem acesso ao banco de homologação (o precedente é o card 3043 r1, CEN-13): o M4 foi
  reescrito depois dos testes de tela, porque o registro de teste já havia sido excluído, e passou a medir o que
  sobrou da exclusão. Os 13 cenários de banco (CEN-55, CEN-60 a CEN-71) e as CONF-04 e CONF-06 aguardam a resposta.
- 2026-12-23 — M1, M2, M3 e M4 respondidos pelo testador, no banco de homologação. Fecharam **11 cenários**:
  CEN-55, CEN-60, CEN-61, CEN-62, CEN-64, CEN-65, CEN-66, CEN-67, CEN-68, CEN-69 e CEN-71, todos CONFORMES.
  A estrutura do banco cumpre a Task 1 inteira; a carga cumpre a Task 2. Metade da CONF-04 respondida (a tabela
  tem 13 créditos presumidos: o filtro é da lupa, não da carga). A CONF-06 ganhou o dado do banco e continua
  pendente de decisão. Ficam de fora o CEN-63 (M5) e o CEN-70 (M6), que executam script.
- 2026-12-23 — `previsão errada:` eu esperava que o M4.2 e o M4.3 decidissem a CONF-06 sozinhos. Os dois voltaram
  com o valor "certo" (0 e vazio) sem provar nada: a única linha de reforma da base está com a flag em 1 e nunca
  teve IS gravado, então as duas consultas são vacuamente verdadeiras. O que decide a parte da flag é o CEN-49, na
  tela, onde o registro foi reaberto; a parte do IS só se mede no reteste, depois da FAL-03. Lição: consulta que
  procura inconsistência precisa, antes, de um caso que a produziria.
- 2026-12-23 — consultas extras M1.6, M1.7 e M1.8 respondidas pelo testador. **CONF-04 descartada** e CEN-27 para
  CONFORME: os três créditos presumidos ausentes da lupa do IBS são os três únicos com `TributoIBS = 0`, e a lupa
  filtra por tributo — correspondência exata de 10 para 10. **CONF-02 confirmada no banco**: o único CST sem
  classificação é o 220. E o risco que eu levantei no CASCADE da `FK_FCIRT_CFOP` **não existe**: a
  `Administracao_CFOP_Faturamento_ConfiguracaoImposto_FK1` é NO_ACTION, então o banco barra a exclusão de um CFOP
  em uso antes que a cascata chegue à tabela de reforma. As 10 FKs da configuração são todas NO_ACTION.
- 2026-12-23 — `previsão errada:` eu tratei "a lupa mostra 10, o dev disse 13" como número que não fecha, e a
  numeração com buracos (5, 6 e 9) reforçou a suspeita. Faltava uma coluna que eu não sabia existir: `TributoIBS`.
  Lição: antes de abrir pergunta sobre uma lista que veio "a menos", olhar as colunas da tabela de origem — o
  filtro costuma estar escrito nelas.
- 2026-12-23 — a ressalva da CONF-04 foi fechada na tela, sem gravar: aberta a lupa do crédito presumido do
  **CBS**, ela traz **11** linhas (contra 10 na do IBS), com o código 5 presente. Confirma que cada lupa filtra
  pelo tributo do seu painel, como o RF-12 pede. A tela foi deixada sem salvar nada.
- 2026-12-23 — **rodada encerrada: NÃO CONFORME.** As cinco pendências decididas pelo testador, todas como
  "ACEITO — só este card": CONF-01, CONF-02, CONF-03, CONF-05 e CONF-06. Ficam as três falhas (FAL-03 e FAL-02
  MÉDIAS, FAL-01 BAIXA). Responsividade não se aplica: tela legada, pelo precedente do card 2955 r1.
  Catálogo criado em `conhecimento/funcionalidades/aba-ibs-cbs-is-na-configuracao-de-impostos.md`.
- 2026-12-23 — prints dos itens reconferidos no encerramento: o **P10** prova as três falhas de uma vez (o toastr
  "O preenchimento do campo "CST do IS" é obrigatório.", o "CST do IS" como select desabilitado e a "Unidade
  tributável IS" com "KG" digitado à mão) e o **P02** mostra o estado inicial do bloco, com o placeholder
  "Ex.: LT, KG" e os ad rem em "0,0000" contra a alíquota em "0,00" (OBS-02).
- 2026-12-23 — relatório do dev na ordem de uso (--ordem): Falha 01 = FAL-01, Falha 02 = FAL-02, Falha 03 = FAL-03, Observação 04 = OBS-01, Observação 05 = OBS-02.
- 2026-12-23 — comentário de resultado publicado no card 2674, id **3414873** (REPROVADO, com as 3 falhas e as 2
  observações detalhadas). O PDF `card-2674-20261223-R1.pdf` precisa ser anexado ao card pelo testador: o MCP só
  publica texto.
- 2026-12-23 — candidatos gravados com o OK do testador: **CAND-009** (a sessão da legada cai no meio da leva e o
  print seguinte mostra o login) e uma segunda ocorrência somada ao **CAND-007** (falta vocabulário para dizer em
  que tela a entrega está — aqui o card pedia a .NET Core e a entrega veio na legada). `manutencao_devida.py`:
  manutenção devida, 3 gatilhos.
