#!/bin/bash

function start() {
    echo "Starting servers..."
    # Start Backend
    cd backend
    if [ ! -d "venv" ]; then
        python3 -m venv venv
        venv/bin/pip install -r requirements.txt
    fi
    venv/bin/uvicorn main:app --reload --port 8000 > ../backend.log 2>&1 &
    BACKEND_PID=$!
    echo "Backend started (PID: $BACKEND_PID)"
    cd ..

    # Start Frontend
    cd frontend
    npm run dev -- --port 3000 > ../frontend.log 2>&1 &
    FRONTEND_PID=$!
    echo "Frontend started (PID: $FRONTEND_PID)"
    cd ..

    echo "Servers are running. check backend.log and frontend.log for output."
}

function stop() {
    echo "Stopping servers..."
    fuser -k 8000/tcp
    fuser -k 3000/tcp
    echo "Servers stopped."
}

if [ "$1" == "start" ]; then
    start
elif [ "$1" == "stop" ]; then
    stop
elif [ "$1" == "restart" ]; then
    stop
    sleep 2
    start
else
    echo "Usage: ./manage.sh [start|stop|restart]"
fi
