import pandas as pd
import heapq
from collections import defaultdict

# Load datasets
products = pd.read_csv("data/products.csv")
activity = pd.read_csv("data/user_activity.csv")

weights = {
    "search": 1,
    "cart": 3,
    "purchase": 5
}

# -----------------------------
# USER SCORES
# -----------------------------

user_scores = defaultdict(dict)

for _, row in activity.iterrows():

    user = row["UserID"]
    product = row["ProductID"]
    action = row["Action"]

    score = weights[action]

    if product not in user_scores[user]:
        user_scores[user][product] = 0

    user_scores[user][product] += score

print("\n===== USER SCORES =====")

for user, scores in user_scores.items():
    print(user, scores)

# -----------------------------
# TOP PRODUCTS
# -----------------------------

print("\n===== TOP PRODUCTS FOR EACH USER =====")

for user, scores in user_scores.items():

    top_products = heapq.nlargest(
        2,
        scores.items(),
        key=lambda x: x[1]
    )

    print(f"\nUser: {user}")

    for product_id, score in top_products:

        product_name = products[
            products["ProductID"] == product_id
        ]["ProductName"].values[0]

        print(f"{product_name} --> Score {score}")

# -----------------------------
# CATEGORY RECOMMENDATIONS
# -----------------------------

print("\n===== PRODUCTS BY CATEGORY =====")

categories = products["Category"].unique()

for category in categories:

    print(f"\nCategory: {category}")

    category_products = products[
        products["Category"] == category
    ]

    sorted_products = category_products.sort_values(
        by="Rating",
        ascending=False
    )

    print(sorted_products[["ProductName", "Rating"]])

# -----------------------------
# SIMILAR PRODUCTS
# -----------------------------

print("\n===== SIMILAR PRODUCTS =====")

selected_product = "P103"

selected_category = products[
    products["ProductID"] == selected_product
]["Category"].values[0]

similar_products = products[
    (products["Category"] == selected_category)
    &
    (products["ProductID"] != selected_product)
]

print(
    f"\nProducts similar to {selected_product}:"
)

print(
    similar_products[
        ["ProductID", "ProductName", "Category"]
    ]
)