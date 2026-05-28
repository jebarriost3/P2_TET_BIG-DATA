# Punto 6 - Consultas SQL analiticas

## Descripcion

En este punto se realizan consultas analiticas descriptivas con SQL sobre la tabla catalogada en Glue Data Catalog.

Las consultas se ejecutan sobre:

```text
Base de datos: bigdata_p2
Tabla: emissions_country_year
```

## Archivos usados

```text
06_sql_analitica/queries.sql
06_sql_analitica/spark_sql_analysis.py
```

## Ejecucion en Athena

Las consultas del archivo `queries.sql` se ejecutan en Amazon Athena sobre la tabla:

```text
bigdata_p2.emissions_country_year
```

Los resultados de Athena se almacenan en:

```text
s3://st0263-bigdata-proyecto2-juan-2026/athena-results/
```

## Consultas realizadas

- Top 10 paises por emisiones de CO2 en el ultimo anio disponible.
- Top 10 paises por CO2 per capita.
- Variacion de emisiones en America Latina en los ultimos 10 anios.
- Relacion entre CO2 per capita y CO2 por PIB.
- Intensidad de carbono por energia.
- Emisiones totales por region.

## Extracto de codigo SQL

```sql
WITH max_year AS (
  SELECT max(CAST(year AS integer)) AS year
  FROM bigdata_p2.emissions_country_year
  WHERE co2 IS NOT NULL
)
SELECT country, CAST(year AS integer) AS year, co2
FROM bigdata_p2.emissions_country_year
WHERE CAST(year AS integer) = (SELECT year FROM max_year)
  AND co2 IS NOT NULL
ORDER BY co2 DESC
LIMIT 10;
```

Este query obtiene los 10 paises con mayores emisiones de CO2 en el ultimo anio disponible.

## Ejecucion con SparkSQL

Tambien se ejecuta analisis SQL con Spark usando el archivo:

```text
06_sql_analitica/spark_sql_analysis.py
```

Job usado:

```text
glue-sparksql-analysis
```

## Evidencias

- Consulta SQL ejecutada en Athena: conteo total de filas.
![alt text](image.png)

- Consulta SQL ejecutada en Athena: top 10 paises por CO2.
![alt text](image-2.png)

- Consulta SQL ejecutada en Athena: top 10 CO2 per capita.
![alt text](image-3.png)

- Consulta SQL ejecutada en Athena: variacion de emisiones en America Latina.
![alt text](image-4.png)

- Resultados de SparkSQL ejecutado en Glue.
![alt text](image-5.png)
