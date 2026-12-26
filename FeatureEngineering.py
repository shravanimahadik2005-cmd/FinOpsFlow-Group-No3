
# STEP 7: FEATURE ENGINEERING

import pandas as pd

# Load Cleaned Dataset
df = pd.read_csv("cleaned_cloud_cost.csv")

# 1. Convert Date Column
df["Date"] = pd.to_datetime(
    df["Date"], format="mixed",
    dayfirst=True, errors="coerce"
)

# 2. Extract Year
df["Year"] = df["Date"].dt.year

# 3. Extract Month
df["Month"] = df["Date"].dt.month

# 4. Extract Day
df["Day"] = df["Date"].dt.day

# 5. Create Cost Difference
df["Cost_Difference"] = df["Cost"] - df["Budget"]

# 6. Create Budget Status
df["Budget_Status"] = df.apply(
    lambda row: "Over Budget"
    if row["Cost"] > row["Budget"]
    else "Within Budget",
    axis=1
)

# 7. Create Cost Category
df["Cost_Category"] = pd.cut(
    df["Cost"],
    bins=[-float("inf"), 100, 300, float("inf")],
    labels=["Low", "Medium", "High"]
)

# 8. Save New Dataset
df.to_csv("Feature_Engineered_Cloud_Cost.csv", index=False)

# Display Results
print("Feature Engineering Completed Successfully!")

print("\nNew Columns:")
print(df.columns)

print("\nFirst Five Records:")
print(df.head())

print("\nBudget Status:")
print(df["Budget_Status"].value_counts())

print("\nFinal Dataset Shape:")
print(df.shape)
