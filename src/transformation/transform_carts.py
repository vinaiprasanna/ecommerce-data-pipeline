import pandas as pd
from pathlib import Path
import json

path = Path("data/raw/carts.json")

with open(path,"r",encoding="utf-8") as file:
    data=json.load(file)

carts = data["carts"]

df=pd.DataFrame(carts)

print("first five rows of the data frome")
print(df.head())

print("information about the table")
print(df.info())
carts_df = pd.DataFrame([
    {
        "id": cart["id"],
        "user_id": cart["userId"],
        "total": cart["total"],
        "discounted_total": cart["discountedTotal"],
        "total_products": cart["totalProducts"],
        "total_quantity": cart["totalQuantity"]
    }
    for cart in carts
])
cart_items = []

for cart in carts:
    for product in cart["products"]:
        cart_items.append({
            "cart_id": cart["id"],
            "product_id": product["id"],
            "title": product["title"],
            "price": product["price"],
            "quantity": product["quantity"],
            "total": product["total"],
            "discount_percentage": product["discountPercentage"],
            "discounted_total": product["discountedTotal"]
        })

cart_items_df = pd.DataFrame(cart_items)
print("number of coumns with null valus")
print(carts_df.isnull().sum())
print(cart_items_df.isnull().sum())
print("removing duplucate elements")
print(carts_df.drop_duplicates(subset=["id"]))
print(cart_items_df.drop_duplicates(subset=["cart_id"]))
print("removing non valuable products")
print(carts_df.dropna(subset=["id","user_id"]))
print(cart_items_df.dropna(subset=["cart_id","product_id"]))

carts_df.to_csv("data/processed/carts.csv", index=False)

cart_items_df.to_csv("data/processed/cart_items.csv", index=False)