# Punto 5 - Catalogacion de tablas SQL

## Descripcion

En este punto se realiza la catalogacion de la tabla generada en la zona trusted para poder consultarla con SQL.

La catalogacion se hace sobre los archivos Parquet ubicados en:

```text
s3://st0263-bigdata-proyecto2-juan-2026/trusted/emissions_country_year/
```

La tabla catalogada es:

```text
bigdata_p2.emissions_country_year
```

## Glue Data Catalog

Se usa un crawler de AWS Glue para registrar la tabla en el catalogo.

Crawler usado:

```text
crawler-emissions-trusted
```

Comandos de referencia:

```bash
aws glue create-database --database-input Name=bigdata_p2

aws glue create-crawler \
  --name crawler-emissions-trusted \
  --role LabRole \
  --database-name bigdata_p2 \
  --targets '{"S3Targets":[{"Path":"s3://st0263-bigdata-proyecto2-juan-2026/trusted/emissions_country_year/"}]}'

aws glue start-crawler --name crawler-emissions-trusted
```

## DDL alternativo para Athena

Si no se usa el crawler, la tabla tambien puede crearse con el archivo:

```text
05_catalogacion/athena_create_table.sql
```

## Extracto de codigo

```sql
CREATE EXTERNAL TABLE IF NOT EXISTS bigdata_p2.emissions_country_year (
  iso_code string,
  country string,
  co2 double,
  co2_per_capita double,
  population double,
  primary_energy_consumption double,
  co2_per_gdp double,
  country_name string,
  region string,
  sub_region string,
  income_group string,
  is_latin_america boolean,
  updated_at timestamp,
  co2_energy_intensity double,
  processing_ts timestamp,
  dataset_version string
)
PARTITIONED BY (year int)
STORED AS PARQUET
LOCATION 's3://st0263-bigdata-proyecto2-juan-2026/trusted/emissions_country_year/';
```

## Verificacion

Para validar la catalogacion se usan los siguientes comandos:

```bash
aws glue get-crawler --name crawler-emissions-trusted --query 'Crawler.State'
aws glue get-tables --database-name bigdata_p2 --query 'TableList[].Name'
```

Resultado esperado:

```text
"READY"
[
    "emissions_country_year"
]
```

## Evidencias

- Pantallazo del crawler de Glue en estado `READY` y de la tabla `emissions_country_year` catalogada.
![alt text](image.png)