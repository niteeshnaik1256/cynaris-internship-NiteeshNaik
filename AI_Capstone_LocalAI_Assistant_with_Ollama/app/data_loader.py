import pandas as pd

# Load the sample dataset
df = pd.read_csv("data/sample/sample_dataset.csv")

# Display dataset information
print("\n===== DATASET INFORMATION =====")

print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\n===== FIRST 5 ROWS =====")
print(df.head())