-- 03 | GOLD: indicators by municipality and month
-- Stores numerators and denominators, so percentages are never averaged
CREATE OR REPLACE TABLE workspace.sinasc.gold_indicadores AS
SELECT
  cod_uf_residencia, cod_mun_residencia,
  trunc(data_nascimento, 'MM') AS mes,
  count(*) AS nascidos_vivos,
  sum(fl_cesarea)         AS cesareas,          count(fl_cesarea)         AS den_parto,
  sum(fl_pre_natal_7)     AS pre_natal_7,       count(fl_pre_natal_7)     AS den_pre_natal,
  sum(fl_prematuro)       AS prematuros,        count(fl_prematuro)       AS den_gestacao,
  sum(fl_baixo_peso)      AS baixo_peso,        count(fl_baixo_peso)      AS den_peso,
  sum(fl_mae_adolescente) AS maes_adolescentes, count(fl_mae_adolescente) AS den_idade
FROM workspace.sinasc.silver_nascidos
GROUP BY ALL;
