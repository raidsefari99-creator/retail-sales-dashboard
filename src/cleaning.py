
import pandas as pd

# Load the raw retail sales dataset
df = pd.read_csv("data/sales_dirty.csv")

# Display the original dataset
print(df)

# Identify the number of rows and columns
rows, columns = df.shape
print(f"Number of rows is: {rows}")

# Count missing values in each column
print(df.isna().sum())

# Count duplicate records
print(df.duplicated().sum())

# Remove exact duplicate records
df = df.drop_duplicates()

# Replace missing region values with "Unknown"
df["Region"] = df["Region"].fillna("Unknown")

# Remove records with missing quantities or unit prices
df = df.dropna(subset=["Quantity", "Unit_Price"])

# Remove surrounding spaces and standardize region names
df["Region"] = df["Region"].str.strip().str.title()

# Standardize product names for consistent analysis
df["Product"] = df["Product"].str.strip().str.title()

# Remove invalid quantities (zero or negative)
# The dataset represents sales transactions, not returns
df = df[df["Quantity"] > 0]

# Display the cleaned dataset
print("\nCleaned dataset:")
print(df)

# Display the final dimensions of the cleaned dataset
print(df.shape)
