# Achados conhecidos — defeitos fora da funcionalidade do card

Defeito que aparece durante a validação de uma funcionalidade nova, mas **não é dela**: já existia em outra tela, ou
é da plataforma. Cada card é tratado isoladamente — o achado não entra no relatório do card nem no retorno ao dev
dele. Fica aqui, com o OK do testador, até alguém levá-lo ao gestor como card próprio.

Antes de cada validação, leia as entradas da área do card: se uma reaparecer, registre a nova ocorrência na entrada —
não é falha nova do card.

## Como registrar

```
### AC-NN — <o defeito, em poucas palavras>

- **Situação:** ABERTO | VIROU CARD <número> | CORRIGIDO (visto em <card rN>, <data>)
- **Onde:** <tela → caminho>
- **Como reproduzir:** <passos, com o registro>
- **Observado:** <o que acontece>
- **Esperado:** <o que deveria, e de onde vem>
- **Por que não é do card:** <ex.: acontece também sem a funcionalidade; tela que o card não toca>
- **Ocorrências:** <card rN, data, testador — e as seguintes>
- **Prints:** <caminho do print na pasta da validação onde foi visto>
```

Numere `AC-01`, `AC-02`… em sequência; não renumere nem apague (o resolvido muda a Situação).

## Índice

| AC | Área | Defeito | Situação |
|---|---|---|---|

## Entradas

Nenhuma até agora.
