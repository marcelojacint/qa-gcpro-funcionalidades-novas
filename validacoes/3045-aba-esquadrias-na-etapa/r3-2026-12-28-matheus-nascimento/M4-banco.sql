/* ===========================================================================
   M4 — CEN-52 · card 3045 (aba Esquadrias na Etapa) · rodada r3 · 2026-12-28
   Conferência da tabela Producao_EtapaEsquadrias, no banco da HOMOLOG.

   Por que existe: o CV-1 do card falava em três colunas anuláveis em
   Producao_Etapa, mas o dev entregou uma tabela própria, 1 para 1 com a etapa,
   pelo script 20261223_EtapaAcompanhamentoEsquadrias.sql. O cenário está sem
   medir desde a r1 porque, na homolog, quem roda consulta é o testador.

   Como usar: rode o arquivo inteiro (F5) e me devolva a saída das 5 consultas.
   Só LEITURA — nenhuma delas grava, altera ou apaga qualquer coisa.
   A sexta parte é a idempotência, que não é consulta: está no fim, em comentário.
   =========================================================================== */

SET NOCOUNT ON;

/* ---------------------------------------------------------------------------
   1. A tabela existe?
   Esperado: 1 linha, com a data de criação em 23/12/2026 ou perto disso.
   --------------------------------------------------------------------------- */
PRINT '===== 1. A TABELA EXISTE =====';
SELECT  t.name            AS Tabela,
        s.name            AS Esquema,
        t.create_date     AS Criada,
        t.modify_date     AS Alterada
FROM    sys.tables t
JOIN    sys.schemas s ON s.schema_id = t.schema_id
WHERE   t.name = 'Producao_EtapaEsquadrias';


/* ---------------------------------------------------------------------------
   2. Colunas anuláveis  (o ponto do CV-1)
   Esperado: a coluna da ORDEM e a do PESO com AceitaNulo = 'SIM';
             a de MARCADA NA OBRA com 'NAO' (é bit, com valor sempre);
             a chave da etapa com 'NAO'.
   --------------------------------------------------------------------------- */
PRINT '===== 2. COLUNAS E NULABILIDADE =====';
SELECT  c.ORDINAL_POSITION                                   AS Ordem,
        c.COLUMN_NAME                                        AS Coluna,
        c.DATA_TYPE
          + CASE WHEN c.NUMERIC_PRECISION IS NOT NULL
                  AND c.DATA_TYPE IN ('decimal','numeric')
                 THEN '(' + CAST(c.NUMERIC_PRECISION AS VARCHAR(5)) + ','
                          + CAST(c.NUMERIC_SCALE     AS VARCHAR(5)) + ')'
                 ELSE '' END                                 AS Tipo,
        CASE c.IS_NULLABLE WHEN 'YES' THEN 'SIM' ELSE 'NAO' END AS AceitaNulo,
        ISNULL(c.COLUMN_DEFAULT, '(sem default)')            AS ValorPadrao
FROM    INFORMATION_SCHEMA.COLUMNS c
WHERE   c.TABLE_NAME = 'Producao_EtapaEsquadrias'
ORDER BY c.ORDINAL_POSITION;


/* ---------------------------------------------------------------------------
   3. Trigger na tabela
   Esperado: NENHUMA linha. O card pede a tabela sem trigger.
   --------------------------------------------------------------------------- */
PRINT '===== 3. TRIGGERS (o esperado e nenhum) =====';
SELECT  tr.name          AS Trigger_,
        tr.is_disabled   AS Desabilitado,
        tr.create_date   AS Criado
FROM    sys.triggers tr
WHERE   tr.parent_id = OBJECT_ID('dbo.Producao_EtapaEsquadrias');


/* ---------------------------------------------------------------------------
   4. Chave estrangeira para a etapa, com exclusão em cascata
   Esperado: 1 linha, TabelaReferenciada = 'Producao_Etapa'
             e AoExcluir = 'CASCADE'.
   --------------------------------------------------------------------------- */
