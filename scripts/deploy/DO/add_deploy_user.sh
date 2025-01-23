#!/bin/bash

# Load values from .env file
if [ -f .env ]; then
  export $(grep -v '^#' .env | xargs)
else
  echo "Error: .env file not found."
  exit 1
fi

# Check if required environment variables are set
if [ -z "$DEPLOY_USER" ]; then
  echo "Error: Please set DEPLOY_USER in the .env file."
  exit 1
fi

DROPLET_IP="${1}"
SSH_KEY="/home/nuser/.ssh/id_rsa_openlines"

echo "Using SSH key at $SSH_KEY to connect to $DROPLET_IP as root..."

# Execute commands on the remote machine
ssh -i $SSH_KEY -o StrictHostKeyChecking=no root@$DROPLET_IP /bin/bash <<EOF
echo "Starting to add deploy user..."

# Add deploy user if it doesn't exist
if ! id "$DEPLOY_USER" &>/dev/null; then
    useradd -m -s /bin/bash $DEPLOY_USER
    echo "User $DEPLOY_USER added."
else
    echo "User $DEPLOY_USER already exists."
fi

# Setup SSH keys for deploy user
mkdir -p /home/$DEPLOY_USER/.ssh
cp /root/.ssh/authorized_keys /home/$DEPLOY_USER/.ssh/
chmod 700 /home/$DEPLOY_USER/.ssh
chmod 600 /home/$DEPLOY_USER/.ssh/authorized_keys
chown -R $DEPLOY_USER:$DEPLOY_USER /home/$DEPLOY_USER/.ssh

echo "SSH keys configured for $DEPLOY_USER. User setup complete."

# Add deploy user to sudo group
usermod -aG sudo $DEPLOY_USER

# Configure passwordless sudo for the deploy user
echo '$DEPLOY_USER ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/$DEPLOY_USER
chmod 0440 /etc/sudoers.d/$DEPLOY_USER

echo "Sudo privileges configured for $DEPLOY_USER."

EOF

echo "Script execution completed."
