import pandas as pd
import numpy as np

rng = np.random.default_rng(42)

products = {
    "Laptop": {
        "Category": "Electronics",
        "Unit_Price": 800,
        "Unit_Cost": 550
    },
    "Mouse": {
        "Category": "Accessories",
        "Unit_Price": 25,
        "Unit_Cost": 10
    },
    "Keyboard": {
        "Category": "Accessories",
        "Unit_Price": 50,
        "Unit_Cost": 25
    },
    "Monitor": {
        "Category": "Electronics",
        "Unit_Price": 200,
        "Unit_Cost": 130
    },
    "Desk": {
        "Category": "Furniture",
        "Unit_Price": 300,
        "Unit_Cost": 180
    },
    "Chair": {
        "Category": "Furniture",
        "Unit_Price": 150,
        "Unit_Cost": 90
    },
    "Headphones": {
        "Category": "Accessories",
        "Unit_Price": 60,
        "Unit_Cost": 30
    }
}

regions = [
    "London",
    "Bristol",
    "Manchester",
    "Birmingham",
    "Leeds",
    "Liverpool"
]

dates = pd.date_range(
    start="2026-01-01",
    end="2026-12-31",
    freq="D"
)




# Initialize an empty list to store transactions
records = []

# Generate 5,000 synthetic sales transactions
for i in range(5000):

    # Randomly select a product
    product = rng.choice(list(products.keys()))

    # Create a transaction using the product catalogue
    transaction = {
        "Order_ID": 1001 + i,
        "Date": rng.choice(dates),
        "Product": product,
        "Category": products[product]["Category"],
        "Region": rng.choice(regions),
        "Quantity": rng.integers(1, 11),
        "Unit_Price": products[product]["Unit_Price"],
        "Unit_Cost": products[product]["Unit_Cost"]
    }

    # Add the transaction to the records list
    records.append(transaction)

# Convert the list of dictionaries into a DataFrame
df = pd.DataFrame(records)

# Sort transactions chronologically
df = df.sort_values(by="Date").reset_index(drop=True)

# Preview the generated dataset
print("\nDataset preview:")
print(df.head())

# Display dataset dimensions
print("\nDataset shape:")
print(df.shape)

# Check missing values
print("\nMissing values:")
print(df.isna().sum())

# Check duplicate rows
print("\nDuplicate rows:")
print(df.duplicated().sum())

# Check unique order IDs
print("\nUnique order IDs:")
print(df["Order_ID"].nunique())

# Check unique products and regions
print(f"\nUnique products: {df['Product'].nunique()}")
print(f"Unique regions: {df['Region'].nunique()}")

# Export the generated dataset
df.to_csv("data/sales_large.csv", index=False)

print("\nDataset successfully generated!")
