from sqlalchemy import create_engine, URL, text
from pathlib import Path
import json
import sys
import pandas as pd
#import psycopg2
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from config import DB_HOST,DB_NAME,DB_PASSWORD,DB_PORT,DB_USER

CSV_PATH_cart=Path("data/processed/carts.csv")
CSV_PATH_cart_items=Path("data/processed/cart_items.csv")

cart=pd.read_csv(CSV_PATH_cart)
cart_items=pd.read_csv(CSV_PATH_cart_items)

database_url = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)
engine=create_engine(database_url)
records_cart = (
    cart.astype(object)
      .where(pd.notna(cart), None)
      .to_dict(orient="records")
)

engine=create_engine(database_url)
records_item = (
    cart_items.astype(object)
      .where(pd.notna(cart_items), None)
      .to_dict(orient="records")
)
query1="""INSERT INTO carts
    (id, user_id, total, discounted_total, total_products, total_quantity)
    VALUES
    (:id, :user_id, :total, :discounted_total, :total_products, :total_quantity)

    ON CONFLICT (id)
    DO UPDATE SET
        user_id = EXCLUDED.user_id,
        total = EXCLUDED.total,
        discounted_total = EXCLUDED.discounted_total,
        total_products = EXCLUDED.total_products,
        total_quantity = EXCLUDED.total_quantity;"""
query2="""
    INSERT INTO cart_items
    (cart_id, product_id, title, price, quantity, total,
     discount_percentage, discounted_total)
    VALUES
    (:cart_id, :product_id, :title, :price, :quantity, :total,
     :discount_percentage, :discounted_total)

    ON CONFLICT (cart_id, product_id)
    DO UPDATE SET
        title = EXCLUDED.title,
        price = EXCLUDED.price,
        quantity = EXCLUDED.quantity,
        total = EXCLUDED.total,
        discount_percentage = EXCLUDED.discount_percentage,
        discounted_total = EXCLUDED.discounted_total;
"""
try:
    with engine.begin() as connection:

        if records_cart:
            connection.execute(text(query1), records_cart)

        if records_item:
            connection.execute(text(query2), records_item)

    print("Pipeline loading completed!")
    print("Cart records processed:", len(records_cart))
    print("Cart item records processed:", len(records_item))

except Exception as e:
    print("Error during loading:", e)

finally:
    engine.dispose()