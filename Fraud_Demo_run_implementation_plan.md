# Web-Based MLOps Fraud Demo Plan

This plan outlines the steps to update the existing FastAPI application so that the entire MLOps demo (data generation, training, serving, simulation, and monitoring) can be executed and visualized from a single web browser interface.

## User Review Required
Please review the proposed changes below. I will add a modern, premium UI to trigger the pipeline stages. Since we will be running the python scripts in the background through the web API, does this approach sound good to you?

## Proposed Changes

We will modify the project to serve a beautiful, dynamic frontend interface and add new API endpoints to trigger our scripts.

### 1. Update `app.py`
We will add new routes to the FastAPI application to act as triggers for the demo stages:
- **`GET /`**: Serves the main `index.html` web interface.
- **`POST /api/generate`**: Runs `generate_data.py` via subprocess.
- **`POST /api/train`**: Runs `train_model.py` via subprocess, then dynamically reloads the trained model in FastAPI.
- **`POST /api/simulate`**: Runs `simulate_traffic.py` and returns the output.
- **`POST /api/simulate-drift`**: Runs `simulate_drift.py` and returns the output.
- **`POST /api/monitor`**: Runs `monitor.py` and `visualize_drift.py`. Returns the PSI/KS drift metrics and a link to the generated chart.
- We will mount a `static` directory to serve the frontend assets and the generated `drift_comparison.png` image.

### 2. Create Web Interface (`static/index.html` & `static/styles.css`)
- **[NEW] `static/index.html`**: A modern dashboard allowing users to click through the MLOps lifecycle (Generate Data -> Train Model -> Simulate Traffic -> Simulate Drift -> Monitor).
- **[NEW] `static/styles.css`**: Premium styling following the project guidelines (modern typography, dynamic micro-animations, glassmorphism, and a sleek dark mode).
- **[NEW] `static/script.js`**: JavaScript to handle the API calls, display loading states, and update the UI with the results (e.g., showing the drift chart when the pipeline completes).

## Verification Plan

### Automated Tests
- N/A for this visual demo.

### Manual Verification
- We will restart the Uvicorn server.
- We will open the browser (or instruct the user to) and navigate to `http://localhost:8000/`.
- We will click through each stage of the pipeline on the UI to ensure the Python scripts run successfully and the results/charts are displayed on the dashboard.
