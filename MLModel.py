
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load Feature Engineered Dataset
df = pd.read_csv("Feature_Engineered_Cloud_Cost.csv")

print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

# Select Target Variable
y = df["Cost"]

# Select Input Features
X = df.drop(
    columns=[
        "Cost",
        "Date",
        "Cost_Difference",
        "Budget_Status",
        "Cost_Category"
    ],
    errors="ignore"
)

# Convert Categorical Data into Numerical Data
X = pd.get_dummies(X, drop_first=True)

# Handle Missing Values
X = X.fillna(X.median())

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create Random Forest Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train Model
model.fit(X_train, y_train)

# Predict Cloud Cost
y_pred = model.predict(X_test)

print("Machine Learning Model Trained Successfully!")