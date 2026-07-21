#!/bin/bash

echo "Checking status of MLOps Demo services..."

# Check if uvicorn is running
if pgrep -f "uvicorn app:app.*--port 8000" > /dev/null
then
    echo "Stopping FastAPI server..."
    pkill -f "uvicorn app:app.*--port 8000"
    sleep 2
    
    if pgrep -f "uvicorn app:app.*--port 8000" > /dev/null
    then
        echo "⚠️ Failed to gracefully stop the service. Attempting force kill..."
        pkill -9 -f "uvicorn app:app.*--port 8000"
    fi
    echo "🛑 MLOps Demo services stopped gracefully."
else
    echo "No MLOps Demo services are currently running."
fi
