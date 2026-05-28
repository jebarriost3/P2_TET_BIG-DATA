# Punto 3 - Ingesta automatica a S3

## Descripcion

En este punto se realiza la ingesta automatica de las fuentes de datos hacia Amazon S3 en la zona raw del datalake.

La ingesta toma datos desde:

- RDS MariaDB: tabla `country_metadata`.
- EC2: archivo `owid-co2-data.csv`.
- World Bank API: indicadores de PIB y poblacion.

## Script usado

```text
03_ingesta_s3/ingest_raw_to_s3.py
```

## Ejecucion

```powershell
python 03_ingesta_s3/ingest_raw_to_s3.py
```

## Salida en S3 raw

Los datos quedan almacenados en las siguientes rutas:

```text
s3://<bucket>/raw/rds/country_metadata/ingestion_date=YYYY-MM-DD/data.csv
s3://<bucket>/raw/files/owid_co2/ingestion_date=YYYY-MM-DD/data.csv
s3://<bucket>/raw/url/world_bank/indicator=NY.GDP.MKTP.CD/ingestion_date=YYYY-MM-DD/data.json
s3://<bucket>/raw/url/world_bank/indicator=SP.POP.TOTL/ingestion_date=YYYY-MM-DD/data.json
```

## Extracto de codigo

```python
def main() -> None:
    ingest_mariadb()
    ingest_ec2_file()
    ingest_world_bank()
```

Este fragmento muestra que el proceso ingesta automaticamente las tres fuentes definidas en el punto anterior.

## Verificacion

Para validar la ingesta en S3 se usa:

```bash
aws s3 ls s3://st0263-bigdata-proyecto2-juan-2026/raw/ --recursive
```

## Evidencias

- Archivos generados en S3 raw despues de la ingesta.
![alt text](image.png)
