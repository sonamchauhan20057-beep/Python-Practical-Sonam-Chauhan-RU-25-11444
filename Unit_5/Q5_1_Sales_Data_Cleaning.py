# Name: Sonam Chauhan
# Roll Number: RU-25-11444
# Unit: 5
# Question: 5.1
# Program: End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

data = {
    "Order_ID": list(range(1001, 1016)),
    "Date": ["2026-12-01", "2026-12-01", "2026-12-02", "2026-12-02",
             "2026-12-03", "2026-12-03", "2026-12-04", "2026-12-04",
             "2026-12-05", "2026-12-05", "2026-12-06", "2026-12-06",
             "2026-12-07", "2026-12-07", "2026-12-08"],
    "Region": ["North", "South", "East", "West", "North", "South", "East",
               "West", "North", "South", "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing", "Food"],
    "Product": ["Phone", "Shirt", "Rice", "Headphones", "Jeans", "Oil",
                "Laptop", "Jacket", "Wheat", "Tablet", "Shoes", "Tea",
                "Camera", "T-shirt", "Sugar"],
    "Units_Sold": [2, 3, 5, np.nan, 2, 6, 1, 2, 4, 1, np.nan, 5, 2, 3, 7],
    "Unit_Price": [15000, 800, 60, 2000, 1200, 150, 55000, 2500,
                   45, 18000, 2200, 300, np.nan, 700, 50]
}

df = pd.DataFrame(data)
# Add two duplicate rows as required by the practical statement.
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)
df.to_csv("sales_data.csv", index=False)

print("===== ORIGINAL DATA =====")
print(df.to_string(index=False))

df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Series arithmetic and index alignment.
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n===== CLEANED DATA =====")
print(df.to_string(index=False))
print("\nFiltered using loc (North region):")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\nFiltered using iloc (first five rows):")
print(df.iloc[:5, :])

print("\n===== REGION SUMMARY =====")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n===== CATEGORY SUMMARY =====")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n===== DESCRIPTIVE STATISTICS =====")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved sales_data.csv and cleaned_sales.csv")
