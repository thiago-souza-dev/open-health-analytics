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

# COMMAND ----------

# MAGIC %md
# MAGIC ## Compare with the SQL version

# COMMAND ----------

df_sql = spark.table("workspace.sinasc.gold_indicadores")
df_py = spark.table("workspace.sinasc.gold_indicadores_py")

print("SQL:         ", df_sql.count())
print("PySpark:     ", df_py.count())
print("Same schema: ", df_sql.dtypes == df_py.dtypes)
print("Differences: ", df_sql.exceptAll(df_py).count())
print("Total births:", df_py.agg(F.sum("nascidos_vivos")).first()[0])

# COMMAND ----------

# MAGIC %md
# MAGIC ## Indicators for Brazil

# COMMAND ----------

percentages = [
    F.round(F.sum(numerator) / F.sum(denominator) * 100, 2).alias(f"pct_{numerator}")
    for numerator, denominator in INDICATORS.values()
]

display(df_py.agg(*percentages))
