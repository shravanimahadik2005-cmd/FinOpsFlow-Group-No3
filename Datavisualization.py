
# STEP 6: DATA VISUALIZATION

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Cleaned Dataset
df = pd.read_csv("cleaned_cloud_cost.csv")

sns.set_theme(style="whitegrid")

# Graph 1: Cloud Provider Wise Cost

plt.figure(figsize=(8, 5))

sns.barplot(data=df, x="Cloud_Provider",
            y="Cost", estimator=sum)

plt.title("Cloud Provider Wise Cost")
plt.xlabel("Cloud Provider")
plt.ylabel("Total Cost")

plt.savefig("Provider_Cost.png")
plt.show()


# Graph 2: Department Wise Cost

plt.figure(figsize=(8, 5))

sns.barplot(data=df, x="Department",
            y="Cost", estimator=sum)

plt.title("Department Wise Cloud Cost")
plt.xlabel("Department")
plt.ylabel("Total Cost")

plt.savefig("Department_Cost.png")
plt.show()


# Graph 3: Service Wise Cost

plt.figure(figsize=(8, 5))

sns.barplot(data=df, x="Service",
            y="Cost", estimator=sum)

plt.title("Service Wise Cloud Cost")
plt.xlabel("Service")
plt.ylabel("Total Cost")

plt.xticks(rotation=20)

plt.savefig("Service_Cost.png")
plt.show()


# Graph 4: Monthly Cloud Cost

df["Date"] = pd.to_datetime(
    df["Date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

df["Month"] = df["Date"].dt.to_period("M")

monthly_cost = df.groupby("Month")["Cost"].sum()

plt.figure(figsize=(10, 5))

monthly_cost.plot(kind="line", marker="o")

plt.title("Monthly Cloud Cost Trend")
plt.xlabel("Month")
plt.ylabel("Total Cost")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("Monthly_Cost.png")
plt.show()

print("All Graphs Created Successfully!")
