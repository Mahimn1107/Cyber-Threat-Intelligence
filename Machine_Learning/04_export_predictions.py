
import pandas as pd
import joblib

from sklearn.metrics import accuracy_score

# Load saved model
saved = joblib.load("Machine_Learning/random_forest_model.pkl")
model = saved["model"]
features = saved["features"]

# Load official test dataset
df = pd.read_csv("Dataset/UNSW_NB15_testing-set.csv")

# Prepare features
X = df.drop(columns=["id", "attack_cat", "label"])

X = pd.get_dummies(
    X,
    columns=["proto", "service", "state"],
    dtype=int
)

X = X.reindex(columns=features, fill_value=0)

# Generate predictions
predictions = model.predict(X)

# Create export dataset
results = pd.DataFrame({
    "id": df["id"],
    "actual_label": df["label"],
    "predicted_label": predictions,
    "attack_category": df["attack_cat"]
})

# Save CSV
results.to_csv(
    "PowerBI_Dashboard/model_predictions.csv",
    index=False
)

print("Predictions exported successfully!")
print(results.head())
