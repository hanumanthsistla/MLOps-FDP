import pandas as pd
import requests

reference = pd.read_csv("reference_data.csv")
URL = "http://localhost:8000/predict"

drifted = reference.sample(200, random_state=2).copy()
drifted["txn_velocity"] = drifted["txn_velocity"] * 3.5
drifted["amount"] = drifted["amount"] * 2.0
drifted.to_csv("live_traffic_drifted.csv", index=False)

flagged = 0
for _, row in drifted.iterrows():
    response = requests.post(URL, json=row.to_dict(), timeout=10)
    response.raise_for_status()
    if response.json()["flagged"]:
        flagged += 1

print(f"[DRIFTED TRAFFIC] sent {len(drifted)} requests, {flagged} flagged")
