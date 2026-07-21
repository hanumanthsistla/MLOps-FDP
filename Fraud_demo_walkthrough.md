**MLOps Fraud Demo Walkthrough**  
The execution of the **MLOps Fraud Demo** was fully completed. We demonstrated an end-to-end pipeline that handled simulated user traffic, scored it using a predictive model, generated data drift, and triggered monitoring alerts.  
**Pipeline Execution Details**  
Here is the breakdown of what happened:  
1. **Environment and Data Setup**:  
  - The virtual environment and requirements were verified.  
  - We ran generate_data.py to synthesize the fraud_data.csv dataset, simulating a skewed dataset with 5.5% fraudulent transactions.  
  - We trained a Random Forest model with train_model.py. The model achieved an accuracy of 0.973 and AUC of 0.875, saving the model to fraud_model.pkl and outputting our reference_data.csv.  
2. **Model Serving**:  
  - Started the model serving API in the background using FastAPI and Uvicorn (uvicorn app:app --port 8000).  
  - The /health endpoint verified the API was correctly serving traffic.  
3. **Traffic Simulation**:  
  - Ran simulate_traffic.py sending normal traffic based on the reference dataset. The model correctly handled 200 requests and flagged 9 as potentially fraudulent.  
  - We introduced data drift using simulate_drift.py which multiplied features like txn_velocity and amount. The model immediately flagged a higher rate of fraud, correctly reacting to the anomaly (15 requests out of 200).  
4. **Drift Monitoring**:  
  - Executing monitor.py computed the Kolmogorov-Smirnov (KS) statistic and Population Stability Index (PSI) between our reference_data.csv and the newly drifted traffic live_traffic_drifted.csv.  
  - The output accurately highlighted data drift in our simulated features:  
    - amount: PSI 0.461 (Drift Detected)  
    - txn_velocity: PSI 1.150 (Drift Detected)  
    - Other features remained stable.  
**Visualization**  
A visual comparison of the feature txn_velocity between reference data (training) and live traffic (drifted) is displayed below, illustrating the pronounced distribution shift created by our simulation.  
*[!TIP]*  
 *  
 Setting up proper MLOps alerting (like sending these drift reports to slack, or triggering a retraining pipeline) would be the next step to fully operationalize this model lifecycle!*  
*Urls to be used:*  
[Demo: http://10.2.0.153:8000/](http://10.2.0.153:8000/ "http://10.2.0.153:8000/")   
* FASTAPI: *[http://10.2.0.153:8000/docs#/  ](http://10.2.0.153:8000/docs#/ "http://10.2.0.153:8000/docs#/")  
   
