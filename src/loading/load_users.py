
import sys
from pathlib import Path
import psycopg2
import pandas as pd
from sqlalchemy import create_engine, URL, text

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from config import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD

# Read processed CSV
csv_path = PROJECT_ROOT / "data" / "processed" / "cleaned_users.csv"
df = pd.read_csv(csv_path)

# Match CSV columns with PostgreSQL columns
df = df.rename(columns={
    "firstName": "first_name",
    "lastName": "last_name"
})

# Handle missing age values and convert to nullable integers
df["age"] = pd.to_numeric(df["age"], errors="coerce").astype("Int64")

# Create database connection
database_url = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

engine = create_engine(database_url)

# Convert DataFrame into records for insertion
records = (
    df.astype(object)
      .where(pd.notna(df), None)
      .to_dict(orient="records")
)

# Insert new customers or update existing customers
query = text("""
    INSERT INTO customers
    (id, first_name, last_name, age, email, gender, phone)
    VALUES
    (:id, :first_name, :last_name, :age, :email, :gender, :phone)

    ON CONFLICT (id)
    DO UPDATE SET
        first_name = EXCLUDED.first_name,
        last_name = EXCLUDED.last_name,
        age = EXCLUDED.age,
        email = EXCLUDED.email,
        gender = EXCLUDED.gender,
        phone = EXCLUDED.phone;
""")

with engine.begin() as connection:
    if records:
        connection.execute(query, records)

print("Pipeline loading completed!")
print("Records processed:", len(records))

engine.dispose()
