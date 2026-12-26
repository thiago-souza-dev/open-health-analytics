# Databricks notebook source
# MAGIC %md
# MAGIC # 01 | Bronze
# MAGIC Loads the source file exactly as it came, with all columns as text.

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

# MAGIC %md
# MAGIC ## Compare with the SQL version
# MAGIC The load time is left out because it is different in each table.

# COMMAND ----------

df_sql = spark.table("workspace.sinasc.bronze_nascidos")
df_py = spark.table("workspace.sinasc.bronze_nascidos_py")

print("SQL:    ", df_sql.count())
print("PySpark:", df_py.count())

cols = df_raw.columns
diff = df_sql.select(cols).exceptAll(df_py.select(cols)).count()
print("Differences:", diff)
