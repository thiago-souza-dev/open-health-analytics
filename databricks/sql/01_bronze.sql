-- 01 | BRONZE: data exactly as it came from the source, all columns as text
-- (keeps leading zeros in codes and dates)
CREATE OR REPLACE TABLE workspace.sinasc.bronze_nascidos AS
SELECT *, current_timestamp() AS carregado_em
FROM read_files('/Volumes/workspace/sinasc/arquivos/SINASC_2024.csv',
  format => 'csv', sep => ';', header => true, inferColumnTypes => false);

CREATE OR REPLACE TABLE workspace.sinasc.dim_estado AS
SELECT cod_uf, uf, nome_uf, regiao
FROM read_files('/Volumes/workspace/sinasc/arquivos/estados.csv',
  format => 'csv', sep => ';', header => true, inferColumnTypes => false);
