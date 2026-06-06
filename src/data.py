import pandas as pd

# Product Dataset
products = [
    ["P101", "Nike Shoes", "Footwear", 4.5],
    ["P102", "Adidas Shoes", "Footwear", 4.3],
    ["P103", "Apple iPhone", "Electronics", 4.8],
    ["P104", "Samsung Galaxy", "Electronics", 4.6],
    ["P105", "Wooden Chair", "Furniture", 4.2]
]

products_df = pd.DataFrame(
    products,
    columns=["ProductID", "ProductName", "Category", "Rating"]
)

products_df.to_csv("data/products.csv", index=False)

# User Activity Dataset
users = [
    ["U001", "P101", "search"],
    ["U001", "P103", "purchase"],
    ["U001", "P104", "cart"],

    ["U002", "P102", "purchase"],
    ["U002", "P101", "search"],
    ["U002", "P105", "cart"],

    ["U003", "P103", "purchase"],
    ["U003", "P104", "search"],
    ["U003", "P101", "cart"]
]

users_df = pd.DataFrame(
    users,
    columns=["UserID", "ProductID", "Action"]
)

users_df.to_csv("data/user_activity.csv", index=False)

print("Datasets created successfully!")