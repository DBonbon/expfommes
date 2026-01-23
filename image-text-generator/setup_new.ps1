# Setup script for Windows (PowerShell)

# Define the venv directory
$VENV_DIR = ".\venv_new"

# Create a new virtual environment
Write-Host "Creating new virtual environment in $VENV_DIR..."
python -m venv $VENV_DIR

# Activate the virtual environment
Write-Host "Activating virtual environment..."
& "$VENV_DIR\Scripts\Activate.ps1"

# Upgrade pip
Write-Host "Upgrading pip..."
python -m pip install --upgrade pip

# Install required packages
Write-Host "Installing required packages..."
pip install -r requirements.txt

Write-Host "Setup complete! Virtual environment created in $VENV_DIR"
Write-Host "To activate the environment, run: & '$VENV_DIR\Scripts\Activate.ps1'"
