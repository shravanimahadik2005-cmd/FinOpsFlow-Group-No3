
# STEP 4: DATA CLEANING

import pandas as pd

# Load Dataset
df = pd.read_csv("cloud_cost.csv")

# 1. Check Dataset Shape
print("Dataset Shape:")
print(df.shape)

# 2. Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Check Duplicate Records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 4. Check Data Types
print("\nData Types:")
print(df.dtypes)

# 5. Convert Date Column
df["Date"] = pd.to_datetime(
    df["Date"],
    dayfirst=True,
    errors="coerce"
)

# 6. Remove Duplicate Records
df = df.drop_duplicates()

# 7. Save Cleaned Dataset
df.to_csv("cleaned_cloud_cost.csv", index=False)

print("\nData Cleaning Completed Successfully!")

print("Final Dataset Shape:")
print(df.shape)
