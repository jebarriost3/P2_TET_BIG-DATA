CREATE DATABASE IF NOT EXISTS bigdata_p2;
USE bigdata_p2;

DROP TABLE IF EXISTS country_metadata;

CREATE TABLE country_metadata (
  iso_code VARCHAR(10) PRIMARY KEY,
  country_name VARCHAR(120) NOT NULL,
  region VARCHAR(80),
  sub_region VARCHAR(120),
  income_group VARCHAR(80),
  is_latin_america BOOLEAN DEFAULT FALSE,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

