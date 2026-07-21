from sklearn.datasets import make_classification
import pandas as pd

X, y = make_classification(
    n_samples=5000,
    n_features=6,
    n_informative=4,
    weights=[0.95, 0.05],
    random_state=42,
)

columns = [
    "amount",
    "merchant_category",
    "hour_of_day",
    "account_age_days",
    "txn_velocity",
    "location_risk",
]
df = pd.DataFrame(X, columns=columns)
df["is_fraud"] = y
df.to_csv("fraud_data.csv", index=False)
print(df["is_fraud"].value_counts(normalize=True))
