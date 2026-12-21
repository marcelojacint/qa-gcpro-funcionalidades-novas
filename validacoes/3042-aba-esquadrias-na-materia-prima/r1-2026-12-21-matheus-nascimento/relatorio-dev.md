@Rodrigo Diniz Card **aprovado**: 39 cenários verificados, nenhuma falha, e a responsividade passou nos três tamanhos. Vai só uma observação de texto, que não pesou no resultado — ajuste quando puder.

**Observações**

**Observação 01: Crase indevida na mensagem que barra a exclusão da Linha**

**Onde:** Comercial > Desenv. de Produtos > Linha → "Excluir" numa linha em uso na aba Esquadrias

**Como reproduzir:** Matéria-Prima → "Editar" → aba "ESQUADRIAS" → escolher uma "Linha" e salvar → Comercial > Desenv. de Produtos > Linha → "BUSCAR" → "Excluir" nessa linha → "EXCLUIR" na confirmação.

**Observado:** a trava funciona e a mensagem é específica, mas está escrita "Existe uma Matéria-Prima vinculada **à** esta linha, verifique." — com crase antes de pronome demonstrativo. A mensagem irmã, do Banho, está correta: "Existe uma matéria-prima vinculada **a** este banho, verifique." As duas também divergem na grafia do substantivo ("Matéria-Prima" x "matéria-prima").

**Atenção:** é só o texto — o comportamento está certo nas duas telas. O card avisava que a exclusão de uma Linha ou de um Banho em uso seria barrada "com erro genérico" e que a mensagem viria na 3043; na homolog as duas mensagens já são específicas, então esse pendente não existe mais. Não pesa no resultado.

**Sugestão ao dev:** trocar por "Existe uma matéria-prima vinculada a esta linha, verifique.", deixando as duas mensagens na mesma forma.

Tela homologação:

![01-observacao-01-homolog-excluir-linha-em-uso.png](anexos-dev/01-observacao-01-homolog-excluir-linha-em-uso.png)
