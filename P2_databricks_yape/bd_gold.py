# Databricks notebook source
# ============================================================
# CELDA 3: Gold — agregaciones para el dashboard ejecutivo
# COMPLETA los ___ 
# ============================================================


#df_silver = spark.read.parquet("/FileStore/yape/silver/transacciones_limpias")
df_silver = spark.table("silver_transacciones")
df_silver.createOrReplaceTempView("transacciones")

# Gold 1: Top 5 distritos por volumen de transacciones
gold_distritos = spark.sql("""
    SELECT 
        distrito_origen,
        COUNT(*)                          AS total_transacciones,
        ROUND(SUM(monto_soles), 2)        AS volumen_total_soles,
        ROUND(AVG(monto_soles), 2)        AS ticket_promedio,
        SUM(CASE WHEN es_comercio THEN 1 ELSE 0 END) AS transacciones_comercio
    FROM transacciones
    GROUP BY distrito_origen
    ORDER BY total_transacciones DESC
    LIMIT 5
""")

# Gold 2: Ingresos Yape por hora del día (comisiones de comercios)
gold_comisiones = spark.sql("""
    SELECT
        SUBSTRING(hora, 1, 2)             AS hora_dia,
        COUNT(*)                          AS num_transacciones,
        ROUND(SUM(comision_yape), 2)      AS ingresos_yape_soles
    FROM transacciones
    WHERE comision_yape > 0
    GROUP BY SUBSTRING(hora, 1, 2)
    ORDER BY ingresos_yape_soles DESC
""")

#gold_distritos.write.mode("overwrite").parquet("/FileStore/yape/gold/top_distritos")
#gold_comisiones.write.mode("overwrite").parquet("/FileStore/yape/gold/ingresos_por_hora")
gold_distritos.write.mode("overwrite").saveAsTable("gold_distritos")
gold_comisiones.write.mode("overwrite").saveAsTable("gold_comisiones")

print("📊 TOP 5 DISTRITOS POR VOLUMEN YAPE:")
gold_distritos.show()

print("💰 INGRESOS YAPE POR HORA (comisión comercios):")
gold_comisiones.show(5)