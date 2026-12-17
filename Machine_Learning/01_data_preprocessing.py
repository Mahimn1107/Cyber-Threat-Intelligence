
import pandas as pd
from sklearn.model_selection import train_test_split

# Load training dataset
df = pd.read_csv("Dataset/UNSW_NB15_training-set.csv")

# Remove unnecessary columns
X = df.drop(columns=["id", "attack_cat", "label"])

# Target variable
y = df["label"]

# Convert categorical columns into numerical values
X = pd.get_dummies(X, columns=["proto", "service", "state"], dtype=int)

# Split data into training and testing parts
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Data preprocessing completed!")

print("Training data shape:", X_train.shape)
print("Testing data shape:", X_test.shape)

print("\nTraining labels:")
print(y_train.value_counts())

print("\nTesting labels:")
print(y_test.value_counts())
