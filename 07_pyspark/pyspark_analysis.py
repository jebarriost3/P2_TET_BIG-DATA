import sys

from pyspark.sql import SparkSession
from awsglue.utils import getResolvedOptions
from pyspark.sql.functions import col, corr, desc, max as spark_max, sum as spark_sum


def main() -> None:
    args = getResolvedOptions(sys.argv, ["S3_BUCKET", "TRUSTED_PREFIX"])

    spark = SparkSession.builder.appName("emissions-descriptive-analysis").getOrCreate()
    df = spark.read.parquet(f"s3://{args['S3_BUCKET']}/{args['TRUSTED_PREFIX']}/emissions_country_year/")
    last_year = df.select(spark_max(col("year").cast("int")).alias("year")).first()["year"]
    current = df.where(col("year").cast("int") == last_year)

    print(f"Ultimo anio disponible: {last_year}")

    print("Top 10 paises por CO2")
    current.select("country", "co2").where(col("co2").isNotNull()).orderBy(desc("co2")).show(10, False)

    print("Top 10 paises por CO2 per capita")
    current.select("country", "co2_per_capita").where(col("co2_per_capita").isNotNull()).orderBy(
        desc("co2_per_capita")
    ).show(10, False)

    print("Emisiones por region")
    current.groupBy("region").agg(spark_sum("co2").alias("total_co2")).orderBy(desc("total_co2")).show(20, False)

    print("Correlacion entre CO2 per capita y poblacion")
    current.select(corr("co2_per_capita", "population").alias("correlation")).show()


if __name__ == "__main__":
    main()
