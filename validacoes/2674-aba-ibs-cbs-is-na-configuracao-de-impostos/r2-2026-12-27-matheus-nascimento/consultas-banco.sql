-- =====================================================================
-- Card 2674 - rodada r2 - 2026-12-27 - Matheus Nascimento
-- Banco de HOMOLOGACAO. Apenas SELECT: nada aqui altera dado.
-- Rode bloco a bloco e mande o print de cada resultado.
-- =====================================================================

-- ---------------------------------------------------------------------
-- M1.1 - RF-25: a carga das tabelas oficiais de IS (CEN-73)
-- Esperado pelo dev (24/12): CST_IS = 5 e ClassTrib_IS = 39.
-- As de IBS/CBS sao controle: tem de continuar 18 / 170 / 13 (CEN-60).
-- ---------------------------------------------------------------------
SELECT 'CST_IS'                AS Tabela, COUNT(*) AS Registros FROM dbo.Administracao_CST_IS WITH (NOLOCK)
UNION ALL
SELECT 'ClassTrib_IS',                    COUNT(*) FROM dbo.Administracao_ClassTrib_IS WITH (NOLOCK)
UNION ALL
SELECT 'CST_IBSCBS',                      COUNT(*) FROM dbo.Administracao_CST_IBSCBS WITH (NOLOCK)
UNION ALL
SELECT 'ClassTrib_IBSCBS',                COUNT(*) FROM dbo.Administracao_ClassTrib_IBSCBS WITH (NOLOCK)
UNION ALL
SELECT 'CreditoPresumido_IBSCBS',         COUNT(*) FROM dbo.Administracao_CreditoPresumido_IBSCBS WITH (NOLOCK);

-- ---------------------------------------------------------------------
-- M1.2 - Quais sao os 5 CSTs de IS, e quantas classificacoes cada um tem
-- Esperado: 5 linhas, somando 39 classificacoes. O dev diz que o CST 000
-- tem 7 e o 200 tem 15 (passos 2 e 3 do "Como testar") - CEN-77, CEN-78, CEN-80.
-- ---------------------------------------------------------------------
SELECT  c.Id,
        c.CST,
        c.Descricao,
        COUNT(ct.Id) AS QtdeClassificacoes
FROM dbo.Administracao_CST_IS c WITH (NOLOCK)
LEFT JOIN dbo.Administracao_ClassTrib_IS ct WITH (NOLOCK) ON ct.IdCST = c.Id
GROUP BY c.Id, c.CST, c.Descricao
ORDER BY c.CST;

-- ---------------------------------------------------------------------
-- M1.3 - Todo cClassTribIS comeca pelos digitos do seu CST de IS (CEN-74)
-- Esperado: VAZIO, como a consulta equivalente de IBS/CBS.
-- Se voltar linha, a carga de IS nao segue o padrao da de IBS/CBS.
-- ---------------------------------------------------------------------
SELECT  ct.CodigoClassTrib, c.CST, ct.Nome
FROM dbo.Administracao_ClassTrib_IS ct WITH (NOLOCK)
INNER JOIN dbo.Administracao_CST_IS c WITH (NOLOCK) ON c.Id = ct.IdCST
WHERE LEFT(ct.CodigoClassTrib, 3) <> c.CST;

-- ---------------------------------------------------------------------
-- M1.4 - Classificacao de IS orfa, ou CST de IS sem classificacao (CEN-73)
-- Esperado: as duas contagens em 0. Na carga de IBS/CBS, o CST 220 ficou
-- sem classificacao (CONF-02 da r1) - aqui mede se o IS repetiu o buraco.
-- ---------------------------------------------------------------------
SELECT  (SELECT COUNT(*) FROM dbo.Administracao_ClassTrib_IS ct WITH (NOLOCK)
         WHERE NOT EXISTS (SELECT 1 FROM dbo.Administracao_CST_IS c WITH (NOLOCK) WHERE c.Id = ct.IdCST)) AS ClassTribIS_Orfa,
        (SELECT COUNT(*) FROM dbo.Administracao_CST_IS c WITH (NOLOCK)
         WHERE NOT EXISTS (SELECT 1 FROM dbo.Administracao_ClassTrib_IS ct WITH (NOLOCK) WHERE ct.IdCST = c.Id)) AS CSTIS_SemClassificacao;

