
import pandas as pd
import matplotlib.pyplot as plt

# Load sales data and parse the date column
df = pd.read_csv(
    "data/sales_large.csv",
    parse_dates=["Date"]
)

# Calculate revenue, costs and gross profit
df["Revenue"] = df["Unit_Price"] * df["Quantity"]
df["Total_Cost"] = df["Unit_Cost"] * df["Quantity"]
df["Profit"] = df["Revenue"] - df["Total_Cost"]

# Extract monthly periods for trend analysis
df["Year_Month"] = df["Date"].dt.to_period("M")


# Monthly revenue trends

# Group revenue by month and sort chronologically
monthly_revenue = (
    df.groupby("Year_Month")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Year_Month")
)

plt.figure(figsize=(10, 5))

# Convert monthly periods to strings for the x-axis
plt.plot(
    monthly_revenue["Year_Month"].astype(str),
    monthly_revenue["Revenue"],
    marker="o",
    color="royalblue"
)

plt.title("Monthly Revenue Trends")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


# Revenue by product

# Rank products by total revenue, highest first
product_revenue = (
    df.groupby("Product")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Revenue", ascending=False)
)

plt.figure(figsize=(10, 5))

plt.bar(
    product_revenue["Product"],
    product_revenue["Revenue"],
    color="steelblue"
)

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (£)")

# Rotate labels to avoid overlapping product names
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Profit by region

# Calculate total profit for each region
# Sort ascending so the most profitable region appears at the top
region_profit = (
    df.groupby("Region")["Profit"]
    .sum()
    .reset_index()
    .sort_values("Profit")
)

plt.figure(figsize=(10, 5))

plt.barh(
    region_profit["Region"],
    region_profit["Profit"],
    color="seagreen"
)

plt.title("Profit by Region")
plt.xlabel("Profit (£)")
plt.ylabel("Region")
plt.tight_layout()
plt.show()


# Revenue contribution by category

# Calculate total revenue for each product category
category_revenue = (
    df.groupby("Category")["Revenue"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(7, 7))

# Show each category's share of total revenue
plt.pie(
    category_revenue["Revenue"],
    labels=category_revenue["Category"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Revenue Contribution by Category")
plt.tight_layout()
plt.show()
