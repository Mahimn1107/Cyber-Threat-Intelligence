
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Load dataset
df = pd.read_csv("Dataset/UNSW_NB15_training-set.csv")

# Prepare features and target
X = df.drop(columns=["id", "attack_cat", "label"])
y = df["label"]

# Encode categorical columns
X = pd.get_dummies(
    X,
    columns=["proto", "service", "state"],
    dtype=int
)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1,
    class_weight="balanced"
)

# Train model
print("Training Random Forest model...")
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
print("\nModel Accuracy:", accuracy_score(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Save model and feature columns
joblib.dump(
    {"model": model, "features": X.columns.tolist()},
    "Machine_Learning/random_forest_model.pkl"
)

print("\nModel saved successfully!")
