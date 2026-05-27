import pandas as pd
import numpy as np
rng = np.random.default_rng(42)
def assign_category(products):
    product_category = {
        "Watch": "Electronics",
        "Laptop": "Electronics",
        "PC": "Electronics",
        "TV": "Electronics",
        "Headphones": "Electronics",
        "T-shirt": "Clothing",
        "3-quarters": "Clothing",
        "Pyjama": "Clothing",
        "Saree": "Clothing",
        "Underwear": "Clothing",
        "Pizza": "Food",
        "Burger": "Food",
        "Pasta": "Food",
        "Cake": "Food",
        "Fried-Chicken": "Food",
        "Pencil": "Stationery",
        "Pen": "Stationery",
        "Eraser": "Stationery",
        "Calculator": "Stationery",
        "Sharpener": "Stationery"}
    return product_category[products]
products = ["Watch", "Laptop", "PC", "TV", "Headphones", "T-shirt", "3-quarters", "Pyjama", "Saree", "Underwear", "Pizza", "Burger", "Pasta", "Cake", "Fried-Chicken", "Pencil", "Pen", "Eraser", "Calculator", "Sharpener"]
rng.shuffle(products)
data = {
    "Products" : products,
    "Stock" : rng.integers(low = 1, high = 50, size = 20),
    "Price" : rng.integers(low = 20, high = 500, size = 20)
}
df = pd.DataFrame(data)
df["Category"] = df["Products"].apply(assign_category)
cat_col = df.pop("Category")
df.insert(1,"Category",cat_col)
df.index = range(1, len(df) + 1)
df["Status"] = "In Stock"
df.loc[df["Stock"] < 10, "Status"] = "Low Stock"
df["Total Value"] = df["Stock"] * df["Price"]
print(df.groupby("Category")["Total Value"].sum())
print(df)
df[df["Status"] == "Low Stock"].to_csv("Low Stock.csv", index = False)