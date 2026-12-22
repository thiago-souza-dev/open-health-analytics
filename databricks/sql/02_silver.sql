-- 02 | SILVER: correct data types, decoded values and one indicator flag per record
-- Rule: unknown or empty values become NULL and stay out of the denominator
CREATE OR REPLACE TABLE workspace.sinasc.silver_nascidos AS
SELECT
  CAST(contador AS BIGINT)                AS id_registro,
  try_to_date(DTNASC, 'ddMMyyyy')         AS data_nascimento,
  CODMUNRES                               AS cod_mun_residencia,
  left(CODMUNRES, 2)                      AS cod_uf_residencia,
  CODMUNNASC                              AS cod_mun_nascimento,
  CODESTAB                                AS cnes,
  try_cast(nullif(IDADEMAE, '99') AS INT) AS idade_mae,
  try_cast(PESO AS INT)                   AS peso_gramas,
  CASE SEXO WHEN '1' THEN 'Masculino' WHEN '2' THEN 'Feminino' END AS sexo,
  CASE PARTO WHEN '1' THEN 'Vaginal' WHEN '2' THEN 'Cesáreo' END   AS tipo_parto,
  CASE CONSULTAS WHEN '1' THEN 'Nenhuma' WHEN '2' THEN '1 a 3'
                 WHEN '3' THEN '4 a 6'   WHEN '4' THEN '7 ou mais' END AS consultas_pre_natal,
  CASE GESTACAO WHEN '1' THEN 'Menos de 22' WHEN '2' THEN '22 a 27'
                WHEN '3' THEN '28 a 31'     WHEN '4' THEN '32 a 36'
                WHEN '5' THEN '37 a 41'     WHEN '6' THEN '42 ou mais' END AS semanas_gestacao,
  CASE WHEN PARTO IN ('1','2') THEN int(PARTO = '2') END                 AS fl_cesarea,
  CASE WHEN CONSULTAS IN ('1','2','3','4') THEN int(CONSULTAS = '4') END AS fl_pre_natal_7,
  CASE WHEN GESTACAO IN ('1','2','3','4','5','6')
       THEN int(GESTACAO IN ('1','2','3','4')) END                       AS fl_prematuro,
  int(try_cast(PESO AS INT) < 2500)                                      AS fl_baixo_peso,
  int(try_cast(nullif(IDADEMAE, '99') AS INT) < 20)                      AS fl_mae_adolescente
FROM workspace.sinasc.bronze_nascidos;
