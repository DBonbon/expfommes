#!/bin/bash

# Load values from .env file
if [ -f .env ]; then
  source .env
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
  echo "Error: Please provide the Linode IP as an argument."
  exit 1
fi

LINODE_IP="${1}"

echo "Using SSH key at $SSH_KEY to connect to $LINODE_IP as deploy user..."

# Use SSH to run the setup commands remotely on the Linode server
ssh -i $SSH_KEY -o StrictHostKeyChecking=no deploy@$LINODE_IP /bin/bash <<EOF
echo "Setting up necessary directories on the server..."

# Define the base directory
BASE_DIR="/mnt/persist"

# Create directories
sudo mkdir -p \${BASE_DIR}/nginx/conf.d
sudo mkdir -p \${BASE_DIR}/nodejs
sudo mkdir -p \${BASE_DIR}/www/$APP_NAME/shared
sudo mkdir -p \${BASE_DIR}/www/$APP_NAME/releases
sudo mkdir -p \${BASE_DIR}/www/$APP_NAME/shared/media
sudo mkdir -p \${BASE_DIR}/www/$APP_NAME/shared/pm2
sudo mkdir -p \${BASE_DIR}/www/$APP_NAME/current/src
sudo mkdir -p \${BASE_DIR}/uwsgi/conf.d
sudo mkdir -p \${BASE_DIR}/etc/
sudo mkdir -p /run/uwsgi/app

# Set permissions for deploy user
sudo chown -R deploy:www-data \${BASE_DIR}/www/$APP_NAME/shared
sudo chmod -R 775 \${BASE_DIR}/www/$APP_NAME/shared
sudo mkdir -p /run/uwsgi/app
sudo chown deploy:www-data /run/uwsgi/app
sudo chmod 775 /run/uwsgi/app

echo "Folder setup complete."
EOF

# Trigger systemd jobs setup remotely
echo "Passing Linode IP to install_packages.sh: $LINODE_IP"
./install_packages.sh "$LINODE_IP"
