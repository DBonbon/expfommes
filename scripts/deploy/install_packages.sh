#!/bin/bash

# Load values from .env file
if [ -f .env ]; then
  export $(grep -v '^#' .env | xargs)
else
  echo "Error: .env file not found."
  exit 1
fi

# Check required variables
if [ -z "$DEPLOY_USER" ] || [ -z "$SSH_KEY" ]; then
  echo "Error: Please set DEPLOY_USER and SSH_KEY in the .env file."
  exit 1
fi

if [ -z "$1" ]; then
  echo "Error: Please provide the server IP as an argument."
  exit 1
fi

LINODE_IP="$1"
echo "Installing packages on $LINODE_IP using SSH key $SSH_KEY..."

# Install packages remotely
ssh -i "$SSH_KEY" -o StrictHostKeyChecking=no root@"$LINODE_IP" <<'EOF'
  echo "Updating and installing required packages..."
  apt-get update -y
  apt-get upgrade -y

  # Install required packages
  apt install -y nginx uwsgi uwsgi-plugin-python3 python3 python3-pip python3-venv python3-apt postgresql postgresql-contrib postgis gdal-bin nodejs npm

  # Set up Node.js 20.x repository
  curl -fsSL https://deb.nodesource.com/setup_20.x | bash -
  apt install -y nodejs

  # Install PM2 globally
  npm install -g pm2

  # Install Git
  apt install -y git

  # Confirm installations
  echo "Verifying installations..."
  nginx -v
  uwsgi --version
  python3 --version
  pip3 --version
  psql --version
  node -v
  npm -v
  pm2 -v
  git --version
  echo "Package installation completed."
EOF

echo "Debug: LINODE_IP before calling systemd_jobs.sh: $LINODE_IP"
./systemd_jobs.sh "$LINODE_IP"
