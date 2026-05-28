# Punto 7 - Procesamiento descriptivo con PySpark

## Descripcion

En este punto se realiza procesamiento analitico descriptivo con Spark en Python usando PySpark.

El script lee la tabla trusted en formato Parquet y calcula resultados descriptivos sobre emisiones de CO2, CO2 per capita, emisiones por region y correlacion entre CO2 per capita y poblacion.

## Script usado

```text
07_pyspark/pyspark_analysis.py
```

## Entrada

```text
s3://st0263-bigdata-proyecto2-juan-2026/trusted/emissions_country_year/
```

## Job de Glue

```text
glue-pyspark-descriptive-analysis
```

## Ejecucion

```bash
aws s3 cp 07_pyspark/pyspark_analysis.py s3://st0263-bigdata-proyecto2-juan-2026/jobs/pyspark_descriptive_analysis.py

aws glue start-job-run --job-name glue-pyspark-descriptive-analysis
```

## Analisis realizados

- Top 10 paises por emisiones de CO2.
- Top 10 paises por CO2 per capita.
- Emisiones agregadas por region.
- Correlacion entre CO2 per capita y poblacion.

## Extracto de codigo

```python
current.groupBy("region") \
    .agg(spark_sum("co2").alias("total_co2")) \
    .orderBy(desc("total_co2")) \
    .show(20, False)

current.select(
    corr("co2_per_capita", "population").alias("correlation")
).show()
```

Este fragmento muestra dos calculos descriptivos realizados con PySpark: emisiones totales por region y correlacion entre CO2 per capita y poblacion.

## Evidencias

- Pantallazo del script PySpark cargado y del job `glue-pyspark-descriptive-analysis` creado.
![alt text](image.png)
- Pantallazo del job PySpark ejecutado correctamente.
![alt text](image-1.png)
- Pantallazo de resultados generados por PySpark.
![alt text](image-2.png)
