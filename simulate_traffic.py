import pandas as pd
import requests

reference = pd.read_csv("reference_data.csv")
URL = "http://localhost:8000/predict"


def send_batch(data, label):
    flagged = 0
    for _, row in data.iterrows():
        payload = row.to_dict()
        response = requests.post(URL, json=payload, timeout=10)
        response.raise_for_status()
        if response.json()["flagged"]:
            flagged += 1
    print(f"[{label}] sent {len(data)} requests, {flagged} flagged as fraud")


normal_sample = reference.sample(200, random_state=1)
send_batch(normal_sample, "NORMAL TRAFFIC")
