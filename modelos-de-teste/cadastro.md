# Modelo de teste — cadastro

Incluir, editar, excluir ou inativar um registro: cadastro novo, aba nova num cadastro, campo novo num formulário.
Junte com `transversal-telas-novas.md`.

## Cenários

| # | Cenário | Esperado típico | Fonte |
|---|---|---|---|
| C01 | "+ NOVO" e olhar o formulário vazio | campos, rótulos, valores padrão e listas como o card pede | Card |
| C02 | "SALVAR" com tudo vazio | barra, dizendo cada obrigatório; nada gravado | Card / Padrão |
| C03 | Cada obrigatório faltando sozinho | barra, dizendo aquele campo | Card |
| C04 | Valor inválido em cada campo com regra (CNPJ incompleto, data impossível, texto em número, negativo, acima do máximo) e "SALVAR" | barra com o aviso do campo; nada gravado | Card / Modelo |
| C05 | Texto no tamanho máximo e um caractere a mais | aceita o máximo; o excedente não entra (ou é avisado) | Card |
| C06 | Acentos, "ç", apóstrofo e espaços nas pontas ("  D'Ávila  ") | grava e exibe igual ao digitado (sem lixo de codificação) | Modelo |
| C07 | Duplicado (o mesmo código ou documento de um registro existente) | barra com aviso, se o card proíbe — sem dizer, CONF | Card / Sem fonte |
| C08 | Lista que depende de outra (estado → cidade, empresa → unidade) | a segunda acompanha a primeira e limpa ao trocar | Card |
| C09 | Salvar válido (grava) | aviso de sucesso; a tela vai para onde o card diz | Card |
| C10 | Reabrir o registro salvo pelo "Editar" e conferir campo a campo | tudo como digitado — sucesso na tela não prova gravação | Modelo |
| C11 | O registro na grid, no detalhe e onde mais aparece (outra tela, relatório) | o mesmo valor e formato em todos | Modelo |
| C12 | "Editar": campos bloqueados e carregados | o que não pode mudar fica travado; os valores vêm do registro | Card |
| C13 | Editar, mudar um campo e "CANCELAR" | nada gravado | Modelo |
| C14 | Editar com a mesma regra da inclusão: o obrigatório da inclusão **apagado** na edição (Ctrl+A, Delete no campo preenchido) e "SALVAR" | barra igual à inclusão, ou grava vazio; nunca grava o valor antigo com sucesso (o valor pode ficar guardado num atributo do campo e voltar na reabertura) | Card / Modelo *(reforçado em 2026-12-30: achou falha em 3045 r1 e 2674 r2, Matheus Nascimento)* |
| C15 | Excluir/inativar um registro de teste (grava) | confirmação antes; depois, some da grid ou aparece inativo, como o card diz | Card / Padrão |
| C16 | Excluir registro em uso (com vínculo noutra tela) | barra com aviso, ou o card diz o que acontece | Card |
| C17 | Registro inativo nas listas de outras telas | não aparece para escolha nova; continua legível onde já era usado | Card |
| C18 | Dois usuários (duas abas) editando o mesmo registro | o segundo "SALVAR" não apaga o do primeiro sem aviso — senão, CONF | Sem fonte |

## Armadilhas do GCPro

- **Legado e homolog usam o mesmo banco.** O que se grava na homolog aparece também na legado. Registro de teste com
  o prefixo `QA`, criado e excluído no mesmo teste.
- **"Excluir" costuma ficar ativo só em registro futuro ou sem vínculo:** crie o registro de teste para conferir.
- **Antes do "SALVAR" que pode gravar, peça o OK** — também o "Salvar" vazio, que a tela pode não barrar.
- **Desabilitado não é ausente;** e campo fora da área visível pode estar depois de uma rolagem.
