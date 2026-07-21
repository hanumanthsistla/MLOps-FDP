import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import train_test_split

df = pd.read_csv("fraud_data.csv")
X, y = df.drop(columns=["is_fraud"]), df["is_fraud"]

X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

preds = model.predict(X_val)
probs = model.predict_proba(X_val)[:, 1]
print(f"Accuracy: {accuracy_score(y_val, preds):.3f}")
print(f"AUC: {roc_auc_score(y_val, probs):.3f}")

joblib.dump(model, "fraud_model.pkl")
X_train.to_csv("reference_data.csv", index=False)
