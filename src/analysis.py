import pandas as pd

df = pd.read_csv("data/sales.csv")

df["Revenue"] = df["Unit_Price"] * df["Quantity"]
df["Total_Cost"] = df["Unit_Cost"] * df["Quantity"]
df["Profit"] = df["Revenue"] - df["Total_Cost"]
df["Profit_Margin"] = (df["Profit"] / df["Revenue"])*100

total_revenue = df["Revenue"].sum()
total_cost = df["Total_Cost"].sum()
total_profit = df["Profit"].sum()
overall_margin = (total_profit / total_revenue) * 100

print(f"Total revenue: £{total_revenue}")
print(f"Total cost: £{total_cost}")
print(f"Total profit: £{total_profit}")
print(f"Overall profit margin: {overall_margin:.2f}%")

london_sales = df[df["Region"] == "London"]


Revenue_calc500 = df[df["Revenue"] > 500]



print("\nLondon sales:")
print(london_sales)

print("\nTransactions above £500:")
print(Revenue_calc500)

product_performance = df.groupby("Product")[
    ["Revenue", "Profit", "Quantity"]].sum().reset_index()
print("\nproduct performance:")
print(product_performance)

# product_revenue = df.groupby("Product")["Revenue"].sum()
# print("\nRevenue by product:")
# print(product_revenue)

Category_profit = df.groupby("Category")["Profit"].sum()
print("\nProfit by category:")
print(Category_profit)

# product_quantity = df.groupby("Product")[
#     "Quantity"
# ].sum()
# print("\nQuantity sold by product:")
# print(product_quantity)

region_revenue = df.groupby("Region")["Revenue"].sum()
print("\nRevenue by region:")
print(region_revenue)

Category_summary = df.groupby("Category").agg({
    "Revenue": "sum",
    "Profit": "sum",
    "Quantity": "sum",
    
})


Category_summary = Category_summary.reset_index()
print("\nCategory performance summary:")
print(Category_summary)


# Sort products by revenue
product_performance = product_performance.sort_values(
    by="Revenue",
    ascending=False
)

print("\nProducts sorted by revenue:")
print(product_performance)

# Top three products by profit
top_products = product_performance.nlargest(3, "Profit")

print("\nTop 3 products by profit:")
print(top_products)

# Bottom two products by revenue
low_products = product_performance.nsmallest(2, "Revenue")

print("\nBottom 2 products by revenue:")
print(low_products)

# Best-selling product
highest_index = product_performance["Quantity"].idxmax()

best_selling_product = product_performance.loc[
    highest_index, "Product"
]

highest_quantity = product_performance.loc[
    highest_index, "Quantity"
]

print(f"\nBest-selling product: {best_selling_product}")
print(f"Units sold: {highest_quantity}")

# Sort categories by profit
Category_summaryategory_summary = Category_summary.sort_values(
    by="Profit",
    ascending=False
)

print("\nCategories sorted by profit:")
print(Category_summary)

# Rank products by revenue
product_performance["Revenue_Rank"] = (
    product_performance["Revenue"].rank(
        ascending=False,
        method="dense"
    ).astype(int)
)

print("\nProduct revenue rankings:")
print(product_performance)


