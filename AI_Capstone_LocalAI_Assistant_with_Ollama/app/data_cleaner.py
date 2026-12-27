import pandas as pd



# Load original dataset
df = pd.read_csv("C:\\Users\\Niteesh S Naik\\OneDrive\\Desktop\\Ollama Internship\\AI_Capstone_LocalAI_Assistant_with_Ollama\\data\\sample\\sample_dataset.csv")

print("===== ORIGINAL DATASET =====")
print(df.head())

print("\n===== DATASET INFORMATION =====")
print(df.info())

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Make a copy before cleaning
cleaned_df = df.copy()

# Identify numeric and categorical columns
numeric_columns = cleaned_df.select_dtypes(
    include=["number"]
).columns

categorical_columns = cleaned_df.select_dtypes(
    include=["object", "category"]
).columns

# Calculate missing percentages
missing_percentage = (
    cleaned_df.isnull().mean() * 100
)

# Drop columns with more than 40% missing values
columns_to_drop = missing_percentage[
    missing_percentage > 40
].index

cleaned_df.drop(
    columns=columns_to_drop,
    inplace=True
)

# Impute numerical columns using median
for column in numeric_columns:
    if column in cleaned_df.columns:
        if cleaned_df[column].isnull().any():
            cleaned_df[column] = cleaned_df[column].fillna(
                cleaned_df[column].median()
            )

# Impute categorical columns using mode
for column in categorical_columns:
    if column in cleaned_df.columns:
        if cleaned_df[column].isnull().any():
            mode_value = cleaned_df[column].mode()

            if not mode_value.empty:
                cleaned_df[column] = cleaned_df[column].fillna(
                    mode_value.iloc[0]
                )
            else:
                cleaned_df[column] = cleaned_df[column].fillna(
                    "Unknown"
                )

print("\n===== CLEANING COMPLETED =====")
print(cleaned_df.isnull().sum())

# Final missing value verification

print("\n===== FINAL VERIFICATION =====")

print(cleaned_df.isnull().sum())

total_missing = cleaned_df.isnull().sum().sum()

print("\nTotal missing values:", total_missing)

assert total_missing == 0, "Dataset still contains missing values!"

print("\nSUCCESS: Dataset contains zero missing values!")

# Save cleaned dataset

cleaned_df.to_csv(
    "C:\\Users\\Niteesh S Naik\\OneDrive\\Desktop\\Ollama Internship\\AI_Capstone_LocalAI_Assistant_with_Ollama\\data\\sample\\cleaned_dataset.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")