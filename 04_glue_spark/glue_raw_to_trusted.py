import sys

from awsglue.utils import getResolvedOptions
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, current_timestamp, lit, when

args = getResolvedOptions(sys.argv, ["S3_BUCKET", "RAW_PREFIX", "TRUSTED_PREFIX"])

spark = SparkSession.builder.appName("raw-to-trusted-emissions").getOrCreate()

bucket = args["S3_BUCKET"]
raw = args["RAW_PREFIX"]
trusted = args["TRUSTED_PREFIX"]

co2_path = f"s3://{bucket}/{raw}/files/owid_co2/*/data.csv"
metadata_path = f"s3://{bucket}/{raw}/rds/country_metadata/*/data.csv"

co2 = spark.read.option("header", True).option("inferSchema", True).csv(co2_path)
metadata = spark.read.option("header", True).option("inferSchema", True).csv(metadata_path)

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
    .withColumn(
        "co2_energy_intensity",
        when(col("primary_energy_consumption") > 0, col("co2") / col("primary_energy_consumption")),
    )
    .withColumn("processing_ts", current_timestamp())
    .withColumn("dataset_version", lit("trusted_v1"))
)

(
    trusted_df.write.mode("overwrite")
    .format("parquet")
    .partitionBy("year")
    .save(f"s3://{bucket}/{trusted}/emissions_country_year/")
)
