import matplotlib.pyplot as plt
import pandas as pd
import joblib

reference = pd.read_csv("reference_data.csv")
live = pd.read_csv("live_traffic_drifted.csv")
model = joblib.load("fraud_model.pkl")

ref_features = reference[['amount', 'merchant_category', 'hour_of_day', 'account_age_days', 'txn_velocity', 'location_risk']]
live_features = live[['amount', 'merchant_category', 'hour_of_day', 'account_age_days', 'txn_velocity', 'location_risk']]
ref_probs = model.predict_proba(ref_features)[:, 1]
live_probs = model.predict_proba(live_features)[:, 1]

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

axes[0].hist(reference["txn_velocity"], bins=30, alpha=0.5, label="Reference")
axes[0].hist(live["txn_velocity"], bins=30, alpha=0.5, label="Live")
axes[0].set_xlabel("txn_velocity")
axes[0].set_ylabel("Frequency")
axes[0].legend()
axes[0].set_title("Data Drift: txn_velocity")

axes[1].hist(reference["amount"], bins=30, alpha=0.5, label="Reference")
axes[1].hist(live["amount"], bins=30, alpha=0.5, label="Live")
axes[1].set_xlabel("amount")
axes[1].legend()
axes[1].set_title("Data Drift: amount")

axes[2].hist(ref_probs, bins=30, alpha=0.5, label="Reference")
axes[2].hist(live_probs, bins=30, alpha=0.5, label="Live")
axes[2].set_xlabel("Fraud Probability")
axes[2].legend()
axes[2].set_title("Model Drift: Output Probability")

plt.tight_layout()
plt.savefig("drift_comparison.png")
print("Saved comprehensive drift_comparison.png with Data and Model Drift visualizations")
