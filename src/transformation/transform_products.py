import pandas as pd
import json

with open("data/raw/products.json","r",encoding="utf-8")as file:
    data=json.load(file)

products = data["products"]

df=pd.DataFrame(products)

print("Original Dataset")
print(df.head())

print("information about the dataset")
print(df.info())

df=df[["id","title","category","price","discountPercentage","stock","rating","brand"]]

print("Missing values")
print(df.isnull().sum())

print(df.drop_duplicates(subset=["id"]))

print(df.dropna(subset=["id","price"]))

df.to_csv("data/processed/cleaned_products.csv",index=False)

print("Transformation completed")
print("after cleaning",len(df))
