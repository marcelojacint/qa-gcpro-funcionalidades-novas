/* =====================================================================
   Card 2674 — [Faturamento] Configurações de Impostos — aba IBS / CBS / IS
   rodada r1-2026-12-23-matheus-nascimento

   Banco: HOMOLOGAÇÃO do GCPro. Rodar na ordem.
   M1 e M2 só consultam. M4 consulta (depois dos testes de tela).
   M5 e M6 executam script (pedem OK antes).
   ===================================================================== */


/* ---------------------------------------------------------------------
   M1 — Tabelas oficiais de CST, cClassTrib e crédito presumido (só leitura)
   Cobre CEN-60, CEN-61, CEN-62 e a primeira leitura do CEN-71.
   --------------------------------------------------------------------- */

-- M1.1 — SELECT nº 1 do card: contagem das tabelas de apoio
--        (CEN-60: esperado 18 CSTs, 170 cClassTrib, 13 créditos presumidos)
--        ATENÇÃO (CONF-04): a lupa da tela mostra só 10 créditos presumidos — os códigos
--        1,2,3,4,7,8,10,11,12,13; faltam o 5, o 6 e o 9. Se esta contagem der 13, o que
--        filtra é a consulta da lupa; se der 10, a carga é que veio incompleta.
SELECT 'CST_IBSCBS'        AS Tabela, COUNT(*) AS Registros FROM dbo.Administracao_CST_IBSCBS WITH (NOLOCK)
UNION ALL
SELECT 'ClassTrib_IBSCBS',           COUNT(*) FROM dbo.Administracao_ClassTrib_IBSCBS WITH (NOLOCK)
UNION ALL
SELECT 'CreditoPresumido_IBSCBS',    COUNT(*) FROM dbo.Administracao_CreditoPresumido_IBSCBS WITH (NOLOCK)
UNION ALL
SELECT 'CST_IS',                     COUNT(*) FROM dbo.Administracao_CST_IS WITH (NOLOCK)
UNION ALL
SELECT 'ClassTrib_IS',               COUNT(*) FROM dbo.Administracao_ClassTrib_IS WITH (NOLOCK);
-- CEN-62: as duas últimas devem voltar 0 (a SEFAZ não publicou as tabelas de IS)

-- M1.2 — SELECT nº 2 do card (RN-02): todo cClassTrib começa pelos dígitos do seu CST
--        (CEN-61: esperado VAZIO)
SELECT  ct.CodigoClassTrib, c.CST, ct.Nome
FROM    dbo.Administracao_ClassTrib_IBSCBS ct WITH (NOLOCK)
INNER JOIN dbo.Administracao_CST_IBSCBS c WITH (NOLOCK) ON c.Id = ct.IdCST
WHERE   LEFT(ct.CodigoClassTrib, 3) <> c.CST;

-- M1.3 — os 18 CSTs, para conferir com a planilha oficial (CEN-08 e CEN-60)
SELECT  Id, CST, Descricao
FROM    dbo.Administracao_CST_IBSCBS WITH (NOLOCK)
ORDER BY CST;

-- M1.4 — cClassTrib sem CST, e CST sem nenhum cClassTrib (CEN-13 e CEN-60)
SELECT  'ClassTrib sem IdCST' AS Problema, COUNT(*) AS Qtd
FROM    dbo.Administracao_ClassTrib_IBSCBS WITH (NOLOCK) WHERE IdCST IS NULL
UNION ALL
SELECT  'CST sem ClassTrib',              COUNT(*)
FROM    dbo.Administracao_CST_IBSCBS c WITH (NOLOCK)
WHERE   NOT EXISTS (SELECT 1 FROM dbo.Administracao_ClassTrib_IBSCBS ct WITH (NOLOCK) WHERE ct.IdCST = c.Id);

-- M1.5 — SELECT nº 4 do card: inconsistência entre a flag e a tabela de reforma
--        (CEN-71: o card diz "deve voltar vazio"; o dev declarou que NÃO volta)
SELECT  ci.IdConfiguracaoImposto, ci.IdCFOP, ci.ReformaTributaria,
        CASE WHEN rt.Id IS NULL THEN 'sem registro' ELSE 'com registro' END AS Reforma
FROM    dbo.Faturamento_ConfiguracaoImposto ci WITH (NOLOCK)
LEFT JOIN dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria rt WITH (NOLOCK)
       ON rt.IdConfiguracaoImposto = ci.IdConfiguracaoImposto
WHERE  (ci.ReformaTributaria = 1 AND rt.Id IS NULL)
    OR (ci.ReformaTributaria = 0 AND rt.Id IS NOT NULL);


/* ---------------------------------------------------------------------
   M2 — Estrutura da tabela de reforma e das tabelas de IS (só leitura)
   Cobre CEN-64 a CEN-69.
   --------------------------------------------------------------------- */

