# Databricks notebook source
# MAGIC %md
# MAGIC # 05 | Validation
# MAGIC Runs all checks and shows every result. If any check fails, the notebook fails.

# COMMAND ----------

from pyspark.sql import functions as F

bronze = spark.table("workspace.sinasc.bronze_nascidos_py")
silver = spark.table("workspace.sinasc.silver_nascidos_py")
gold = spark.table("workspace.sinasc.gold_indicadores_py")
states = spark.table("workspace.sinasc.dim_estado_py")

# COMMAND ----------

bronze_total = bronze.count()
silver_total = silver.count()
gold_total = gold.agg(F.sum("nascidos_vivos")).first()[0]

unique_ids = silver.select("id_registro").distinct().count()
invalid_dates = silver.filter(F.col("data_nascimento").isNull()).count()

# left_anti keeps only the rows without a match, like NOT EXISTS in SQL
without_state = (
    gold
    .join(states, gold.cod_uf_residencia == states.cod_uf, how="left_anti")
    .count()
)

# COMMAND ----------

checks = {
    "Bronze is not empty": bronze_total > 0,
    "Silver and Bronze totals match": silver_total == bronze_total,
    "Gold and Silver totals match": gold_total == silver_total,
    "Silver has no duplicate records": unique_ids == silver_total,
    "All birth dates are valid": invalid_dates == 0,
    "All records have a matching state": without_state == 0,
}

# COMMAND ----------

for name, passed in checks.items():
    print("PASS" if passed else "FAIL", "-", name)

failed = [name for name, passed in checks.items() if not passed]

if failed:
    raise ValueError(f"Validation failed: {failed}")

print("All checks passed")
