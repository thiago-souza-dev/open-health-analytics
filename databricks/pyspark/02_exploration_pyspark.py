# Databricks notebook source
# MAGIC %md
# MAGIC # 02 | Exploration
# MAGIC Loads the states table and explores the Bronze data before cleaning it.

# COMMAND ----------

from pyspark.sql import functions as F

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

births = spark.table("workspace.sinasc.bronze_nascidos_py")
states = spark.table("workspace.sinasc.dim_estado_py")

display(states)

# COMMAND ----------

# C-sections of mothers who live in Rio de Janeiro state (code 33)
rj_csections = (
    births
    .select("CODMUNRES", "PARTO", "SEXO", "PESO")
    .filter(F.col("CODMUNRES").startswith("33") & (F.col("PARTO") == "2"))
)

print(rj_csections.count())

# COMMAND ----------

# Unknown values show up here: "0" in SEXO, "9" and empty in PARTO
by_sex = births.groupBy("SEXO").count().orderBy(F.desc("count"))
by_delivery = births.groupBy("PARTO").count().orderBy(F.desc("count"))

display(by_sex)
display(by_delivery)

# COMMAND ----------

# Unknown deliveries become NULL, so they stay out of the average
csection_flag = (
    F.when(F.col("PARTO") == "2", 1)
     .when(F.col("PARTO") == "1", 0)
)

# Aggregate first, then join: only 27 rows reach the join
by_state = (
    births
    .withColumn("cod_uf", F.substring("CODMUNRES", 1, 2))
    .withColumn("fl_csection", csection_flag)
    .groupBy("cod_uf")
    .agg(
        F.count("*").alias("births"),
        F.round(F.avg("fl_csection") * 100, 2).alias("pct_csection"),
    )
    .join(states, on="cod_uf", how="left")
    .select("uf", "nome_uf", "regiao", "births", "pct_csection")
    .orderBy(F.desc("pct_csection"))
)

display(by_state)

# COMMAND ----------

# A filter after the aggregation works like HAVING in SQL
large_states = by_state.filter(F.col("births") > 100000)

display(large_states)
