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
ssh -i $SSH_KEY -o StrictHostKeyChecking=no root@$DROPLET_IP /bin/bash <<'EOF'
exec > >(tee -i /var/log/install_script.log) 2>&1

echo "Starting package installation as root..."

# Update package lists
apt-get update || { echo "Failed to update package lists. Exiting."; exit 1; }

# Upgrade all installed packages
apt-get -y upgrade || { echo "Failed to upgrade packages. Exiting."; exit 1; }

# Ensure required dependencies for adding PPAs
apt-get install -y software-properties-common curl || { echo "Failed to install dependencies. Exiting."; exit 1; }

# Add deadsnakes PPA for Python 3.12
if ! grep -q "deadsnakes" /etc/apt/sources.list.d/*; then
  echo "Adding deadsnakes PPA..."
  add-apt-repository -y ppa:deadsnakes/ppa || { echo "Failed to add deadsnakes PPA. Exiting."; exit 1; }
fi

# Update package lists after adding PPA
apt-get update || { echo "Failed to update package lists after adding PPA. Exiting."; exit 1; }

# Install Python 3.12 and other required Python packages
apt install -y python3.12 python3.12-venv python3.12-dev || { echo "Failed to install Python 3.12. Exiting."; exit 1; }

# Verify Python 3.12 installation
if ! command -v python3.12 &>/dev/null; then
  echo "Python 3.12 installation failed. Exiting."
  exit 1
fi

# Update default python3 and pip3 to use Python 3.12
update-alternatives --install /usr/bin/python3 python3 /usr/bin/python3.12 1
update-alternatives --set python3 /usr/bin/python3.12 || { echo "Failed to update python3 alternatives. Exiting."; exit 1; }

# Install pip for Python 3.12
curl -sS https://bootstrap.pypa.io/get-pip.py | python3 || { echo "Failed to install pip for Python 3.12. Exiting."; exit 1; }

# Update pip3 to use Python 3.12 pip
update-alternatives --install /usr/bin/pip3 pip3 /usr/local/bin/pip3 1 || { echo "Failed to update pip3 alternatives. Exiting."; exit 1; }

# Install all other packages
apt install -y nginx uwsgi uwsgi-plugin-python3 postgresql postgresql-contrib postgis gdal-bin nodejs npm git || { echo "Failed to install other packages. Exiting."; exit 1; }

# Set up Node.js 20.x repository
curl -fsSL https://deb.nodesource.com/setup_20.x | bash -
apt install -y nodejs || { echo "Failed to install Node.js. Exiting."; exit 1; }

# Install PM2 globally
npm install -g pm2 || { echo "Failed to install PM2. Exiting."; exit 1; }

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
