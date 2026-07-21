# MLOps Faculty Development Programme (FDP) — DSU

An end-to-end production pipeline baseline designed for the Faculty Development Programme at **Dayananda Sagar University (DSU)**. This repository serves as a practical blueprint for teaching core MLOps principles, tracking data pipelines, deploying high-performance APIs, and detecting real-time feature distribution shifts (Data Drift) using a Fintech Fraud Detection use case.

---

## 🏗️ Core MLOps Pipeline Architecture

The baseline framework demonstrates a continuous machine learning operational lifecycle loop:

[1. Data Engineering]      ➔ Programmatic Baseline Creation (generate_data.py)▼[2. CI & Orchestration]    ➔ Core Model Training & Artifact Serialization (train_model.py)▼[3. Production Serving]    ➔ Real-time FastAPI Microservices Web Workers (app.py)▼[4. Live Traffic Engines]   ➔ Normal vs. Drifted Streaming Telemetry (simulate_...py)▼[5. Observability Loop]    ➔ Statistical Monitoring Checks (KS-Test/PSI) (monitor.py)

---

## 📂 Repository File Blueprint

### 1. Data Engineering & Modeling Pipelines
*   `generate_data.py`: Programmatically engineers the transactional base data distributions (`fraud_data.csv`) and partitions it into clean `reference_data.csv` templates.
*   `train_model.py`: Automates modeling scripts, evaluates pipeline metrics, and serializes the operational weights into a production-ready artifact package (`fraud_model.pkl`).

### 2. Microservice Deployment & Core Assets
*   `app.py`: High-performance inference engine built entirely on **FastAPI** to handle incoming application requests.
*   `requirements.txt`: Pinpoints structural project dependencies across production web servers, mathematical toolkits, and data monitoring utilities.
*   `uvicorn.log`: Local runtime log traces detailing web worker allocations, API request tracking, and execution failures.

### 3. Production Telemetry & System Drift Simulators
*   `simulate_traffic.py`: Simulates continuous streaming of standard production payload requests into the active API.
*   `simulate_drift.py`: Artificially infuses runtime distribution anomalies (e.g., unexpected sudden shifts in monetary transaction parameters) over time to generate a testbed file (`live_traffic_drifted.csv`).

### 4. Continuous Monitoring & System Observability
*   `monitor.py`: The core monitoring background daemon. Regularly maps production streaming arrays back to `reference_data.csv` using statistical evaluation boundaries (like the Population Stability Index and KS-Tests).
*   `visualize_drift.py`: Constructs analytical metrics to visually map real-time model degradation thresholds before downstream inferences fail.

### 5. Deployment Framework & Evaluation Assets
*   `startdemo.sh`: Orchestrates multi-process setups by running FastAPI while initializing background telemetry and active drift monitoring scripts.
*   `stopdemo.sh`: Safely terminates background worker processes, releases locked network ports, and cleans active memory targets.
*   `MLOps_FDP_Quiz.html`: An interactive review questionnaire designed to evaluate faculty learning progress following the live lab.

---

## 🚀 Step-by-Step Operations Guide

### 1. Setup Virtual Environment
Initialize your isolated execution container and install all dependencies:
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Bootstrap the Pipeline
Execute the baseline data generation script and train the core model to produce serialization artifacts:
```bash
python generate_data.py
python train_model.py
```

### 3. Initialize the Live Demo Integration
To start the FastAPI server alongside the real-time simulation engines and monitoring infrastructure, launch the automated startup script:
```bash
# Set file execution permissions
chmod +x startdemo.sh stopdemo.sh

# Start the end-to-end execution loop
./startdemo.sh
```

To watch system logging components and request distributions run live, tail the runtime tracks:
```bash
tail -f uvicorn.log
```

### 4. Graceful System Takedown
Once the presentation or faculty training session concludes, cleanly terminate all running background services and processes:
```bash
./stopdemo.sh

```

---

## 🏛️ Institutional Context
*   **Institution:** Dayananda Sagar University (DSU), Bengaluru
*   **Department:** Computer Science & Engineering (AI & ML)
*   **Primary Objective:** Transitioning academic AI theories into scalable, reliable production architecture frameworks.
