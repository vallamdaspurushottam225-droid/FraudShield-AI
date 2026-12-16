
import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix

# Dataset path
base_dir = os.path.dirname(os.path.abspath(__file__))
dataset_path = os.path.join(base_dir, "dataset", "transactions.csv")

# Load dataset
data = pd.read_csv(dataset_path)

# Input features and target
X = data[["amount", "transaction_type", "location"]]
y = data["is_fraud"]

# Convert text columns into numbers
preprocessor = ColumnTransformer(
    transformers=[
        ("category", OneHotEncoder(handle_unknown="ignore"),
         ["transaction_type", "location"])
    ],
    remainder="passthrough"
)

# Create Random Forest model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    ))
])

# Split training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

print("MODEL TRAINING COMPLETED!")
print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

print("Confusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Save trained model
model_path = os.path.join(base_dir, "fraud_model.pkl")
joblib.dump(model, model_path)

print("\nModel saved successfully!")
print("Saved at:", model_path)
