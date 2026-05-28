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
  gdp_world_bank double,
  co2_energy_intensity double,
  processing_ts timestamp,
  dataset_version string
)
PARTITIONED BY (year int)
STORED AS PARQUET
LOCATION 's3://REEMPLAZAR_BUCKET/trusted/emissions_country_year/';

MSCK REPAIR TABLE bigdata_p2.emissions_country_year;

