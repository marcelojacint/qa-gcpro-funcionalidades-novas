# Candidatos a evolução — skills e modelos de teste

Registro de hipóteses, não de instruções. Ler só no encerramento (para comparar) e na manutenção; nunca usar um
candidato para mudar o resultado da validação em andamento. Vale para as três skills (`qa-triagem-legado`,
`qa-funcionalidade-nova`, `qa-responsividade`), os scripts e `modelos-de-teste/`. O ciclo está no
[README](README.md).

**Quem escreve:** o encerramento, só com o OK do testador à pergunta "gravar como candidatos?" (cria candidato
`NOVA` ou soma ocorrência ao `RECORRENTE`); e a manutenção (estados, fusões, promoções, descartes).

## Estados

- `CANDIDATO` — observação ainda sem recorrência suficiente.
- `CONFIRMADO` — atingiu o critério de promoção; aguarda a manutenção.
- `PROMOVIDO` — incorporado (diga onde); sai da lista ativa na auditoria seguinte.
- `DESCARTADO` — contradito, obsoleto, específico demais ou sem recorrência útil (diga por quê).

## Critérios de promoção

| Escopo | Evidência mínima |
|---|---|
| Regra de QA (skill ou modelo) | 3 rodadas independentes (cards diferentes), com pelo menos 2 testadores |
| Playwright | 2 rodadas independentes com a ferramenta |
| Integridade da evidência ou risco à base | 1 ocorrência grave, com aprovação explícita e o motivo registrado |
| Terreno do GCPro (fato do ambiente) | vai para o terreno em `aprendizados.md` quando confirmado; nunca vira regra geral |
| Defeito do produto, indisponibilidade ocasional, preferência isolada | não entra |

## Campos obrigatórios

```
### CAND-NNN — <formulação estreita: o atrito e a mudança, em uma linha>

- **Estado:** CANDIDATO | CONFIRMADO | PROMOVIDO em <data> (<onde>) | DESCARTADO em <data> (<por quê>)
- **Categoria:** TRIAGEM | CENÁRIOS | MODELO | EXECUÇÃO | CLASSIFICAÇÃO | ENTREGA | SCRIPT | NAVEGADOR
- **Escopo:** <arquivo e seção que mudariam>
- **Ocorrências:**
  - <card rN>, <data>, <testador> — <o que aconteceu, com o impacto>
- **Contradições:** <regra ou candidato que diz o contrário, ou "nenhuma">
- **Mudança proposta:** <o texto ou o comportamento novo, pronto para aplicar>
```

Numere em sequência (`CAND-001`, `CAND-002`…) e não renumere: o número é citado nas regras promovidas.

## Candidatos ativos

Última auditoria: nenhuma (repositório criado em 2026-12-10).

### CAND-001 — Modal aberta bloqueia a navegação e os prints da leva seguinte mostram a tela anterior, sem erro: fechar e confirmar o fechamento antes de sair da tela

- **Estado:** CANDIDATO
- **Categoria:** NAVEGADOR
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/references/navegador.md`, "Tropeços conhecidos" — e o
  "Leitura honesta" do passo 3 da `qa-funcionalidade-nova`, que já manda provar que o instrumento mede.
- **Ocorrências:**
  - card 3041 r1, 2026-12-21, Matheus Nascimento — com a modal "EDITAR UNIDADE DE NEGOCIO" ainda aberta, a navegação
    para Matéria-Prima, Linha e Etapa não aconteceu: a página ficou na anterior e os prints saíram **sem erro
    nenhum**, com aparência de tela legítima. Os prints P12, P13 e P14 foram apagados e a leva refeita. Se o
    título de cada tela não tivesse sido conferido print a print, a ausência da aba "Esquadrias" teria sido lida
    em três telas que nunca abriram — achado falso, com evidência aparentemente boa.
- **Contradições:** nenhuma.
- **Mudança proposta:** no `navegador.md`, em "Tropeços conhecidos": "Modal aberta trava a navegação e **não dá
  erro**: a página segue na tela de trás e o print parece válido. Antes de sair de uma tela, feche a modal
  ("CANCELAR" ou o X) e confirme que ela fechou; depois de navegar, confira o título da tela no próprio print antes
  de registrar qualquer cenário daquela leva."

### CAND-002 — A busca de código do MCP do Azure DevOps não responde no projeto GCPro: conferir critério de código navegando a árvore de arquivos

- **Estado:** CANDIDATO
- **Categoria:** EXECUÇÃO
- **Escopo:** "Terreno do GCPro" em `evolucao/aprendizados.md` (`depende-de: azure-devops`); se confirmado, vira fato
  de terreno, não regra geral.
- **Ocorrências:**
  - card 3041 r1, 2026-12-21, Matheus Nascimento — `search_code` devolveu `infoCode` 15 e 17 e nenhum resultado, em
    duas tentativas. A conferência dos critérios 5, 6 e 7 (constante, serviço e regressão do Veículos) foi feita
    abrindo a árvore caminho por caminho. Somou-se ao fato de o card apontar `src/GCPro.Web.*` quando a árvore real
    é `NETCore/GCPro.Web/src/...`.
- **Contradições:** nenhuma.
- **Mudança proposta:** no terreno, "No projeto GCPro a busca de código do MCP do Azure (`search_code`) não responde
  (`infoCode` 15 e 17). Para conferir critério de código, vá direto pelo commit vinculado ao card e navegue a
  árvore; a raiz do código é `NETCore/GCPro.Web/src/`, e os caminhos escritos nos cards costumam começar em
  `src/`."

### CAND-003 — A página do `gerar_pagina_dev.py` sai sem `<!DOCTYPE html>` e sem a meta que o Artifact exige, e precisa ser remendada à mão antes de publicar

- **Estado:** CANDIDATO
- **Categoria:** SCRIPT
- **Escopo:** `.claude/skills/qa-funcionalidade-nova/scripts/gerar_pagina_dev.py` (montagem do HTML) — e a cópia
  equivalente no qa-gcpro, que tem o mesmo script.
- **Ocorrências:**
  - card 3041 r1, 2026-12-21, Matheus Nascimento — o arquivo começa em `<title>`, sem `<!DOCTYPE html>`, sem
    `<html>`/`<head>` e sem `<meta name="claude:search">`. O servidor de artefatos recusa conteúdo que não se leia
    como HTML e pede a meta em toda página nova, então o arquivo teve de ser remendado à mão no scratchpad antes
    de publicar. Acontece em toda rodada que gera a página.
- **Contradições:** nenhuma.
- **Mudança proposta:** o script passa a abrir o HTML com `<!DOCTYPE html>`, `<html lang="pt-BR">`, `<head>`,
  `<meta charset="utf-8">` e o `viewport`, e a gravar logo depois do `<title>` uma
  `<meta name="claude:search">` montada do card, da rodada e dos itens (sem nome de pessoa).
