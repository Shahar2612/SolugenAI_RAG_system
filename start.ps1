# RAG Retrieval System - Start All Services
# This script starts the backend, frontend, and optionally creates sample dataset

Write-Host "Starting RAG Retrieval System..." -ForegroundColor Green
Write-Host ""

# Get the project root directory
$projectRoot = $PSScriptRoot
if (-not $projectRoot) {
    $projectRoot = Get-Location
}

# Check if sample dataset exists, if not create it
$sampleFile = Join-Path $projectRoot "data\sample_qa.csv"
if (-not (Test-Path $sampleFile)) {
    Write-Host "Creating sample dataset..." -ForegroundColor Yellow
    Set-Location $projectRoot
    python scripts\sample_dataset.py
    Write-Host ""
}

# Start backend server
Write-Host "Starting backend server (FastAPI)..." -ForegroundColor Cyan
$backendJob = Start-Job -ScriptBlock {
    Set-Location $using:projectRoot
    Set-Location backend
    uvicorn app.main:app --reload
}

# Wait a moment for backend to start
Start-Sleep -Seconds 2

# Start frontend server
Write-Host "Starting frontend server (React)..." -ForegroundColor Cyan
$frontendJob = Start-Job -ScriptBlock {
    Set-Location $using:projectRoot
    Set-Location frontend
    npm start
}

Write-Host ""
Write-Host "All services starting!" -ForegroundColor Green
Write-Host ""
Write-Host "Backend API: http://localhost:8000" -ForegroundColor White
Write-Host "Frontend UI: http://localhost:3000" -ForegroundColor White
Write-Host "API Docs: http://localhost:8000/docs" -ForegroundColor White
Write-Host ""
Write-Host "Press Ctrl+C to stop all services" -ForegroundColor Yellow
Write-Host ""

# Wait for user to press Ctrl+C
try {
    while ($true) {
        Start-Sleep -Seconds 1
    }
}
finally {
    Write-Host ""
    Write-Host "Stopping all services..." -ForegroundColor Yellow
    Stop-Job $backendJob, $frontendJob -ErrorAction SilentlyContinue
    Remove-Job $backendJob, $frontendJob -ErrorAction SilentlyContinue
    Write-Host "All services stopped" -ForegroundColor Green
}