PRINT '===== 4. CHAVES ESTRANGEIRAS =====';
SELECT  fk.name                                        AS ChaveEstrangeira,
        OBJECT_NAME(fk.parent_object_id)               AS TabelaFilha,
        cp.name                                        AS ColunaFilha,
        OBJECT_NAME(fk.referenced_object_id)           AS TabelaReferenciada,
        cr.name                                        AS ColunaReferenciada,
        fk.delete_referential_action_desc              AS AoExcluir,
        fk.update_referential_action_desc              AS AoAtualizar
FROM    sys.foreign_keys fk
JOIN    sys.foreign_key_columns fkc ON fkc.constraint_object_id = fk.object_id
JOIN    sys.columns cp ON cp.object_id = fkc.parent_object_id
                      AND cp.column_id = fkc.parent_column_id
JOIN    sys.columns cr ON cr.object_id = fkc.referenced_object_id
                      AND cr.column_id = fkc.referenced_column_id
WHERE   fk.parent_object_id = OBJECT_ID('dbo.Producao_EtapaEsquadrias');

/* Chave primária e índices — mostra também se a relação é 1 para 1
   (o esperado é a chave da etapa ser única na tabela).                      */
PRINT '===== 4b. CHAVE PRIMARIA E INDICES =====';
SELECT  i.name            AS Indice,
        i.type_desc       AS Tipo,
        i.is_primary_key  AS EhChavePrimaria,
        i.is_unique       AS Unico,
        STUFF((SELECT ', ' + c2.name
               FROM   sys.index_columns ic2
               JOIN   sys.columns c2 ON c2.object_id = ic2.object_id
                                    AND c2.column_id = ic2.column_id
               WHERE  ic2.object_id = i.object_id
                 AND  ic2.index_id  = i.index_id
               ORDER BY ic2.key_ordinal
               FOR XML PATH('')), 1, 2, '') AS Colunas
FROM    sys.indexes i
WHERE   i.object_id = OBJECT_ID('dbo.Producao_EtapaEsquadrias')
  AND   i.type > 0;


/* ---------------------------------------------------------------------------
   5. Os dados gravados pela tela, para fechar a persistência
   O que a r3 gravou e releu pela tela, nas etapas do grupo da REPUBLICA:
     CORTE            (id 252) — ordem 1, peso 100,00, marcada
     QA ETAPA 3045 A  (id 253) — ordem 2, SEM peso (NULL), marcada
     QA ETAPA 3045 B  (id 254) — ordem 3, SEM peso (NULL), marcada
     QA ETAPA 3045 C  (id 255) — sem ordem (NULL), sem peso (NULL), desmarcada
   Esperado: o banco mostra exatamente isso — em especial o peso e a ordem
             gravados como NULL, e não como 0, que é o ponto do CV-1.
   --------------------------------------------------------------------------- */
PRINT '===== 5. O QUE ESTA GRAVADO (etapas 252 a 255) =====';
SELECT  e.IdEtapa      AS IdEtapa,
        e.NomeEtapa    AS Etapa,
        ee.*
FROM    Producao_Etapa e
LEFT JOIN Producao_EtapaEsquadrias ee
       ON ee.IdEtapa = e.IdEtapa
WHERE   e.IdEtapa IN (252, 253, 254, 255)
ORDER BY e.IdEtapa;

/* Se a coluna de ligação não se chamar IdEtapa, a consulta 2 mostra o nome
   certo — troque nas duas linhas do JOIN e rode de novo só esta parte.      */


/* ===========================================================================
   6. IDEMPOTÊNCIA — não é consulta, é execução; faça por último
   ---------------------------------------------------------------------------
   Rode o 20261223_EtapaAcompanhamentoEsquadrias.sql uma SEGUNDA vez no mesmo
   banco da homolog e me diga o que aconteceu.

   Esperado: termina sem erro e sem mexer no que já existe — o script tem de
             se proteger (IF NOT EXISTS / IF OBJECT_ID(...) IS NULL) antes de
             criar a tabela, a chave estrangeira e os índices.
   Com erro: "There is already an object named 'Producao_EtapaEsquadrias'",
             violação de constraint duplicada, ou qualquer msg 2714 / 1779 /
             2726 — aí o script NÃO é idempotente e o CV-1 falha nesse ponto.

   Se preferir não executar, mande o conteúdo do arquivo que eu leio as
   proteções — mas aí fica um cenário conferido por leitura, não por execução,
   e eu registro isso no relatório.
   =========================================================================== */
