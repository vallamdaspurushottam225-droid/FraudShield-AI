
import pandas as pd
import numpy as np
import os

np.random.seed(42)

total = 3000

amount = np.random.randint(100, 100000, total)

transaction_type = np.random.choice(
    ["UPI", "Card", "Bank Transfer"], total
)

location = np.random.choice(
    ["Hyderabad", "Delhi", "Mumbai", "Unknown"], total
)

fraud = []

for i in range(total):
    if amount[i] > 75000 and location[i] == "Unknown":
        fraud.append(1)
    elif amount[i] > 90000:
        fraud.append(1)
    elif transaction_type[i] == "Bank Transfer" and location[i] == "Unknown":
        fraud.append(1)
    else:
        fraud.append(0)

data = pd.DataFrame({
    "amount": amount,
    "transaction_type": transaction_type,
    "location": location,
    "is_fraud": fraud
})

folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "transactions.csv")

data.to_csv(file_path, index=False)

print("Dataset created successfully!")
print("Total transactions:", len(data))
print("Fraud transactions:", data["is_fraud"].sum())
print("Genuine transactions:", (data["is_fraud"] == 0).sum())
