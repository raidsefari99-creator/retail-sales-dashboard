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


print(df["Revenue"].sum())
print(df["Revenue"].mean())
print(df["Revenue"].max())
print(df["Revenue"].min())