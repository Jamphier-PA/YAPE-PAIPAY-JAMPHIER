# Databricks notebook source
# ============================================================
# CELDA 2: Silver — limpiar y transformar
# COMPLETA los ___ según las instrucciones en los comentarios
# ============================================================

from pyspark.sql import functions as F
from pyspark.sql.types import *

df_bronze = spark.table("bronze_transacciones")

df_silver = df_bronze \
    .filter(df_bronze.estado == "completada") \
    .filter(df_bronze.monto_soles > 0) \
    .withColumn("categoria_monto",
        F.when(F.col("monto_soles") < 20, "micro")
         .when(F.col("monto_soles") < 100, "medio")
         .otherwise("alto")) \
    .withColumn("es_hora_pico",
        F.when(F.col("hora").between("12:00", "14:00"), True)
         .when(F.col("hora").between("18:00", "22:00"), True)
         .otherwise(False)) \
    .withColumn("comision_yape",
        F.when(F.col("tipo") == "persona_a_comercio",
               F.round(F.col("monto_soles") * 0.015, 2))
         .otherwise(0.0))

#df_silver.write.mode("overwrite").parquet("/FileStore/yape/silver/transacciones_limpias")
df_silver.write.mode("overwrite").saveAsTable("silver_transacciones")

print(f"✅ Silver layer: {df_silver.count()} transacciones válidas")
print(f"   Eliminadas: {df_bronze.count() - df_silver.count()} (rechazadas/pendientes/monto cero)")
df_silver.groupBy("categoria_monto").count().show()