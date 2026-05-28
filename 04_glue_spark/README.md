# Punto 4 - Preparacion raw a trusted con Glue y Spark

## Descripcion

En este punto se realiza el procesamiento de datos desde la zona raw hacia la zona trusted del datalake.

El procesamiento se ejecuta con AWS Glue y Apache Spark. El job lee los datos almacenados en S3 raw, selecciona y transforma las columnas necesarias, une el dataset de emisiones con la metadata de paises y guarda el resultado en S3 trusted en formato Parquet.

## Script usado

```text
04_glue_spark/glue_raw_to_trusted.py
```

## Job de Glue

- Nombre: `glue-raw-to-trusted-emissions`
- Rol: `LabRole`
- Glue version: `4.0`
- Workers: `2` de tipo `G.1X`

## Parametros del job

```text
--S3_BUCKET st0263-bigdata-proyecto2-juan-2026
--RAW_PREFIX raw
--TRUSTED_PREFIX trusted
```

## Entrada

```text
s3://<bucket>/raw/files/owid_co2/
s3://<bucket>/raw/rds/country_metadata/
```

## Salida en S3 trusted

```text
s3://<bucket>/trusted/emissions_country_year/
```

## Extracto de codigo

```python
trusted_df = (
    co2.select(
        "iso_code",
        "country",
        col("year").cast("int").alias("year"),
        col("co2").cast("double").alias("co2"),
        col("co2_per_capita").cast("double").alias("co2_per_capita"),
        col("population").cast("double").alias("population"),
        col("primary_energy_consumption").cast("double").alias("primary_energy_consumption"),
        col("co2_per_gdp").cast("double").alias("co2_per_gdp"),
    )
    .where(col("iso_code").isNotNull() & col("year").isNotNull())
    .join(metadata, on="iso_code", how="left")
)
```

Este fragmento muestra la preparacion de datos: seleccion de columnas, conversion de tipos, filtrado de registros validos y union con la metadata de paises.

## Verificacion

Para validar el resultado en S3 trusted se usa:

```bash
aws s3 ls s3://st0263-bigdata-proyecto2-juan-2026/trusted/emissions_country_year/ --recursive
```

## Evidencias

- Pantallazo del job de Glue ejecutado correctamente.
![alt text](image.png)
- Pantallazo de los archivos generados en S3 trusted.
![alt text](image-1.png)

