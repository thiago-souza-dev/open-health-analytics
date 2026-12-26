# Databricks notebook source
# MAGIC %md
# MAGIC # 06 | Compare with the SQL version
# MAGIC Checks that both versions of the pipeline produce the same data.
# MAGIC This notebook is not part of the pipeline. Run the SQL files first.

# COMMAND ----------

def compare(table):
    """Compare a SQL table with its PySpark version."""
    df_sql = spark.table(f"workspace.sinasc.{table}")
    df_py = spark.table(f"workspace.sinasc.{table}_py")

    # The load time is different in each version
    cols = [c for c in df_py.columns if c != "carregado_em"]
    df_sql = df_sql.select(cols)
    df_py = df_py.select(cols)

    print(table)
    print("  SQL rows:    ", df_sql.count())
    print("  PySpark rows:", df_py.count())
    print("  Same schema: ", df_sql.dtypes == df_py.dtypes)
    print("  Differences: ", df_sql.exceptAll(df_py).count())

# COMMAND ----------

for table in ["dim_estado", "bronze_nascidos", "silver_nascidos", "gold_indicadores"]:
    compare(table)
