import json
import os
from datetime import date
from pathlib import Path

import boto3
import pandas as pd
import pymysql
import requests
from dotenv import load_dotenv

load_dotenv()

WORLD_BANK_URL = "https://api.worldbank.org/v2/country/all/indicator/{indicator}"
INDICATORS = ["NY.GDP.MKTP.CD", "SP.POP.TOTL"]


def s3_client():
    return boto3.client("s3", region_name=os.getenv("AWS_REGION", "us-east-1"))


def upload_file(local_path: Path, key: str) -> None:
    s3_client().upload_file(str(local_path), os.environ["S3_BUCKET"], key)
    print(f"Uploaded s3://{os.environ['S3_BUCKET']}/{key}")


def ingest_mariadb() -> None:
    connection = pymysql.connect(
        host=os.environ["RDS_HOST"],
        port=int(os.getenv("RDS_PORT", "3306")),
        user=os.environ["RDS_USER"],
        password=os.environ["RDS_PASSWORD"],
        database=os.getenv("RDS_DATABASE", "bigdata_p2"),
    )
    df = pd.read_sql("SELECT * FROM country_metadata", connection)
    connection.close()

    out = Path("data/raw/country_metadata.csv")
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)
    key = f"{os.getenv('RAW_PREFIX', 'raw')}/rds/country_metadata/ingestion_date={date.today()}/data.csv"
    upload_file(out, key)


def ingest_ec2_file() -> None:
    source = Path(os.getenv("LOCAL_EC2_DATA_DIR", "/home/ec2-user/data")) / "owid-co2-data.csv"
    if not source.exists():
        raise FileNotFoundError(f"Expected EC2 file source not found: {source}")
    key = f"{os.getenv('RAW_PREFIX', 'raw')}/files/owid_co2/ingestion_date={date.today()}/data.csv"
    upload_file(source, key)


def fetch_world_bank(indicator: str) -> list[dict]:
    page = 1
    rows = []
    while True:
        response = requests.get(
            WORLD_BANK_URL.format(indicator=indicator),
            params={"format": "json", "per_page": 20000, "page": page},
            timeout=60,
        )
        response.raise_for_status()
        meta, data = response.json()
        rows.extend(data)
        if page >= int(meta["pages"]):
            return rows
        page += 1


def ingest_world_bank() -> None:
    for indicator in INDICATORS:
        rows = fetch_world_bank(indicator)
        out = Path(f"data/raw/world_bank_{indicator}.json")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
        key = (
            f"{os.getenv('RAW_PREFIX', 'raw')}/url/world_bank/"
            f"indicator={indicator}/ingestion_date={date.today()}/data.json"
        )
        upload_file(out, key)


def main() -> None:
    ingest_mariadb()
    ingest_ec2_file()
    ingest_world_bank()


if __name__ == "__main__":
    main()
