
# STEP 5: EXPLORATORY DATA ANALYSIS

import pandas as pd
import numpy as np

# Load Cleaned Dataset
df = pd.read_csv("cleaned_cloud_cost.csv")

# 1. Total Cloud Cost
print("Total Cloud Cost:")
print(df["Cost"].sum())

# 2. Average Cloud Cost
print("\nAverage Cloud Cost:")
print(df["Cost"].mean())

# 3. Maximum Cloud Cost
print("\nMaximum Cloud Cost:")
print(df["Cost"].max())

# 4. Minimum Cloud Cost
print("\nMinimum Cloud Cost:")
print(df["Cost"].min())

# 5. Total Budget
print("\nTotal Budget:")
print(df["Budget"].sum())

# 6. Provider Wise Cost
print("\nCloud Provider Wise Cost:")
print(df.groupby("Cloud_Provider")["Cost"].sum())

# 7. Department Wise Cost
print("\nDepartment Wise Cost:")
print(df.groupby("Department")["Cost"].sum())

# 8. Service Wise Cost
print("\nService Wise Cost:")
print(df.groupby("Service")["Cost"].sum())

print("\nEDA Completed Successfully!")
