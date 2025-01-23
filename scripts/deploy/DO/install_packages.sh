#!/bin/bash

# Load values from .env file
if [ -f .env ]; then
  export $(grep -v '^#' .env | xargs)
else
  echo "Error: .env file not found."
  exit 1
fi

# Check if required environment variables are set
if [ -z "$DEPLOY_USER" ] || [ -z "$SSH_KEY" ]; then
  echo "Error: Please set DEPLOY_USER and SSH_KEY in the .env file."
  exit 1
fi

if [ -z "$1" ]; then
  echo "Error: Please provide the Droplet IP as an argument."
  exit 1
fi

DROPLET_IP="${1}"

echo "Using SSH key at $SSH_KEY to connect to $DROPLET_IP as root..."

# Use a Here Document to execute multiple commands on the remote machine as root
ssh -i $SSH_KEY -o StrictHostKeyChecking=no root@$DROPLET_IP /bin/bash <<EOF
echo "Starting package installation as root..."

# Update package lists
apt-get update

# Upgrade all installed packages
apt-get -y upgrade

# Install the required packages
apt install -y nginx uwsgi uwsgi-plugin-python3 python3 python3-pip python3-venv postgresql postgresql-contrib postgis gdal-bin nodejs npm

# Set up Node.js 20.x repository and install Node.js
curl -fsSL https://deb.nodesource.com/setup_20.x | bash -
apt install -y nodejs

# Install PM2 globally
npm install -g pm2

# Install Git
apt install -y git

# Confirm installations
echo "Installation completed. Verifying installations..."
nginx -v
uwsgi --version
python3 --version
pip3 --version
psql --version
node -v
npm -v
pm2 -v
git --version

echo "All packages installed successfully."
EOF

echo "Script execution completed."
