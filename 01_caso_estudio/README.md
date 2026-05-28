# Punto 1 - Caso de estudio

## Titulo

Analitica descriptiva de emisiones de CO2, energia y economia mundial.

## Descripcion del caso de estudio

El proyecto analiza datos de emisiones de CO2, energia, poblacion y PIB por pais. El objetivo es integrar datos desde una base de datos, archivos y URLs publicas para responder preguntas descriptivas de negocio usando un datalake en AWS.

## Fuentes de datos

El proyecto usa tres fuentes:

- Base de datos RDS MariaDB con metadata de paises y regiones.
- Archivos CSV almacenados en una instancia EC2.
- URLs publicas de World Bank API.

## Preguntas de negocio

1. Que paises tuvieron las mayores emisiones totales de CO2 en el ultimo año disponible?
2. Que paises tienen mayor CO2 per capita y como cambia frente a su poblacion?
3. Cuales paises de America Latina aumentaron o redujeron mas sus emisiones en los ultimos 10 años?
4. Existe relacion entre PIB per capita y CO2 per capita?
5. Que paises tienen mayor intensidad de carbono por unidad de energia consumida?
6. Que regiones concentran mayor participacion de emisiones globales?
