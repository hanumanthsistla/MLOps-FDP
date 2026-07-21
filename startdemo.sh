#!/bin/bash

# Set project directory
PROJECT_DIR="/home/hanumanthsastry/DSU-Academic/MLOPs-FDP-DSU-July-2026/MLOPs-FDP-Project"
cd "$PROJECT_DIR" || exit

echo "Checking status of MLOps Demo services..."

# Get local IP address
LOCAL_IP=$(hostname -I | awk '{print $1}')

# Check if uvicorn is already running
if pgrep -f "uvicorn app:app.*--port 8000" > /dev/null
then
    echo "Service is already running!"
else
    echo "Starting FastAPI server for MLOps Demo..."
    
    # Activate virtual environment if it exists
    if [ -d ".venv" ]; then
        source .venv/bin/activate
    fi
    
    # Start uvicorn in the background, logging to uvicorn.log
    nohup uvicorn app:app --host 0.0.0.0 --port 8000 > uvicorn.log 2>&1 &
    
    # Wait a few seconds for the server to spin up
    sleep 3
    
    if pgrep -f "uvicorn app:app.*--port 8000" > /dev/null
    then
        echo "✅ Services started successfully."
    else
        echo "❌ Failed to start the service. Check uvicorn.log for details."
        exit 1
    fi
fi

echo ""
echo "🚀 MLOps Fraud Demo is now LIVE!"
echo "Access the web dashboard locally at: http://localhost:8000"
if [ ! -z "$LOCAL_IP" ]; then
    echo "Access the web dashboard on your network at: http://$LOCAL_IP:8000"
fi
echo "To stop the demo, run: ./stopdemo.sh"

