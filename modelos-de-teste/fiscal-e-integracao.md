# Modelo de teste — fiscal e integração

Documento fiscal (NF-e, NFC-e, CF-e, carta de correção, inutilização) e integração com serviço externo
(marketplace, e-mail, pagamento). O que sai do GCPro não volta: **todo envio para fora é ação que grava**, com o
OK do testador a cada vez.

## Antes de montar

- Confirme com o testador o **ambiente do serviço externo**: a homolog do GCPro deve estar ligada à homologação da
  SEFAZ e ao sandbox do marketplace. Na dúvida, não transmita — pergunte.
- **Produção é só leitura** (`conhecimento/_geral.md`): nenhum teste transmite, cancela ou altera nada em produção;
  consulta só `SELECT`, rodada pelo testador.

## Cenários

| # | Cenário | Esperado típico | Fonte |
|---|---|---|---|
| F01 | Gerar o documento a partir do registro de origem (pedido, venda) | dados do registro no documento: cliente, itens, valores, impostos | Card / Legado |
| F02 | Pré-visualizar antes de transmitir, se houver | o mesmo conteúdo que será transmitido | Card |
| F03 | Transmitir (grava, envia para fora) | autorizado; número, chave e protocolo gravados e exibidos | Card |
| F04 | Rejeição (dado que a SEFAZ recusa, ex.: cliente sem IE onde exige) | a mensagem da rejeição na tela, legível; o documento fica em situação que permite corrigir | Card / Modelo |
| F05 | Serviço fora do ar ou lento | aviso claro; nada fica "transmitido" sem protocolo; dá para tentar de novo | Modelo |
| F06 | Transmitir duas vezes o mesmo documento | um documento só autorizado | Modelo |
| F07 | Consultar a situação | a da SEFAZ (ou do serviço) | Card |
| F08 | Cancelar dentro do prazo; carta de correção; inutilização (grava) | o evento autorizado e o documento na situação certa | Card |
| F09 | Cancelar fora do prazo, ou documento em situação que não permite | barra com aviso | Card / Modelo |
| F10 | DANFE/DACCE: imprimir e conferir com os dados autorizados | iguais ao XML autorizado | Modelo |
| F11 | Enviar por e-mail | chega ao endereço de teste com o PDF e o XML | Card |
| F12 | Efeito no registro de origem (pedido faturado, estoque baixado) | uma vez, no valor certo | Card / Legado |
| F13 | Integração: o mesmo registro enviado duas vezes; resposta de erro do parceiro | sem duplicar; erro registrado e visível | Modelo |

## Armadilhas do GCPro

- **Botões da grid da nota** ("CONSULTAR", "INUTILIZAR", "PRÉ-VISUALIZAR DANFE", "TRANSMITIR", "IMPRIMIR DANFE",
  "CARTA DE CORREÇÃO", "IMPRIMIR DACCE", "CANCELAR", "ENVIAR E-MAIL", "VOLTAR"): no celular, o padrão a sugerir é o
  das "Decisões do time" do qa-gcpro (duas colunas iguais) — é da `qa-responsividade`.
- **Pré-requisito em parâmetro da unidade** (certificado, série, token): o "Salvar" dos Parâmetros - Unidade Negócio
  reenvia as oito abas. Não salve pelo navegador; peça a quem cuida da configuração.
- **Mensagem de rejeição é evidência:** copie o texto literal da tela (código e motivo) no cenário.
