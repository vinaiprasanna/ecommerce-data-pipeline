import json
from pathlib import Path
import requests

API_URL="https://dummyjson.com/products"

limit = 30
skip =0
total = None
all_products=[]

while total is None or skip < total:
    prms={
        "skip": skip,
        "limit": limit
    }
    response = requests.get(API_URL,params=prms,timeout=30)
    response.raise_for_status()
    
    data = response.json()
    products = data["products"]
    total=data["total"]
    
    all_products.extend(products)
    print(f"fetched {len(data["products"])} out of {data["total"]}")
    
    if not products:
        break
    
    skip += len(data["products"])
    
output_dir =Path("data/raw")
output_dir.mkdir(parents=True,exist_ok=True)
outputs={
    "total":total,
    "products":all_products
}
with open(output_dir / "products.json","w",encoding="utf-8") as file:
    json.dump(outputs,file,indent=4)
    
print("\nExtraction completed!")
print("Total records:", len(all_products))
print("Saved to:", output_dir / "users.json")

    