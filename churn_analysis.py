# ==============================
# CUSTOMER CHURN ANALYSIS PROJECT
# ==============================

# STEP 1: Import required libraries
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score

# STEP 2: Load dataset
df = pd.read_csv("customer_churn.csv")
print("Dataset loaded successfully!\n")
print(df.head())

# STEP 3: Drop unnecessary column
if "customerID" in df.columns:
    df.drop("customerID", axis=1, inplace=True)

# STEP 4: Handle missing values
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df.fillna(df.mean(numeric_only=True), inplace=True)

print("\nMissing values handled!")

# STEP 5: Encode categorical variables
label_encoder = LabelEncoder()

for col in df.select_dtypes(include=['object']).columns:
    df[col] = label_encoder.fit_transform(df[col])

print("Categorical variables encoded!")

# STEP 6: Feature selection (X) and Target (y)
X = df.drop("Churn", axis=1)
y = df["Churn"]

# STEP 7: Split data into Training (80%) and Testing (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Data split into training and testing sets!")

# STEP 8: Model selection & training
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

print("Model training completed!")

# STEP 9: Predictions
y_pred = model.predict(X_test)

# STEP 10: Model evaluation
accuracy = accuracy_score(y_test, y_pred)
roc_auc = roc_auc_score(y_test, y_pred)

print("\n================ MODEL EVALUATION ================")
print(f"Accuracy: {accuracy:.2f}")
print(f"ROC-AUC Score: {roc_auc:.2f}")
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

print("=================================================")
