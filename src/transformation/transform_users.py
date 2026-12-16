
import pandas as pd
import json

# Read raw JSON data
with open("data/raw/users.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# Extract user records
users = data["users"]

# Convert records into DataFrame
df = pd.DataFrame(users)

# Inspect raw dataset
print("Original Dataset:")
print(df.head())

print("\nDataset Information:")
print(df.info())

# Select required columns
df = df[
    [
        "id",
        "firstName",
        "lastName",
        "age",
        "email",
        "gender",
        "phone"
    ]
]

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate records
df = df.drop_duplicates(subset=["id"])

# Remove records without essential information
df = df.dropna(subset=["id", "email"])

# Save cleaned dataset
df.to_csv("data/processed/cleaned_users.csv", index=False)

print("\nTransformation completed!")
print("Cleaned records:", len(df))
