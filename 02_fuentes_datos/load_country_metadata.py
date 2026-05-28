import os

import pandas as pd
import pymysql
import requests
from dotenv import load_dotenv

load_dotenv()

RESTCOUNTRIES_URL = "https://restcountries.com/v3.1/all?fields=cca3,name,region,subregion"
LATAM_REGIONS = {"South America", "Central America", "Caribbean"}


def fetch_countries() -> pd.DataFrame:
    response = requests.get(RESTCOUNTRIES_URL, timeout=60)
    response.raise_for_status()
    records = []
    for item in response.json():
        sub_region = item.get("subregion")
        records.append(
            {
                "iso_code": item.get("cca3"),
                "country_name": item.get("name", {}).get("common"),
                "region": item.get("region"),
                "sub_region": sub_region,
                "income_group": None,
                "is_latin_america": sub_region in LATAM_REGIONS,
            }
        )
    return pd.DataFrame(records).dropna(subset=["iso_code", "country_name"])


def main() -> None:
    df = fetch_countries()
    connection = pymysql.connect(
        host=os.environ["RDS_HOST"],
        port=int(os.getenv("RDS_PORT", "3306")),
        user=os.environ["RDS_USER"],
        password=os.environ["RDS_PASSWORD"],
        database=os.getenv("RDS_DATABASE", "bigdata_p2"),
        autocommit=True,
    )
    sql = """
        INSERT INTO country_metadata
        (iso_code, country_name, region, sub_region, income_group, is_latin_america)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
          country_name = VALUES(country_name),
          region = VALUES(region),
          sub_region = VALUES(sub_region),
          income_group = VALUES(income_group),
          is_latin_america = VALUES(is_latin_america)
    """
    with connection.cursor() as cursor:
        cursor.executemany(sql, df.where(pd.notna(df), None).values.tolist())
    connection.close()
    print(f"Loaded {len(df)} country metadata rows into MariaDB.")


if __name__ == "__main__":
    main()

