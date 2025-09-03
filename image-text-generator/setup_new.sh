#!/bin/bash
# Setup script for Unix-like systems

# Define the venv directory
VENV_DIR="./venv_new"

# Create a new virtual environment
echo "Creating new virtual environment in $VENV_DIR..."
python -m venv $VENV_DIR

# Activate the virtual environment
echo "Activating virtual environment..."
source $VENV_DIR/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install required packages
echo "Installing required packages..."
pip install -r requirements.txt

echo "Setup complete! Virtual environment created in $VENV_DIR"
echo "To activate the environment, run: source $VENV_DIR/bin/activate"
