
import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Load the saved model
saved = joblib.load("Machine_Learning/random_forest_model.pkl")
model = saved["model"]
features = saved["features"]

# Load the official testing dataset
df_test = pd.read_csv("Dataset/UNSW_NB15_testing-set.csv")

# Separate features and target
X_test = df_test.drop(columns=["id", "attack_cat", "label"])
y_test = df_test["label"]

# Encode categorical columns
X_test = pd.get_dummies(
    X_test,
    columns=["proto", "service", "state"],
    dtype=int
)

# Match the training feature columns
X_test = X_test.reindex(columns=features, fill_value=0)

# Predict
y_pred = model.predict(X_test)

# Evaluate
print("OFFICIAL TEST DATASET RESULTS")
print("Accuracy:", accuracy_score(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
