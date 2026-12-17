from sqlalchemy import create_engine, URL, text
from pathlib import Path
import json
import sys
import pandas as pd
#import psycopg2
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from config import DB_HOST,DB_NAME,DB_PASSWORD,DB_PORT,DB_USER;

CSV_PATH=PROJECT_ROOT/"data/processed/cleaned_products.csv"
df=pd.read_csv(CSV_PATH)

df = df.rename(columns={"discountPercentage":"discountpercentage","stock":"stocks"})

database_url = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)
engine=create_engine(database_url)
records = (
    df.astype(object)
      .where(pd.notna(df), None)
      .to_dict(orient="records")
)

query = text("""
    INSERT INTO products
    (id, title, category, price, discountpercentage, stocks, rating,brand)
    VALUES
    (:id, :title, :category, :price, :discountpercentage, :stocks, :rating, :brand)

    ON CONFLICT (id)
    DO UPDATE SET
        title = EXCLUDED.title,
        category = EXCLUDED.category,
        price = EXCLUDED.price,
        discountpercentage = EXCLUDED.discountpercentage,
        stocks = EXCLUDED.stocks,
        rating = EXCLUDED.rating,
        brand=EXCLUDED.brand;
""")

with engine.begin() as connection:
    if records:
        connection.execute(query, records)

print("Pipeline loading completed!")
print("Records processed:", len(records))

engine.dispose()


