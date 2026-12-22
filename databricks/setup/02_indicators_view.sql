-- Run once, after the first Bronze, Silver and Gold load.
-- The dashboard and the Genie agent read this view.
-- Column comments are in Portuguese because the Genie agent answers in Portuguese.
CREATE OR REPLACE VIEW workspace.sinasc.vw_indicadores (
  uf COMMENT 'Sigla da UF de residência da mãe',
  nome_uf COMMENT 'Nome do estado de residência da mãe',
  regiao COMMENT 'Região do Brasil: Norte, Nordeste, Sudeste, Sul ou Centro-Oeste',
  cod_mun_residencia COMMENT 'Código IBGE (6 dígitos) do município de residência da mãe',
  mes COMMENT 'Primeiro dia do mês de nascimento',
  nascidos_vivos COMMENT 'Total de nascidos vivos',
  cesareas COMMENT 'Partos cesáreos. Percentual = SUM(cesareas)/SUM(den_parto)',
  den_parto COMMENT 'Nascidos com tipo de parto informado',
  pre_natal_7 COMMENT 'Mães com 7 ou mais consultas. Percentual = SUM(pre_natal_7)/SUM(den_pre_natal)',
  den_pre_natal COMMENT 'Nascidos com número de consultas informado',
  prematuros COMMENT 'Menos de 37 semanas. Percentual = SUM(prematuros)/SUM(den_gestacao)',
  den_gestacao COMMENT 'Nascidos com idade gestacional informada',
  baixo_peso COMMENT 'Menos de 2500 g. Percentual = SUM(baixo_peso)/SUM(den_peso)',
  den_peso COMMENT 'Nascidos com peso informado',
  maes_adolescentes COMMENT 'Mães com menos de 20 anos. Percentual = SUM(maes_adolescentes)/SUM(den_idade)',
  den_idade COMMENT 'Nascidos com idade da mãe informada'
) AS
SELECT e.uf, e.nome_uf, e.regiao, g.cod_mun_residencia, g.mes, g.nascidos_vivos,
  g.cesareas, g.den_parto, g.pre_natal_7, g.den_pre_natal,
  g.prematuros, g.den_gestacao, g.baixo_peso, g.den_peso,
  g.maes_adolescentes, g.den_idade
FROM workspace.sinasc.gold_indicadores g
LEFT JOIN workspace.sinasc.dim_estado e ON e.cod_uf = g.cod_uf_residencia;
