/*
Documentação
Arquivo Fonte.....: 20261223_EtapaAcompanhamentoEsquadrias.sql
Objetivo..........: Cria a tabela complementar da Etapa com a ordem, o peso e a marcação de obra do acompanhamento (#3045)
Autor.............: Rodrigo Diniz
Data..............: 23/12/2026
Obs...............: Script idempotente. Espelha Database/Tables/Producao/Producao_EtapaEsquadrias.sql.
                    A primeira versão deste script criava as colunas direto em Producao_Etapa;
                    o primeiro bloco as remove onde já tiverem sido criadas (homologação). Onde não existirem, não faz nada.
                    PesoAcompanhamento em percentual (0 a 100). Etapa sem peso não entra no painel de andamento.
                    MarcadaObra: 1 = marcada à mão na tela de Acompanhamento, 0 = marcada pela Baixa da Ficha.
                    A exclusão em cascata mantém funcionando a exclusão de Etapa, no sistema novo e no legado.
*/

IF COL_LENGTH('dbo.Producao_Etapa', 'OrdemAcompanhamento') IS NOT NULL
    ALTER TABLE [dbo].[Producao_Etapa] DROP COLUMN [OrdemAcompanhamento]
GO

IF COL_LENGTH('dbo.Producao_Etapa', 'PesoAcompanhamento') IS NOT NULL
    ALTER TABLE [dbo].[Producao_Etapa] DROP COLUMN [PesoAcompanhamento]
GO

IF COL_LENGTH('dbo.Producao_Etapa', 'MarcadaObra') IS NOT NULL
    ALTER TABLE [dbo].[Producao_Etapa] DROP COLUMN [MarcadaObra]
GO

IF OBJECT_ID('dbo.Producao_EtapaEsquadrias', 'U') IS NULL
BEGIN
    CREATE TABLE [dbo].[Producao_EtapaEsquadrias] (
        [IdEtapa]                  INT            NOT NULL,
        [OrdemAcompanhamento]      SMALLINT       NULL,
        [PesoAcompanhamento]       DECIMAL (5, 2) NULL,
        [MarcadaObra]              BIT            NOT NULL,
        [IdUsuarioCadastro]        INT            NOT NULL,
        [DataCadastro]             DATETIME       NOT NULL,
        [IdUsuarioUltimaAlteracao] INT            NULL,
        [DataUltimaAlteracao]      DATETIME       NULL,
        CONSTRAINT [Producao_EtapaEsquadrias_PK] PRIMARY KEY CLUSTERED ([IdEtapa] ASC),
        CONSTRAINT [Producao_Etapa_Producao_EtapaEsquadrias_FK1] FOREIGN KEY ([IdEtapa]) REFERENCES [dbo].[Producao_Etapa] ([IdEtapa]) ON DELETE CASCADE
    )
END
GO