-- M2.1 — colunas da tabela de reforma: existência, tipo, precisão, escala
--        (CEN-64, CEN-65, CEN-66, CEN-68, CEN-69)
SELECT  c.column_id AS ordem, c.name AS coluna, t.name AS tipo,
        c.max_length, c.precision, c.scale, c.is_nullable,
        OBJECT_DEFINITION(c.default_object_id) AS valor_padrao
FROM    sys.columns c
JOIN    sys.types   t ON t.user_type_id = c.user_type_id
WHERE   c.object_id = OBJECT_ID('dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria')
ORDER BY c.column_id;
-- Esperado (CEN-64): CSTIS varchar(10), ClassificacaoTributariaIS varchar(10),
--   AliquotaIS decimal(5,2), AdRemIS decimal(15,4), UnidadeTributavelIS varchar(6)
-- Esperado (CEN-65): AdRemIBS e AdRemCBS decimal(15,4)
-- Esperado (CEN-66): UnidadeTributavelIBS e UnidadeTributavelCBS presentes
-- Esperado (CEN-68): TributaIS bit, padrão 0

-- M2.2 — todos os check constraints da tabela (CEN-65 e CEN-69)
--        Esperado: NENHUM citando AdRem* com teto de 100
SELECT  name AS restricao, definition
FROM    sys.check_constraints WITH (NOLOCK)
WHERE   parent_object_id = OBJECT_ID('dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria')
ORDER BY name;

-- M2.3 — chaves estrangeiras e regra de exclusão (CEN-69, RN-07)
SELECT  fk.name AS fk, OBJECT_NAME(fk.referenced_object_id) AS tabela_referida,
        fk.delete_referential_action_desc AS ao_excluir
FROM    sys.foreign_keys fk WITH (NOLOCK)
WHERE   fk.parent_object_id = OBJECT_ID('dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria');
-- Esperado: 3 FKs, com CASCADE em IdConfiguracaoImposto e em IdCFOP

-- M2.4 — índices da tabela (CEN-68: o índice único UQ_FCIRT_IdConfiguracaoImposto)
SELECT  i.name AS indice, i.is_unique, i.type_desc,
        STUFF((SELECT ', ' + c.name
               FROM sys.index_columns ic
               JOIN sys.columns c ON c.object_id = ic.object_id AND c.column_id = ic.column_id
               WHERE ic.object_id = i.object_id AND ic.index_id = i.index_id
               ORDER BY ic.key_ordinal FOR XML PATH('')), 1, 2, '') AS colunas
FROM    sys.indexes i WITH (NOLOCK)
WHERE   i.object_id = OBJECT_ID('dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria')
  AND   i.type > 0;

-- M2.5 — estrutura das duas tabelas de IS e a FK entre elas (CEN-67)
SELECT  OBJECT_NAME(c.object_id) AS tabela, c.name AS coluna, t.name AS tipo,
        c.max_length, c.is_nullable
FROM    sys.columns c
JOIN    sys.types   t ON t.user_type_id = c.user_type_id
WHERE   c.object_id IN (OBJECT_ID('dbo.Administracao_CST_IS'),
                        OBJECT_ID('dbo.Administracao_ClassTrib_IS'))
ORDER BY tabela, c.column_id;

SELECT  fk.name AS fk, OBJECT_NAME(fk.parent_object_id) AS de,
        OBJECT_NAME(fk.referenced_object_id) AS para
FROM    sys.foreign_keys fk WITH (NOLOCK)
WHERE   fk.parent_object_id = OBJECT_ID('dbo.Administracao_ClassTrib_IS');
-- Esperado (CEN-67): a FK de ClassTrib_IS.IdCST para CST_IS.Id

-- M2.6 — a SP de gravação e seus parâmetros (CEN-37, CEN-41 — contexto)
SELECT  p.name AS parametro, t.name AS tipo, p.precision, p.scale
FROM    sys.parameters p WITH (NOLOCK)
JOIN    sys.types t ON t.user_type_id = p.user_type_id
WHERE   p.object_id = OBJECT_ID('dbo.SP_SalvarConfiguracaoImposto_ReformaTributaria')
ORDER BY p.parameter_id;
-- Esperado: @AdRemIBS, @AdRemCBS e @AdRemIS em decimal(15,4); @ReformaTributaria e @TributaIS presentes


/* ---------------------------------------------------------------------
   M3 — Massa: achar a configuração de teste (só leitura)
   Serve de apoio aos testes de tela. Rodar antes de CEN-38.
   --------------------------------------------------------------------- */

-- M3.1 — configurações por unidade e quantas já têm reforma (SELECT nº 3 do card)
SELECT  un.Sigla,
        COUNT(*)                                                  AS TotalConfiguracoes,
        SUM(CASE WHEN ci.ReformaTributaria = 1 THEN 1 ELSE 0 END)  AS ComReforma,
        SUM(CASE WHEN ci.Ativo = 1 THEN 1 ELSE 0 END)              AS Ativas
