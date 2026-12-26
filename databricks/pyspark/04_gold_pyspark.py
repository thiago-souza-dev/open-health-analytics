# Databricks notebook source
# MAGIC %md
# MAGIC # 04 | Gold
# MAGIC Indicators by municipality and month.
# MAGIC Stores numerators and denominators, so percentages are never averaged.

# COMMAND ----------

from pyspark.sql import functions as F

silver = spark.table("workspace.sinasc.silver_nascidos_py")

# flag column: (numerator name, denominator name)
INDICATORS = {
    "fl_cesarea": ("cesareas", "den_parto"),
    "fl_pre_natal_7": ("pre_natal_7", "den_pre_natal"),
    "fl_prematuro": ("prematuros", "den_gestacao"),
    "fl_baixo_peso": ("baixo_peso", "den_peso"),
    "fl_mae_adolescente": ("maes_adolescentes", "den_idade"),
}

# COMMAND ----------

# To add an indicator, add one line to the dictionary above
aggregations = [F.count("*").alias("nascidos_vivos")]

for flag, (numerator, denominator) in INDICATORS.items():
    aggregations.append(F.sum(flag).alias(numerator))
    aggregations.append(F.count(flag).alias(denominator))

# COMMAND ----------

gold = (
    silver
    .withColumn("mes", F.trunc("data_nascimento", "MM"))
    .groupBy("cod_uf_residencia", "cod_mun_residencia", "mes")
    .agg(*aggregations)
)

# COMMAND ----------

(
    gold.write
    .mode("overwrite")
    .option("overwriteSchema", True)
    .saveAsTable("workspace.sinasc.gold_indicadores_py")
)
