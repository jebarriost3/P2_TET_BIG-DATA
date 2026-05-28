import sys

from awsglue.utils import getResolvedOptions
from pyspark.sql import SparkSession

args = getResolvedOptions(sys.argv, ["S3_BUCKET", "TRUSTED_PREFIX"])

spark = SparkSession.builder.appName("spark-sql-analysis").getOrCreate()

bucket = args["S3_BUCKET"]
trusted = args["TRUSTED_PREFIX"]

df = spark.read.parquet(f"s3://{bucket}/{trusted}/emissions_country_year/")
df.createOrReplaceTempView("emissions_country_year")

print("QUERY 1 - Top 10 paises por CO2 ultimo anio")
spark.sql("""
WITH max_year AS (
  SELECT max(CAST(year AS int)) AS y
  FROM emissions_country_year
  WHERE co2 IS NOT NULL
)
SELECT country, year, co2
FROM emissions_country_year
WHERE CAST(year AS int) = (SELECT y FROM max_year)
  AND co2 IS NOT NULL
ORDER BY co2 DESC
LIMIT 10
""").show(10, False)

print("QUERY 2 - CO2 per capita ultimo anio")
spark.sql("""
WITH max_year AS (
  SELECT max(CAST(year AS int)) AS y
  FROM emissions_country_year
  WHERE co2_per_capita IS NOT NULL
)
SELECT country, year, co2_per_capita, population
FROM emissions_country_year
WHERE CAST(year AS int) = (SELECT y FROM max_year)
  AND co2_per_capita IS NOT NULL
ORDER BY co2_per_capita DESC
LIMIT 10
""").show(10, False)
