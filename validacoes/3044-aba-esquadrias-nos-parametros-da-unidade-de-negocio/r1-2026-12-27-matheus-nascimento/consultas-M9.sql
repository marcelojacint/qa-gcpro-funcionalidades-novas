-- =====================================================================
-- Card 3044 - M9: CEN-40, idempotencia do script
-- Rodar na base de HOMOLOGACAO, pelo SSMS.
-- A consulta 1 e SO LEITURA. O passo do meio EXECUTA o script.
-- =====================================================================


-- ---------------------------------------------------------------------
-- 1. ANTES - o retrato da tabela
--    Guarde este print: e com ele que o depois vai ser comparado.
-- ---------------------------------------------------------------------
SELECT IdParametroUnidadeNegocio,
       MargemLucroAluminio, MargemLucroAcessorio, MargemLucroVidro,
       ReservaTecnica, EspessuraSerra, MedidaMinimaSobra,
       PerdaPerfilBarra, FolgaPadrao, TamanhoPadraoBarra,
       ArredondamentoQuantidade, MedidaReferencia,
       IdUsuarioUltimaAlteracao, DataUltimaAlteracao
FROM   Administracao_ParametrosUnidadeNegocioEsquadrias
ORDER  BY IdParametroUnidadeNegocio;
-- Esperado: DUAS linhas - a 119 (todos os valores nulos) e a 152
-- (30.00 / 25.00 / 20.00 / 5.00 / 4.00 / 300.00 / 2.00 / 5.00 / 6.000,
--  'C', 'C', usuario 1357, 2026-12-28 08:53:45).


-- ---------------------------------------------------------------------
-- 2. EXECUTAR o script  >>> ESTE ESCREVE <<<
--    Abra o 20261222_ParametrosUnidadeNegocioEsquadrias.sql no SSMS,
--    confirme que a conexao e a de HOMOLOGACAO e execute (F5).
--    Nao e preciso colar nada aqui: rode o arquivo como ele esta.
--    Esperado: "Comandos concluidos com exito.", sem erro de objeto
--    ja existente e sem erro de coluna inexistente.
-- ---------------------------------------------------------------------


-- ---------------------------------------------------------------------
-- 3. DEPOIS - o mesmo retrato
--    Rode de novo a consulta 1 (role para cima e aperte F5 nela).
--    Esperado: as MESMAS duas linhas, com os mesmos valores e a mesma
--    DataUltimaAlteracao. Qualquer linha a mais, qualquer valor que
--    tenha virado nulo ou qualquer data que tenha mudado e achado novo.
-- ---------------------------------------------------------------------
