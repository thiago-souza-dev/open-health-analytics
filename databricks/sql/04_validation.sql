-- 04 | VALIDATION: if any check fails, the task fails and the job stops
SELECT assert_true(
  (SELECT count(*) FROM workspace.sinasc.bronze_nascidos) > 0,
  'Bronze is empty');

SELECT assert_true(
  (SELECT count(*) FROM workspace.sinasc.silver_nascidos) =
  (SELECT count(*) FROM workspace.sinasc.bronze_nascidos),
  'Silver and Bronze totals do not match');

SELECT assert_true(
  (SELECT sum(nascidos_vivos) FROM workspace.sinasc.gold_indicadores) =
  (SELECT count(*) FROM workspace.sinasc.silver_nascidos),
  'Gold and Silver totals do not match');

SELECT assert_true(
  (SELECT count(*) - count(DISTINCT id_registro) FROM workspace.sinasc.silver_nascidos) = 0,
  'Silver has duplicate records');

SELECT assert_true(
  (SELECT count(*) FROM workspace.sinasc.silver_nascidos WHERE data_nascimento IS NULL) = 0,
  'There are invalid birth dates');

SELECT assert_true(
  (SELECT count(*) FROM workspace.sinasc.vw_indicadores WHERE uf IS NULL) = 0,
  'There are records without a matching state');
