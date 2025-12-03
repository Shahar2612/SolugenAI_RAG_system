@echo off
echo Starting RAG Retrieval System...
echo.

REM Check if sample dataset exists
if not exist "data\sample_qa.csv" (
    echo Creating sample dataset...
    python scripts\sample_dataset.py
    echo.
)

REM Start backend in new window
echo Starting backend server...
start "RAG Backend" cmd /k "cd backend && uvicorn app.main:app --reload"

REM Wait a moment
timeout /t 3 /nobreak >nul

REM Start frontend in new window
echo Starting frontend server...
start "RAG Frontend" cmd /k "cd frontend && npm start"

echo.
echo All services starting!
echo.
echo Backend API: http://localhost:8000
echo Frontend UI: http://localhost:3000
echo API Docs: http://localhost:8000/docs
echo.
echo Close the command windows to stop the services.
echo.
pause