FROM    dbo.Faturamento_ConfiguracaoImposto ci WITH (NOLOCK)
INNER JOIN dbo.Administracao_UnidadeNegocio un WITH (NOLOCK)
        ON un.IdUnidadeNegocio = ci.IdUnidadeNegocio
GROUP BY un.Sigla
ORDER BY TotalConfiguracoes DESC;

-- M3.2 — o registro de reforma que o dev diz existir em homologação (CEN-71)
SELECT  rt.*, ci.ReformaTributaria, ci.IdCFOP
FROM    dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria rt WITH (NOLOCK)
INNER JOIN dbo.Faturamento_ConfiguracaoImposto ci WITH (NOLOCK)
        ON ci.IdConfiguracaoImposto = rt.IdConfiguracaoImposto;


/* ---------------------------------------------------------------------
   M4 — Depois dos testes de tela (só leitura)
   Cobre CEN-55, CEN-71 e o CONF-06.
   Os testes de gravação JÁ FORAM FEITOS (2026-12-23): o registro de teste
   era o id 796 (CFOP 5401, natureza "QA 2674") e foi EXCLUÍDO no fim, pelo
   próprio CT-07. Então o M4 agora mede o que sobrou depois da exclusão.
   --------------------------------------------------------------------- */

-- M4.1 — o registro de teste não pode ter sobrado em lugar nenhum (CEN-54, CEN-55)
--        Esperado: VAZIO nas duas consultas. Se a segunda voltar linha, o CASCADE falhou
--        e sobrou registro de reforma órfão.
SELECT  ci.IdConfiguracaoImposto, ci.IdCFOP, ci.DescricaoNaturezaOperacao
FROM    dbo.Faturamento_ConfiguracaoImposto ci WITH (NOLOCK)
WHERE   ci.DescricaoNaturezaOperacao LIKE '%QA 2674%';

SELECT  rt.*
FROM    dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria rt WITH (NOLOCK)
WHERE   rt.IdConfiguracaoImposto = 796;

-- M4.2 — CONF-06: desligar a reforma apaga a linha ou só muda a flag? (CEN-47, CEN-48, CEN-71)
--        Pela tela já se sabe que NÃO apaga: ao remarcar o checkbox, todos os valores voltaram.
--        Esta consulta mostra quantas configurações estão com a flag em 0 e ainda têm linha
--        na tabela de reforma. O card (RF-15) espera zero; o dev diz que é proposital.
SELECT  COUNT(*) AS ConfiguracoesComFlag0EComLinhaDeReforma
FROM    dbo.Faturamento_ConfiguracaoImposto ci WITH (NOLOCK)
INNER JOIN dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria rt WITH (NOLOCK)
        ON rt.IdConfiguracaoImposto = ci.IdConfiguracaoImposto
WHERE   ci.ReformaTributaria = 0;

-- M4.3 — CONF-06, parte do IS (RF-24): nas linhas que sobraram com TributaIS = 0,
--        os campos de IS estão zerados ou guardaram valor antigo?
SELECT  rt.IdConfiguracaoImposto, rt.TributaIS, rt.CSTIS,
        rt.ClassificacaoTributariaIS, rt.AliquotaIS, rt.AdRemIS, rt.UnidadeTributavelIS
FROM    dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria rt WITH (NOLOCK)
WHERE   rt.TributaIS = 0
  AND  (rt.CSTIS IS NOT NULL OR rt.AliquotaIS <> 0 OR rt.AdRemIS <> 0
        OR rt.UnidadeTributavelIS IS NOT NULL);
-- Esperado pelo card (RF-24): vazio — desmarcar "Tributa IS" limpa os campos.

-- M4.4 — varredura geral de órfãos na tabela de reforma (CEN-55)
SELECT  rt.Id, rt.IdConfiguracaoImposto
FROM    dbo.Faturamento_ConfiguracaoImposto_ReformaTributaria rt WITH (NOLOCK)
WHERE   NOT EXISTS (SELECT 1 FROM dbo.Faturamento_ConfiguracaoImposto ci WITH (NOLOCK)
                    WHERE ci.IdConfiguracaoImposto = rt.IdConfiguracaoImposto);
-- Esperado: vazio (o CASCADE levou o registro junto)


/* ---------------------------------------------------------------------
   M5 — Idempotência da CARGA (executa script — pedir OK antes)
   Cobre CEN-63. Rodar o script 20261123_CargaTabelasOficiaisIbsCbs.sql
   de novo e repetir o M1.1 e o M1.3, comparando contagens e Ids.
   --------------------------------------------------------------------- */

/* ---------------------------------------------------------------------
   M6 — Idempotência da MIGRAÇÃO (executa DDL — pedir OK antes)
   Cobre CEN-70. Rodar de novo o 20261124_ReformaTributariaImpostoSeletivoAdRem.sql
   e o 20261124_ReformaTributariaMarcarSemApagar.sql, e repetir o M2.
   --------------------------------------------------------------------- */
