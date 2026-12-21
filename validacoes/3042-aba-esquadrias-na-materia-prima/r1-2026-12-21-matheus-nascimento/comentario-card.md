**QA — card 3042 · aba Esquadrias na Matéria-Prima · rodada r1: APROVADO**

@Rodrigo Diniz Card **aprovado**: 39 cenários verificados, nenhuma falha, e a responsividade passou nos três tamanhos. Vai só uma observação de texto, que não pesou no resultado — ajuste quando puder.

**O que foi verificado:** os 11 critérios de verificação e as 6 regras do card, os casos CT-05 a CT-10, os nove ícones de ajuda conferidos caractere a caractere contra o texto do card, a não regressão do cadastro de Matéria-Prima e a responsividade em 1366×768, 768×1024 e 390×844. Testado na homolog, unidade REPUBLICA INDUSTRIA DE ESQUADRIAS, com massa criada e removida pelo QA.

**Fora do escopo desta rodada**, por decisão do testador: a conferência no banco (tabela complementar, FKs para `Comercial_Linha` e `Comercial_Banho`, procedures intactas e idempotência do script — CV-1 e CV-2) e o POST forjado com campos de esquadria fora do segmento (CV-6). Os dois têm passo a passo escrito e voltam num reteste, se o time quiser cobri-los.

**Ajuste de documentação:** a aba entrega três campos além dos oito de RF-02 — "Usa no módulo de esquadrias", preço unitário do acessório e preço por m² do vidro. Foram aceitos como estão nesta rodada; vale atualizar a descrição do card para descrevê-los.

**Observações**

**Observação 01: Crase indevida na mensagem que barra a exclusão da Linha**

**Onde:** Comercial > Desenv. de Produtos > Linha → "Excluir" numa linha em uso na aba Esquadrias

**Como reproduzir:** Matéria-Prima → "Editar" → aba "ESQUADRIAS" → escolher uma "Linha" e salvar → Comercial > Desenv. de Produtos > Linha → "BUSCAR" → "Excluir" nessa linha → "EXCLUIR" na confirmação.

**Observado:** a trava funciona e a mensagem é específica, mas está escrita "Existe uma Matéria-Prima vinculada **à** esta linha, verifique." — com crase antes de pronome demonstrativo. A mensagem irmã, do Banho, está correta: "Existe uma matéria-prima vinculada **a** este banho, verifique." As duas também divergem na grafia do substantivo ("Matéria-Prima" x "matéria-prima").

**Atenção:** é só o texto — o comportamento está certo nas duas telas. O card avisava que a exclusão de uma Linha ou de um Banho em uso seria barrada "com erro genérico" e que a mensagem viria na 3043; na homolog as duas mensagens já são específicas, então esse pendente não existe mais. Não pesa no resultado.

**Sugestão ao dev:** trocar por "Existe uma matéria-prima vinculada a esta linha, verifique.", deixando as duas mensagens na mesma forma.

Tela homologação:

_(print 01-observacao-01-homolog-excluir-linha-em-uso.png — no PDF anexo card-3042-20261221-R1.pdf)_
