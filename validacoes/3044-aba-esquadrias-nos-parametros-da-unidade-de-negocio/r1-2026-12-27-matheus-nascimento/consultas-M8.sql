-- =====================================================================
-- Card 3044 - M8: as consultas do banco (CEN-39, CEN-35, CEN-40)
-- Rodar na base de HOMOLOGACAO. As consultas 0 a 3 sao SO LEITURA.
-- Mandar um print do resultado de cada uma.
-- =====================================================================


-- ---------------------------------------------------------------------
-- 0. Onde a estrutura foi criada
--    O card pedia as colunas em Administracao_ParametrosUnidadeNegocio;
--    o dev declarou no comentario de 24/12 que criou uma tabela propria.
--    Esta consulta mostra qual das duas coisas existe de fato.
-- ---------------------------------------------------------------------
SELECT TABLE_SCHEMA, TABLE_NAME
FROM   INFORMATION_SCHEMA.TABLES
WHERE  TABLE_NAME LIKE '%Esquadria%'
ORDER  BY TABLE_NAME;

SELECT COLUMN_NAME
FROM   INFORMATION_SCHEMA.COLUMNS
WHERE  TABLE_NAME = 'Administracao_ParametrosUnidadeNegocio'
  AND  COLUMN_NAME LIKE '%esq%'
ORDER  BY ORDINAL_POSITION;
-- Esperado: a primeira devolve a tabela de esquadrias; a segunda, nenhuma
-- linha (as colunas NAO foram para a tabela antiga).


-- ---------------------------------------------------------------------
-- 1. CEN-39 - a estrutura aceita nulo em todos os campos novos
--    Fonte: CV-1 do card.
--    Importa porque o CT-22 ja mostrou, pela tela, que da para salvar a
--    aba inteira vazia: se alguma coluna for NOT NULL, tela e banco
--    discordam.
-- ---------------------------------------------------------------------
SELECT COLUMN_NAME,
       DATA_TYPE,
       IS_NULLABLE,
       NUMERIC_PRECISION,
       NUMERIC_SCALE,
       CHARACTER_MAXIMUM_LENGTH
FROM   INFORMATION_SCHEMA.COLUMNS
WHERE  TABLE_NAME = 'Administracao_ParametrosUnidadeNegocioEsquadrias'
ORDER  BY ORDINAL_POSITION;
-- Esperado: todos os campos de valor com IS_NULLABLE = YES.
-- (A chave e a coluna da unidade podem ser NO - isso e normal.)
-- Se o nome da tabela na consulta 0 for outro, troque aqui.


-- ---------------------------------------------------------------------
-- 2. CEN-35 - os valores continuam na base depois do ciclo do CT-19
--    Fonte: CT-19, passo 4 ("Conferir no banco os campos de esquadria").
--    A unidade 149 e a REPUBLICA INDUSTRIA DE ESQUADRIAS.
-- ---------------------------------------------------------------------
SELECT *
FROM   Administracao_ParametrosUnidadeNegocioEsquadrias
WHERE  IdUnidadeNegocio = 149;
-- Esperado: UMA linha, com os valores que a tela mostra hoje:
--   margem aluminio 30,00 | acessorios 25,00 | vidros 20,00
--   reserva tecnica 5,00  | espessura da serra 4,00
--   medida minima de sobra 300,00 | perda do perfil 2,00
--   tamanho padrao da barra 6,000 | folga padrao 5,00
--   arredondamento 'C'    | medida de referencia 'C'
-- Se a coluna da unidade tiver outro nome, veja o resultado da consulta 1.


-- ---------------------------------------------------------------------
-- 3. Reforco do CEN-09 (nao estava no plano, mas sai de graca aqui)
--    A L A MASO ME (id 2) foi aberta na aba ESQUADRIAS e fechada sem
--    salvar. Pela tela, os 13 campos vieram vazios.
-- ---------------------------------------------------------------------
SELECT COUNT(*) AS linhas_da_unidade_2
FROM   Administracao_ParametrosUnidadeNegocioEsquadrias
WHERE  IdUnidadeNegocio = 2;
-- Esperado: 0 - abrir a aba sem salvar nao cria linha.
-- Se vier 1, a tela cria registro so de olhar, e isso e achado novo.


-- ---------------------------------------------------------------------
-- 4. CEN-40 - idempotencia do script  >>> ESTE ESCREVE <<<
--    Fonte: CV-1 do card ("script idempotente").
--    E a UNICA parte que altera a base, e e decisao sua.
--
--    Opcao A (sem escrever, e o que eu recomendo): abra o
--    20261222_ParametrosUnidadeNegocioEsquadrias.sql e me diga se cada
--    CREATE / ALTER / INSERT tem guarda de existencia (IF NOT EXISTS,
--    IF COL_LENGTH(...) IS NULL, IF OBJECT_ID(...) IS NULL ou
--    equivalente). Eu registro como leitura de codigo, dizendo que foi
--    leitura e nao execucao.
--
--    Opcao B: rodar o script uma segunda vez na homolog e mandar o que
--    o SSMS devolver. Esperado: termina sem erro e sem duplicar nada.
--    Depois de rodar, repita a consulta 2 e confira que a linha da
--    unidade 149 continua UMA so, com os mesmos valores.
-- ---------------------------------------------------------------------
