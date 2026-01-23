#!/bin/bash

# Load values from .env faile
if [ -f .env ]; then
  export $(grep -v '^#' .env | xargs)
else
  echo "Error: .env file not found."
  exit 1
fi

# Check if the correct number of arguments are provided
if [ "$#" -ne 2 ]; then
    echo "Usage: $0 <SSH_KEY> <DROPLET_IP>"
    exit 1
fi

# Assign arguments to variables
SSH_KEY1=$1
DROPLET_IP=$2

# Commands to be executed on the droplet
ssh -i $SSH_KEY $DEPLOY_USER@$DROPLET_IP /bin/bash <<'EOF'

# Ensure non-interactive mode is used for apt operations
export DEBIAN_FRONTEND=noninteractive

#echo "Killing existing apt processes to attempt to release the lock..."
#sudo pkill -9 apt apt-get

# Wait a bit for processes to be killed
#sleep 5

# Force a configuration of the dpkg that was left pending
#sudo dpkg --configure -a

# Update package list
sudo apt-get update
sudo apt-get -y upgrade



# Install Python 3.11+
if ! command -v python3.11 &> /dev/null; then
    sudo apt install -y software-properties-common
    sudo add-apt-repository -y ppa:deadsnakes/ppa
    sudo apt update
    sudo apt install -y python3.11
fi

# Verify Python 3.11 installation
sudo python3.11 --version

# Install Nginx
sudo apt install -y nginx

# Install uWSGI
sudo apt install -y uwsgi

# Install PostgreSQL 12+

# Install PostGIS for PostgreSQL
sudo apt install -y python3.11 nginx uwsgi postgis postgresql-14-postgis-3 postgresql-contrib postgis gdal-bin

# Install GDAL
sudo apt install -y gdal-bin

# Install Node 20+
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install -y nodejs

# Verify Node installation
node -v

# Install PM2
sudo npm install -g pm2

# Install psycopg2-binary
sudo apt install -y libpq-dev
sudo apt install -y python3-pip
pip3 install psycopg2-binary

# Install docker
sudo apt update
sudo apt install ca-certificates curl gnupg lsb-release -y
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt update
sudo apt install docker-ce docker-ce-cli containerd.io -y
do chmod +x /usr/local/bin/docker-compose


#install docker-compose
sudo curl -L "https://github.com/docker/compose/releases/download/v2.5.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Apply Executable Permissions to the Binary:
su

# Verify installations
nginx -v
uwsgi --version
psql --version
postgis_version
gdalinfo --version
node -v
npm -v
pm2 -v
python3 -V
docker-compose --version

echo "Installation completed successfully."

EOF
