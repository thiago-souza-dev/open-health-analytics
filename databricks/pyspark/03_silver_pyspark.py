# Databricks notebook source
# MAGIC %md
# MAGIC # 03 | Silver
# MAGIC Correct data types, decoded values and one indicator flag per record.
# MAGIC Unknown or empty values become NULL and stay out of the denominator.

# COMMAND ----------

from pyspark.sql import functions as F

bronze = spark.table("workspace.sinasc.bronze_nascidos_py")


def decode(column, mapping):
    """Translate codes into labels. Unknown codes become NULL."""
    result = F
    for code, label in mapping.items():
        result = result.when(F.col(column) == code, label)
    return result

# COMMAND ----------

SEX = {"1": "Masculino", "2": "Feminino"}

DELIVERY = {"1": "Vaginal", "2": "Cesáreo"}

PRENATAL = {"1": "Nenhuma", "2": "1 a 3", "3": "4 a 6", "4": "7 ou mais"}

GESTATION = {
    "1": "Menos de 22", "2": "22 a 27", "3": "28 a 31",
    "4": "32 a 36", "5": "37 a 41", "6": "42 ou mais",
}

# COMMAND ----------

typed = bronze.select(
    F.col("contador").cast("bigint").alias("id_registro"),
    F.expr("try_to_date(DTNASC, 'ddMMyyyy')").alias("data_nascimento"),
    F.col("CODMUNRES").alias("cod_mun_residencia"),
    F.substring("CODMUNRES", 1, 2).alias("cod_uf_residencia"),
    F.col("CODMUNNASC").alias("cod_mun_nascimento"),
    F.col("CODESTAB").alias("cnes"),
    F.expr("try_cast(nullif(IDADEMAE, '99') AS INT)").alias("idade_mae"),
    F.expr("try_cast(PESO AS INT)").alias("peso_gramas"),
    decode("SEXO", SEX).alias("sexo"),
    decode("PARTO", DELIVERY).alias("tipo_parto"),
    decode("CONSULTAS", PRENATAL).alias("consultas_pre_natal"),
    decode("GESTACAO", GESTATION).alias("semanas_gestacao"),
)

# COMMAND ----------

# Comparing with NULL returns NULL, so unknown values never become 0
silver = (
    typed
    .withColumn("fl_cesarea", (F.col("tipo_parto") == "Cesáreo").cast("int"))
    .withColumn("fl_pre_natal_7", (F.col("consultas_pre_natal") == "7 ou mais").cast("int"))
    .withColumn(
        "fl_prematuro",
        F.col("semanas_gestacao")
         .isin("Menos de 22", "22 a 27", "28 a 31", "32 a 36")
         .cast("int"),
    )
    .withColumn("fl_baixo_peso", (F.col("peso_gramas") < 2500).cast("int"))
    .withColumn("fl_mae_adolescente", (F.col("idade_mae") < 20).cast("int"))
)

# COMMAND ----------

(
    silver.write
    .mode("overwrite")
    .option("overwriteSchema", True)
    .saveAsTable("workspace.sinasc.silver_nascidos_py")
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Compare with the SQL version

# COMMAND ----------

df_sql = spark.table("workspace.sinasc.silver_nascidos")
df_py = spark.table("workspace.sinasc.silver_nascidos_py")

print("SQL:        ", df_sql.count())
print("PySpark:    ", df_py.count())
print("Same schema:", df_sql.dtypes == df_py.dtypes)
print("Differences:", df_sql.exceptAll(df_py).count())

display(
    df_py.agg(
        F.sum("fl_cesarea").alias("csections"),
        F.count("fl_cesarea").alias("valid_deliveries"),
        F.round(F.avg("fl_cesarea") * 100, 2).alias("pct_csection"),
    )
)
