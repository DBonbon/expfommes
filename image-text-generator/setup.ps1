# PowerShell script for setting up image-text-generator environment on Windows

Write-Host "Setting up image-text-generator environment..." -ForegroundColor Green

# Go to the project directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location -Path $ScriptDir

# Create virtual environment if it doesn't exist
if (-not (Test-Path -Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host "Virtual environment created." -ForegroundColor Green
}
else {
    Write-Host "Virtual environment already exists." -ForegroundColor Yellow
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
.\venv\Scripts\Activate.ps1

# Install requirements
Write-Host "Installing required packages..." -ForegroundColor Yellow
pip install --upgrade pip
pip install -r requirements.txt

Write-Host "Creating .env file if it doesn't exist..." -ForegroundColor Yellow
if (-not (Test-Path -Path ".env")) {
    @"
# Image paths
INPUT_IMAGE=images/pink-sllouettes.webp
OUTPUT_DIR=images/output

# Color mask settings
COLOR_TOLERANCE=30

# Text cloud settings
TEXT="Your custom text goes here. This text will be repeated multiple times to fill the mask."
TEXT_COLORS="black,white,gray"
BACKGROUND_COLOR="transparent"
MIN_FONT_SIZE=8
MAX_FONT_SIZE=20
TEXT_ORIENTATION="horizontal"
REPEAT_WORDS=200

# Advanced settings
RANDOM_STATE=42
PREFER_HORIZONTAL=0.9
"@ | Out-File -FilePath ".env" -Encoding UTF8
    Write-Host ".env file created with default settings." -ForegroundColor Green
}
else {
    Write-Host ".env file already exists." -ForegroundColor Yellow
}

# Create output directory
if (-not (Test-Path -Path "images/output")) {
    New-Item -ItemType Directory -Path "images/output" -Force | Out-Null
}

Write-Host "Setup complete! Environment is ready." -ForegroundColor Green
Write-Host "You can now run the scripts with: python run_image_text_generator.py" -ForegroundColor Green
