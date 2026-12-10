# Modelo de teste — parâmetro e configuração

Configuração (da empresa, da unidade de negócio, do usuário) que muda o comportamento de outra tela. O teste tem
dois lados: a tela do parâmetro e **o efeito dele onde ele age**.

## Antes de montar

- Anote o valor atual de cada parâmetro que o teste vai mexer e devolva no fim — a homolog é compartilhada.
- Leia o que o "Salvar" da tela do parâmetro envia: a tela de parâmetros pode reenviar o formulário inteiro (outras
  abas, certificado da NF-e…). Reenviando mais que o campo, **não salve pelo navegador**: mostre ao testador e
  proponha pedir a quem cuida da configuração (`qa-funcionalidade-nova/references/navegador.md`).

## Cenários

| # | Cenário | Esperado típico | Fonte |
|---|---|---|---|
| P01 | A tela do parâmetro: rótulo, opções, valor padrão, ajuda | como o card pede | Card |
| P02 | Salvar o parâmetro e reabrir (grava) | o valor ficou | Modelo |
| P03 | Cada valor do parâmetro e o efeito na tela onde age | o comportamento do card para cada valor | Card |
| P04 | Parâmetro desligado (ou vazio) | a tela age como antes da funcionalidade | Card / Legado |
| P05 | Registro que já existia antes de ligar o parâmetro | o card diz se muda ou não; sem dizer, CONF | Card / Sem fonte |
| P06 | Outra unidade de negócio (ou empresa) com o parâmetro diferente | cada uma segue o seu | Card |
| P07 | Trocar o parâmetro com a tela de destino aberta | o efeito vale a partir de quando o card diz (na hora, ao reabrir, no próximo login) | Card / Sem fonte |
| P08 | Valor inválido no parâmetro (negativo, acima do máximo, vazio onde é obrigatório) | barra com aviso | Card / Modelo |
| P09 | Quem pode mudar o parâmetro | só o perfil do card | Card |
| P10 | Devolver o valor original no fim (grava) | o comportamento volta ao de antes | Modelo |

## Armadilhas do GCPro

- **Parâmetro mexe no trabalho dos outros:** combine com o testador antes, e registre no Histórico o valor de antes e
  o de depois.
- **Cache:** se o efeito não aparece, reabra a tela e, depois, logue de novo antes de concluir que o parâmetro não
  age — e diga ao testador qual foi o caso.
