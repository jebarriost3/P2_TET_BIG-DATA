# Proyecto 2 Big Data - Analitica de emisiones, energia y economia

Caso de estudio para ST0263: construccion de un datalake en AWS para analizar emisiones de CO2, consumo energetico, poblacion y PIB por pais.

## Caso de estudio

Una organizacion de analitica ambiental quiere priorizar paises donde las emisiones, la intensidad de carbono y el crecimiento economico muestran riesgos o oportunidades de politica publica. El proyecto integra datos publicos de Our World in Data y World Bank, simula tres tipos de fuentes, ingesta todo a S3, transforma raw a trusted con Glue/Spark, cataloga tablas y responde preguntas con SQL, PySpark y visualizacion.

## Preguntas de negocio

1. Que paises tuvieron las mayores emisiones totales de CO2 en el ultimo anio disponible?
2. Que paises tienen mayor CO2 per capita y como cambia frente a su poblacion?
3. Cuales paises de America Latina aumentaron o redujeron mas sus emisiones en los ultimos 10 anios?
4. Existe relacion entre PIB per capita y CO2 per capita?
5. Que paises tienen mayor intensidad de carbono por unidad de energia consumida?
6. Que regiones concentran mayor participacion de emisiones globales?

## Fuentes simuladas

- RDS MariaDB: catalogo de paises y regiones (`country_metadata`).
- Archivos en EC2: dataset CSV de Our World in Data CO2 (`owid-co2-data.csv`).
- URL en Internet: API de World Bank para PIB (`NY.GDP.MKTP.CD`) y poblacion (`SP.POP.TOTL`).

## Estructura por puntos del enunciado

- `01_caso_estudio`: descripcion del caso, fuentes y preguntas de negocio.
- `02_fuentes_datos`: scripts para preparar MariaDB/RDS, archivos en EC2 y URLs.
- `03_ingesta_s3`: ingesta automatica hacia S3 zona raw.
- `04_glue_spark`: job Glue/Spark para preparar datos raw -> trusted.
- `05_catalogacion`: comandos y DDL para Glue Data Catalog, Athena y Hive.
- `06_sql_analitica`: consultas SQL para Athena, EMR/Hive y SparkSQL.
- `07_pyspark`: analisis descriptivo con PySpark.
- `08_visualizacion_api`: dashboard Streamlit y documentacion de exposicion por API Gateway.


## Variables de entorno

Copiar `config/.env.example` a `.env` y ajustar. Valores usados en AWS Academy:

```powershell
$env:AWS_REGION="us-east-1"
$env:S3_BUCKET="st0263-bigdata-proyecto2-juan-2026"
$env:RAW_PREFIX="raw"
$env:TRUSTED_PREFIX="trusted"
$env:RDS_HOST="database-1.cloqvskbfrxs.us-east-1.rds.amazonaws.com"
$env:RDS_PORT="3306"
$env:RDS_USER="admin"
$env:RDS_PASSWORD="..."
$env:RDS_DATABASE="bigdata_p2"
```

## Ejecucion resumida

1. Crear bucket S3 y base RDS MariaDB.
2. Ejecutar `02_fuentes_datos/schema_mariadb.sql` en RDS.
3. Ejecutar `02_fuentes_datos/load_country_metadata.py` para cargar metadata.
4. Subir el archivo OWID a una EC2 y usarlo como fuente de archivos.
5. Ejecutar `03_ingesta_s3/ingest_raw_to_s3.py`.
6. Crear Glue job con `04_glue_spark/glue_raw_to_trusted.py` usando el rol `LabRole`.
7. Ejecutar crawler `crawler-emissions-trusted` sobre la zona trusted.
8. Ejecutar consultas de `06_sql_analitica`, el job SparkSQL y el job PySpark.
9. Correr `streamlit run 08_visualizacion_api/streamlit_app.py`.

## Recursos reales creados en AWS Academy

- Bucket: `st0263-bigdata-proyecto2-juan-2026`
- RDS MariaDB: `database-1`
- RDS endpoint: `database-1.cloqvskbfrxs.us-east-1.rds.amazonaws.com`
- EC2 fuente de archivos: `ec2-fuente-archivos-proyecto2`
- Glue job raw -> trusted: `glue-raw-to-trusted-emissions`
- Glue crawler: `crawler-emissions-trusted`
- Glue database: `bigdata_p2`
- Glue/Athena table: `emissions_country_year`
- Glue job SparkSQL: `glue-sparksql-analysis`

## Fuentes

- Our World in Data CO2 and Greenhouse Gas Emissions: https://github.com/owid/co2-data
- World Bank API: https://api.worldbank.org/v2/