-- ---------------------------------------------------------------------
-- M2.1 - As colunas das duas tabelas de IS (CEN-73)
-- Na r1 o dev declarou que elas nasceram "sem FundamentoLegal, vigencia e
-- Ativo". Esta consulta diz se a carga de agora acrescentou algo.
-- ---------------------------------------------------------------------
SELECT  t.name AS Tabela, c.column_id AS Ordem, c.name AS Coluna,
        ty.name AS Tipo, c.max_length, c.precision, c.scale, c.is_nullable
FROM sys.columns c WITH (NOLOCK)
INNER JOIN sys.tables  t  WITH (NOLOCK) ON t.object_id = c.object_id
INNER JOIN sys.types   ty WITH (NOLOCK) ON ty.user_type_id = c.user_type_id
WHERE t.name IN ('Administracao_CST_IS', 'Administracao_ClassTrib_IS')
ORDER BY t.name, c.column_id;

-- ---------------------------------------------------------------------
-- M3.1 - O registro de teste desta rodada, com o bloco de IS gravado
-- (CEN-41, CEN-35, CEN-96). TROQUE 'QA 2674 R2' se eu usar outra natureza;
-- eu aviso no chat qual registro criei.
-- Esperado: uma linha, com CSTIS, ClassificacaoTributariaIS, AliquotaIS,
-- AdRemIS = 1234.5678 e UnidadeTributavelIS preenchidos, e TributaIS = 1.
-- ---------------------------------------------------------------------
SELECT  ci.IdConfiguracaoImposto, ci.ReformaTributaria, cf.CFOP, ci.NaturezaOperacao,
        rt.TributaIS, rt.CSTIS, rt.ClassificacaoTributariaIS, rt.AliquotaIS,
        rt.AdRemIS, rt.UnidadeTributavelIS,
        rt.CST, rt.ClassificacaoTributaria,
        rt.AliquotaEstadualIBS, rt.AliquotaMunicipalIBS, rt.AliquotaCBS,
        rt.AdRemIBS, rt.UnidadeTributavelIBS, rt.AdRemCBS, rt.UnidadeTributavelCBS
FROM dbo.Faturamento_ConfiguracaoImposto ci WITH (NOLOCK)
LEFT JOIN dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria rt WITH (NOLOCK)
       ON rt.IdConfiguracaoImposto = ci.IdConfiguracaoImposto
LEFT JOIN dbo.Administracao_CFOP cf WITH (NOLOCK)
       ON cf.IdCFOP = ci.IdCFOP
WHERE ci.NaturezaOperacao LIKE 'QA 2674%';

-- ---------------------------------------------------------------------
-- M3.2 - RF-24: desmarcar "Tributa IS" limpa os campos de IS? (CEN-48)
-- Rode DEPOIS que eu avisar que desmarquei e salvei no registro de teste.
-- Esperado (card, RF-24): TributaIS = 0 e os cinco campos de IS em NULL.
-- O que o dev entregou na r1 era o oposto (mantem os campos) - CONF-06.
-- Esta e a unica consulta que decide, porque a tela nao mostra o que sobrou.
-- ---------------------------------------------------------------------
SELECT  rt.IdConfiguracaoImposto, rt.TributaIS,
        rt.CSTIS, rt.ClassificacaoTributariaIS, rt.AliquotaIS,
        rt.AdRemIS, rt.UnidadeTributavelIS
FROM dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria rt WITH (NOLOCK)
INNER JOIN dbo.Faturamento_ConfiguracaoImposto ci WITH (NOLOCK)
       ON ci.IdConfiguracaoImposto = rt.IdConfiguracaoImposto
WHERE ci.NaturezaOperacao LIKE 'QA 2674%';

-- ---------------------------------------------------------------------
-- M4.1 - SELECT no 4 do card: flag x tabela de reforma (CEN-71)
-- Esperado pelo card: VAZIO. Na r1 ficou vazio, mas a base so tinha uma
-- configuracao de reforma - o instrumento varre pouco. Rode ao fim da rodada.
-- ---------------------------------------------------------------------
SELECT  ci.IdConfiguracaoImposto, ci.IdCFOP, ci.ReformaTributaria,
        CASE WHEN rt.Id IS NULL THEN 'sem registro' ELSE 'com registro' END AS Reforma
FROM dbo.Faturamento_ConfiguracaoImposto ci WITH (NOLOCK)
LEFT JOIN dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria rt WITH (NOLOCK)
       ON rt.IdConfiguracaoImposto = ci.IdConfiguracaoImposto
