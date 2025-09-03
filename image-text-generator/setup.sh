#!/bin/bash

# Exit on any error
set -e

echo "Setting up image-text-generator environment..."

# Go to the project directory
cd "$(dirname "$0")"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
    echo "Virtual environment created."
else
    echo "Virtual environment already exists."
fi

# Activate virtual environment based on OS
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    # Windows
    source venv/Scripts/activate
else
    # Linux/Mac
    source venv/bin/activate
fi

# Install requirements
echo "Installing required packages..."
pip install --upgrade pip
pip install -r requirements.txt

echo "Creating .env file if it doesn't exist..."
if [ ! -f ".env" ]; then
    cat > .env << EOF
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
EOF
    echo ".env file created with default settings."
else
    echo ".env file already exists."
fi

# Create output directory
mkdir -p images/output

echo "Setup complete! Environment is ready."
echo "To activate the environment, run: source venv/bin/activate (Linux/Mac) or source venv/Scripts/activate (Windows)"
echo "You can now run the scripts with: python run_image_text_generator.py"
