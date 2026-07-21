import joblib
import numpy as np
import subprocess
import os
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI(title="Fraud Detection API")

# Serve the static files directory
app.mount("/static", StaticFiles(directory="static"), name="static")

# Load model globally (will be reloaded on /api/train)
try:
    model = joblib.load("fraud_model.pkl")
except FileNotFoundError:
    model = None

class Transaction(BaseModel):
    amount: float
    merchant_category: float
    hour_of_day: float
    account_age_days: float
    txn_velocity: float
    location_risk: float

@app.get("/")
def read_root():
    return FileResponse("static/index.html")

@app.get("/quiz")
def get_quiz():
    return FileResponse("MLOps_FDP_Quiz.html")

@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": model is not None}

@app.post("/predict")
def predict(txn: Transaction):
    if not model:
        raise HTTPException(status_code=500, detail="Model not loaded. Please train first.")
    
    features = np.array(
        [
            [
                txn.amount,
                txn.merchant_category,
                txn.hour_of_day,
                txn.account_age_days,
                txn.txn_velocity,
                txn.location_risk,
            ]
        ]
    )
    prob = model.predict_proba(features)[0][1]
    return {
        "fraud_probability": round(float(prob), 4),
        "flagged": bool(prob > 0.5),
    }

# --- Demo Endpoints ---

def run_script(script_name: str):
    try:
        # Run python script and capture output
        result = subprocess.run(
            ["python", script_name],
            capture_output=True,
            text=True,
            check=True
        )
        return {"output": result.stdout.strip()}
    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=f"Script failed:\n{e.stderr}")

@app.post("/api/generate")
def api_generate():
    return run_script("generate_data.py")

@app.post("/api/train")
def api_train():
    res = run_script("train_model.py")
    # Reload the newly trained model
    global model
    model = joblib.load("fraud_model.pkl")
    res["output"] += "\n[SYSTEM] Model reloaded into FastAPI."
    return res

@app.post("/api/simulate")
def api_simulate():
    return run_script("simulate_traffic.py")

@app.post("/api/simulate-drift")
def api_simulate_drift():
    return run_script("simulate_drift.py")

@app.post("/api/monitor")
def api_monitor():
    res_monitor = run_script("monitor.py")
    return res_monitor

@app.get("/api/results")
def api_results():
    try:
        import pandas as pd
        live = pd.read_csv("live_traffic_drifted.csv")
        top = live.head(5).to_dict(orient="records")
        return {"results": top, "message": f"Showing top 5 affected records out of {len(live)} total."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/visualizations")
def api_visualizations():
    res_viz = run_script("visualize_drift.py")
    if os.path.exists("drift_comparison.png"):
        os.rename("drift_comparison.png", "static/drift_comparison.png")
    return {"output": res_viz["output"]}
    

