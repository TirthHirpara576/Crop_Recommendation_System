# Setup and Run script for Crop App

Write-Host "--- Recreating Virtual Environment for F: Drive ---" -ForegroundColor Cyan

# Use the current location
$repoDir = "F:\crop_app"
Set-Location -Path $repoDir

# 1. Clean up old venv if it exists
if (Test-Path ".\crop_venv") {
    Write-Host "Removing old/broken virtual environment..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force ".\crop_venv"
}

# 2. Create new virtual environment
Write-Host "Creating new virtual environment..." -ForegroundColor Green
python -m venv crop_venv

# 3. Install requirements
Write-Host "Installing dependencies..." -ForegroundColor Green
.\crop_venv\Scripts\python.exe -m pip install --upgrade pip
.\crop_venv\Scripts\python.exe -m pip install -r requirements.txt

# 4. Start the app
Write-Host "Starting the Flask server..." -ForegroundColor DarkCyan
.\crop_venv\Scripts\python.exe app.py