WHERE (ci.ReformaTributaria = 1 AND rt.Id IS NULL)
   OR (ci.ReformaTributaria = 0 AND rt.Id IS NOT NULL);

-- ---------------------------------------------------------------------
-- M4.2 - Linha de reforma orfa, e o retrato da tabela inteira (CEN-55)
-- Esperado: Orfas = 0. A segunda consulta mostra quantas linhas vivas ha,
-- para saber o quanto o M4.1 realmente varre.
-- ---------------------------------------------------------------------
SELECT COUNT(*) AS LinhasDeReformaOrfas
FROM dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria rt WITH (NOLOCK)
WHERE NOT EXISTS (SELECT 1 FROM dbo.Faturamento_ConfiguracaoImposto ci WITH (NOLOCK)
                  WHERE ci.IdConfiguracaoImposto = rt.IdConfiguracaoImposto);

SELECT  rt.Id, rt.IdConfiguracaoImposto, ci.ReformaTributaria, rt.TributaIS,
        rt.CST, rt.ClassificacaoTributaria, rt.CSTIS, rt.ClassificacaoTributariaIS
FROM dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria rt WITH (NOLOCK)
LEFT JOIN dbo.Faturamento_ConfiguracaoImposto ci WITH (NOLOCK)
       ON ci.IdConfiguracaoImposto = rt.IdConfiguracaoImposto
ORDER BY rt.Id;

-- ---------------------------------------------------------------------
-- M2.2 - As colunas novas na tabela de reforma (CEN-64, CEN-65, CEN-66, CEN-68)
-- Esperado: CSTIS VARCHAR(10), ClassificacaoTributariaIS VARCHAR(10),
-- AliquotaIS DECIMAL(5,2), AdRemIS DECIMAL(15,4), UnidadeTributavelIS,
-- TributaIS BIT, e AdRemIBS/AdRemCBS tambem DECIMAL(15,4).
-- Atencao em max_length de VARCHAR: vem em bytes; NVARCHAR vem no dobro.
-- ---------------------------------------------------------------------
SELECT  c.column_id AS Ordem, c.name AS Coluna, ty.name AS Tipo,
        c.max_length, c.precision, c.scale, c.is_nullable,
        OBJECT_DEFINITION(c.default_object_id) AS ValorPadrao
FROM sys.columns c WITH (NOLOCK)
INNER JOIN sys.tables t  WITH (NOLOCK) ON t.object_id = c.object_id
INNER JOIN sys.types  ty WITH (NOLOCK) ON ty.user_type_id = c.user_type_id
WHERE t.name = 'Faturamento_ConfiguracaoImposto_ReformaTributaria'
ORDER BY c.column_id;

-- ---------------------------------------------------------------------
-- M2.3 - CHECK constraints da tabela de reforma (CEN-65)
-- Esperado: NENHUM check citando AdRem com teto de 100. O card (CA-16,
-- CT-12, RN-11) diz que ad rem acima de R$ 100,00 e valor valido; na tela
-- os tres campos aceitaram 1234,5678 e releram igual (CEN-96).
-- ---------------------------------------------------------------------
SELECT  cc.name AS Constraint_, cc.definition
FROM sys.check_constraints cc WITH (NOLOCK)
INNER JOIN sys.tables t WITH (NOLOCK) ON t.object_id = cc.parent_object_id
WHERE t.name IN ('Faturamento_ConfiguracaoImposto_ReformaTributaria',
                 'Faturamento_ConfiguracaoImposto')
ORDER BY t.name, cc.name;

-- ---------------------------------------------------------------------
-- M2.4 - Indices da tabela de reforma (CEN-68)
-- Esperado: existir o unico UQ_FCIRT_IdConfiguracaoImposto sobre
-- IdConfiguracaoImposto - e o que impede duas linhas de reforma para a
-- mesma configuracao.
-- ---------------------------------------------------------------------
SELECT  i.name AS Indice, i.type_desc, i.is_unique, i.is_primary_key,
        STUFF((SELECT ', ' + c2.name
               FROM sys.index_columns ic2 WITH (NOLOCK)
               INNER JOIN sys.columns c2 WITH (NOLOCK)
                       ON c2.object_id = ic2.object_id AND c2.column_id = ic2.column_id
               WHERE ic2.object_id = i.object_id AND ic2.index_id = i.index_id
               ORDER BY ic2.key_ordinal
               FOR XML PATH('')), 1, 2, '') AS Colunas
