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

# Use SSH to run systemd setup remotely on the Linode server
ssh -i $SSH_KEY -o StrictHostKeyChecking=no deploy@$LINODE_IP /bin/bash <<EOF
# Variables for the service files and directories
SERVICE_DIR="/etc/systemd/system"

# Nginx systemd job
echo "Creating Nginx systemd service..."

sudo tee \${SERVICE_DIR}/nginx.service > /dev/null <<EOL
[Unit]
Description=A high performance web server and a reverse proxy server
After=network.target

[Service]
Type=forking
ExecStart=/usr/sbin/nginx -c /mnt/persist/nginx/conf.d/quartetsblog.conf
ExecReload=/usr/sbin/nginx -s reload
ExecStop=/usr/sbin/nginx -s stop
PIDFile=/run/nginx.pid

[Install]
WantedBy=multi-user.target
EOL

# uWSGI Emperor systemd job (Emperor Mode)
echo "Creating uWSGI Emperor systemd service..."

sudo tee \${SERVICE_DIR}/uwsgi.service > /dev/null <<EOL
[Unit]
Description=uWSGI Emperor service
After=network.target

[Service]
ExecStart=/usr/bin/uwsgi --emperor /etc/uwsgi/apps-enabled
Restart=always
KillSignal=SIGQUIT
Type=notify
StandardError=syslog
NotifyAccess=all

[Install]
WantedBy=multi-user.target
EOL

# PM2 systemd job
echo "Creating PM2 systemd service..."

sudo tee \${SERVICE_DIR}/pm2-deploy.service > /dev/null <<EOL
[Unit]
Description=PM2 process manager for Node.js
After=network.target

[Service]
User=deploy
Restart=always
ExecStart=/usr/local/bin/pm2 resurrect
ExecReload=/usr/local/bin/pm2 reload all
ExecStop=/usr/local/bin/pm2 kill

[Install]
WantedBy=multi-user.target
EOL

# Ensure the apps-available and apps-enabled directories exist for uWSGI
echo "Creating uWSGI directories for apps-available and apps-enabled..."
sudo mkdir -p /etc/uwsgi/apps-available /etc/uwsgi/apps-enabled

# Reload systemd to apply the changes
echo "Reloading systemd daemon to apply the new jobs..."
sudo systemctl daemon-reload

# Enable services so they start on boot
echo "Enabling Nginx, uWSGI, and PM2 services to start on boot..."
sudo systemctl enable nginx
sudo systemctl enable uwsgi
sudo systemctl enable pm2-deploy

# Start the services
echo "Starting Nginx, uWSGI, and PM2 services..."
sudo systemctl start nginx
sudo systemctl start uwsgi
sudo systemctl start pm2-deploy

echo "Systemd jobs setup complete."
EOF

./folders_setup.sh "$linode_ip"
