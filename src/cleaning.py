
import pandas as pd

# Load the raw retail sales dataset
df = pd.read_csv("data/sales_dirty.csv")

# Inspect the original dataset
print("\nOriginal dataset:")
print(df)

rows, columns = df.shape
print(f"Original number of rows: {rows}")

print("\nOriginal data types:")
print(df.dtypes)

# Convert numerical columns and handle invalid values
df["Quantity"] = pd.to_numeric(
    df["Quantity"], errors="coerce"
)

df["Unit_Price"] = pd.to_numeric(
    df["Unit_Price"], errors="coerce"
)

df["Unit_Cost"] = pd.to_numeric(
    df["Unit_Cost"], errors="coerce"
)

# Convert dates before removing missing values
df["Date"] = pd.to_datetime(
    df["Date"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Inspect missing values after conversion
print("\nMissing values:")
print(df.isna().sum())

# Replace missing regions with Unknown
df["Region"] = df["Region"].fillna("Unknown")

# Remove records missing essential transaction information
df = df.dropna(
    subset=["Quantity", "Unit_Price", "Unit_Cost", "Date"]
)

# Standardize text formatting
df["Region"] = df["Region"].str.strip().str.title()
df["Product"] = df["Product"].str.strip().str.title()

# Remove duplicate records after standardization
print("\nDuplicate records:")
print(df.duplicated().sum())

df = df.drop_duplicates()

# Validate numerical values for sales-only transactions
df = df[
    (df["Quantity"] > 0) &
    (df["Quantity"] % 1 == 0) &
    (df["Unit_Price"] > 0) &
    (df["Unit_Cost"] >= 0)
].copy()

# Convert validated quantities to integers
df["Quantity"] = df["Quantity"].astype(int)

# Display the cleaned dataset
print("\nCleaned dataset:")
print(df)

print("\nFinal shape:")
print(df.shape)

print("\nFinal data types:")
print(df.dtypes)

# Verify the cleaning results
print("\nRemaining missing values:")
print(df.isna().sum())

print("\nRemaining duplicates:")
print(df.duplicated().sum())

# Export the cleaned dataset for further analysis
df.to_csv("data/sales_cleaned.csv", index=False)

print("\nCleaned dataset exported successfully.")
