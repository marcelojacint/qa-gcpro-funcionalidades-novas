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

Nenhum até agora.
