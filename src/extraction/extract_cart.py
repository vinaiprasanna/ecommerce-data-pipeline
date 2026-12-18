import json
import requests
from pathlib import Path

API_URL = "https://dummyjson.com/carts"

limit=30
skip=0
total_cart=[]
total=None

while total is None or skip < total:
    pram={
        "limit":limit,"skip":skip
    }
    response = requests.get(API_URL,params=pram,timeout=30)
    response.raise_for_status()
    data = response.json()
    carts = data["carts"]
    total = data["total"]
    total_cart.extend(data["carts"])
    print(f"fetched {len(carts)} out of {total}")
    
    if not carts:
        break
    
    skip += len(carts)

output_dir = Path("data/raw")
output_dir.mkdir(parents=True,exist_ok=True)
outputs={
    "carts":carts,
    "total":total
}
with open(output_dir/"carts.json","w",encoding="utf-8")as file:
    json.dump(outputs,file,indent=4)

print("File uploded successfully")