FROM sys.indexes i WITH (NOLOCK)
INNER JOIN sys.tables t WITH (NOLOCK) ON t.object_id = i.object_id
WHERE t.name = 'Faturamento_ConfiguracaoImposto_ReformaTributaria'
  AND i.type > 0
ORDER BY i.name;

-- ---------------------------------------------------------------------
-- M2.5 - Chaves estrangeiras (CEN-67, CEN-69)
-- Esperado: a FK de Administracao_ClassTrib_IS.IdCST -> Administracao_CST_IS.Id;
-- e, na tabela de reforma, as FKs antigas no lugar, com a regra de DELETE
-- (CASCADE e o que faz o CEN-55 passar).
-- ---------------------------------------------------------------------
SELECT  fk.name AS FK, tp.name AS TabelaFilha, cp.name AS ColunaFilha,
        tr.name AS TabelaPai,  cr.name AS ColunaPai,
        fk.delete_referential_action_desc AS AoExcluir
FROM sys.foreign_keys fk WITH (NOLOCK)
INNER JOIN sys.foreign_key_columns fkc WITH (NOLOCK) ON fkc.constraint_object_id = fk.object_id
INNER JOIN sys.tables  tp WITH (NOLOCK) ON tp.object_id = fkc.parent_object_id
INNER JOIN sys.columns cp WITH (NOLOCK) ON cp.object_id = fkc.parent_object_id  AND cp.column_id = fkc.parent_column_id
INNER JOIN sys.tables  tr WITH (NOLOCK) ON tr.object_id = fkc.referenced_object_id
INNER JOIN sys.columns cr WITH (NOLOCK) ON cr.object_id = fkc.referenced_object_id AND cr.column_id = fkc.referenced_column_id
WHERE tp.name IN ('Faturamento_ConfiguracaoImposto_ReformaTributaria',
                  'Administracao_ClassTrib_IS', 'Administracao_ClassTrib_IBSCBS')
ORDER BY tp.name, fk.name;

-- ---------------------------------------------------------------------
-- M5 - A carga roda duas vezes sem duplicar (CEN-63)
-- NAO e consulta: e rodar o script de carga das tabelas de IS uma segunda
-- vez, no mesmo banco. Antes, rode M1.1 e guarde as contagens; depois de
-- rodar o script, rode M1.1 de novo e compare. Esperado: mesmas contagens.
-- Faca so se o script estiver a mao e for seguro repetir em homologacao -
-- se tiver duvida, pule: o cenario fica NAO VERIFICADO.
-- Para conferir que os Ids nao mudaram:
-- ---------------------------------------------------------------------
SELECT MIN(Id) AS MenorId, MAX(Id) AS MaiorId, COUNT(*) AS Registros
FROM dbo.Administracao_CST_IS WITH (NOLOCK);

SELECT MIN(Id) AS MenorId, MAX(Id) AS MaiorId, COUNT(*) AS Registros
FROM dbo.Administracao_ClassTrib_IS WITH (NOLOCK);

-- ---------------------------------------------------------------------
-- M6 - O script de migracao roda duas vezes sem erro (CEN-70)
-- NAO e consulta, e vale a mesma ressalva do M5: so se o script estiver a
-- mao. Depois da segunda execucao, rode de novo M2.2, M2.3, M2.4 e M2.5 e
-- compare com o primeiro resultado - tem de sair identico.
-- ---------------------------------------------------------------------

-- ---------------------------------------------------------------------
-- M1.5 - SELECT no 2 do card (RN-02), na tabela de IBS/CBS (CEN-61)
-- Faltou na primeira entrega deste arquivo: o M1.3 cobre so a tabela de
-- IS. Este e o SELECT que o card escreve, sobre ClassTrib_IBSCBS.
-- Esperado: VAZIO.
-- ---------------------------------------------------------------------
SELECT  ct.CodigoClassTrib, c.CST, ct.Nome
FROM dbo.Administracao_ClassTrib_IBSCBS ct WITH (NOLOCK)
INNER JOIN dbo.Administracao_CST_IBSCBS c WITH (NOLOCK) ON c.Id = ct.IdCST
WHERE LEFT(ct.CodigoClassTrib, 3) <> c.CST;
