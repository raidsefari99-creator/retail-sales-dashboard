import pandas as pd

df = pd.read_csv("data/sales.csv")


print(df.head(3))
print(df.tail(2))
rows, columns = df.shape

print(f"Total rows: {rows}")
print(f"Total columns: {columns}")

print(df.columns)
print(df.dtypes)
print(df.describe())