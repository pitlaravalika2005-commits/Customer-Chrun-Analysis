import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset.csv")

print("🔹 First 5 Rows:")
print(df.head())

# Convert categorical to numeric
df['Gender'] = df['Gender'].map({'Male': 0, 'Female': 1})
df['Churn'] = df['Churn'].map({'No': 0, 'Yes': 1})

# Basic Analysis
print("\n🔹 Churn Count:")
print(df['Churn'].value_counts())

# Average monthly charges by churn
print("\n🔹 Avg Monthly Charges:")
print(df.groupby('Churn')['Monthly_Charges'].mean())

# Visualization
plt.figure()
df['Churn'].value_counts().plot(kind='bar')
plt.title("Customer Churn Count")
plt.xlabel("Churn (0=No, 1=Yes)")
plt.ylabel("Count")
plt.show()