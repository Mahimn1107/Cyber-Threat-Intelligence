
import pandas as pd

# Load the training dataset
df = pd.read_csv("Dataset/UNSW_NB15_training-set.csv")

# Display basic information
print("Dataset loaded successfully!")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nDataset information:")
df.info()



# Analyse normal vs attack traffic

print("\nNormal vs Attack Traffic:")
print(df["label"].value_counts())

print("\nAttack Category Distribution:")
print(df["attack_cat"].value_counts())

# Calculate percentages
print("\nTraffic Percentage:")
print(df["label"].value_counts(normalize=True) * 100)



import matplotlib.pyplot as plt
import seaborn as sns

# Attack category distribution
plt.figure(figsize=(10, 6))

sns.countplot(
    data=df,
    x="attack_cat",
    order=df["attack_cat"].value_counts().index
)

plt.title("Cyber Attack Category Distribution")
plt.xlabel("Attack Category")
plt.ylabel("Number of Records")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("Python_Analysis/attack_distribution.png")
plt.show()



# Check missing values
print("\nMissing Values:")
print(df.isnull().sum().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Check normal and attack records
print("\nLabel Distribution:")
print(df["label"].value_counts())


print("\n===== DATA QUALITY REPORT =====")

print("Total Missing Values:", df.isnull().sum().sum())

print("Total Duplicate Rows:", df.duplicated().sum())

print("\nMissing Values Per Column:")
print(df.isnull().sum()[df.isnull().sum() > 0])
