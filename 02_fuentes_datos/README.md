# Punto 2 - Fuentes de datos

## Descripcion

En este punto se definen las tres fuentes de datos solicitadas en el enunciado:

- Base de datos en RDS MariaDB.
- Archivo CSV almacenado en una instancia EC2.
- URLs publicas en Internet.

## Fuente 1: RDS MariaDB

La base de datos RDS MariaDB contiene la tabla `country_metadata`, usada para almacenar metadata de paises, regiones y subregiones.

Archivo usado:

```text
02_fuentes_datos/schema_mariadb.sql
```

Tabla creada:

```sql
CREATE TABLE country_metadata (
  iso_code VARCHAR(10) PRIMARY KEY,
  country_name VARCHAR(120) NOT NULL,
  region VARCHAR(80),
  sub_region VARCHAR(120),
  income_group VARCHAR(80),
  is_latin_america BOOLEAN DEFAULT FALSE,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

La carga de metadata se realiza con:

```powershell
python 02_fuentes_datos/load_country_metadata.py
```

## Fuente 2: Archivo CSV en EC2

El archivo principal de emisiones se almacena en una instancia EC2.

Dataset usado:

```text
Our World in Data - CO2 and Greenhouse Gas Emissions
```

Comando usado para descargarlo en EC2:

```bash
mkdir -p /home/ec2-user/data
curl -L https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv \
  -o /home/ec2-user/data/owid-co2-data.csv
```

Ruta esperada del archivo:

```text
/home/ec2-user/data/owid-co2-data.csv
```

## Fuente 3: URLs publicas

Se usan URLs publicas de World Bank API para complementar los datos con indicadores economicos y poblacionales.

- PIB: `NY.GDP.MKTP.CD`
- Poblacion: `SP.POP.TOTL`

URLs base:

```text
https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json
https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?format=json
```

## Evidencias

- Pantallazo de la base RDS MariaDB.
![alt text](image-1.png)
- Pantallazo de la tabla `country_metadata`.
![alt text](image-2.png)
- Pantallazo del archivo CSV en la instancia EC2.
![alt text](image.png)
- Pantallazo de una URL de World Bank API funcionando.
![alt text](image-3.png)
