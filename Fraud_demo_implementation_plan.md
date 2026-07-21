**MLOPS Fraud Demo**  
This plan outlines the execution steps to run the complete MLOps fraud detection demo within the project directory. The objective is to demonstrate model training, model serving, traffic simulation, data drift, monitoring, and visualization.  
**User Review Required**  
Please review this plan. The steps below will run Python scripts and start a background process for the FastAPI server on port 8000. Is the port 8000 available for this demonstration?  
**Proposed Changes**  
No source code modifications are planned. This is a demonstration of the existing pipeline. The execution will take place in /home/hanumanthsastry/DSU-Academic/MLOPs-FDP-DSU-July-2026/MLOPs-FDP-Project.  
**Verification Plan**  
We will run the following sequence of commands to verify the demo:  
**Step 1: Environment Preparation**  
- Ensure requirements.txt dependencies are satisfied (e.g., fastapi, uvicorn, pandas, scikit-learn, joblib, requests, matplotlib, scipy).  
**Step 2: Data Generation and Model Training**  
- Run generate_data.py to create fraud_data.csv.  
- Run train_model.py to train the model, save fraud_model.pkl, and output reference_data.csv.  
**Step 3: Model Serving**  
- Start the FastAPI application in the background: uvicorn app:app --port 8000 &.  
- Wait for the server to be ready by checking the /health endpoint.  
**Step 4: Traffic Simulation**  
- Run simulate_traffic.py to send normal traffic and observe the baseline prediction behavior.  
- Run simulate_drift.py to generate live_traffic_drifted.csv, simulate a data drift scenario by sending skewed traffic, and log the flagged transactions.  
**Step 5: Drift Monitoring and Visualization**  
- Run monitor.py to calculate the KS p-value and PSI between the reference data and the drifted data, printing warnings for drifted features.  
- Run visualize_drift.py to generate a histogram drift_comparison.png visually showing the shift in feature distributions.  
