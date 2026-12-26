# Databricks notebook source
# MAGIC %md
# MAGIC # 01 | Bronze
# MAGIC Loads the source files exactly as they came, with all columns as text.

# COMMAND ----------

from pyspark.sql import functions as F

path = "/Volumes/workspace/sinasc/arquivos/SINASC_2024.csv"

# No type inference: it would remove leading zeros from codes and dates
df_raw = (
    spark.read
    .format("csv")
    .option("sep", ";")
    .option("header", True)
    .option("inferSchema", False)
    .load(path)
)

df_raw.printSchema()

# COMMAND ----------

df_bronze = df_raw.withColumn("carregado_em", F.current_timestamp())

# COMMAND ----------

(
    df_bronze.write
    .mode("overwrite")
    .saveAsTable("workspace.sinasc.bronze_nascidos_py")
)

# COMMAND ----------

# States and regions, used by the validation and the analysis
(
    spark.read
    .format("csv")
    .option("sep", ";")
    .option("header", True)
    .option("inferSchema", False)
    .load("/Volumes/workspace/sinasc/arquivos/estados.csv")
    .write
    .mode("overwrite")
    .saveAsTable("workspace.sinasc.dim_estado_py")
)
