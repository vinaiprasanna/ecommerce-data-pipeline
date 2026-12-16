import requests
import json
from pathlib import Path

API_URL = "https://dummyjson.com/users"

limit = 30
skip = 0
total = None
all_users = []

while total is None or skip < total:

    params = {
        "limit": limit,
        "skip": skip
    }

    response = requests.get(API_URL, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()
    
    users = data["users"]
    total = data["total"]

    all_users.extend(users)

    print(f"Fetched {len(users)} users. Total collected: {len(all_users)}")

    if not users:
        break

    skip += len(users)

# Save all extracted records
output_dir = Path("data/raw")
output_dir.mkdir(parents=True, exist_ok=True)

output_data = {
    "total": total,
    "users": all_users
}

with open(output_dir / "users.json", "w", encoding="utf-8") as file:
    json.dump(output_data, file, indent=4)

print("\nExtraction completed!")
print("Total records:", len(all_users))
print("Saved to:", output_dir / "users.json")
