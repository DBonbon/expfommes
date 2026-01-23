#!/bin/bash

# Check if Linode IP is passed as an argument
if [ -z "$1" ]; then
  echo "Error: Linode IP not provided."
  exit 1
fi

LINODE_IP="$1"  # Standardized variable name

# Load values from .env file
if [ -f .env ]; then
  source .env
else
  echo "Error: .env file not found."
  exit 1
fi

# Copy SSH Key to Linode and create deploy user
scp -o StrictHostKeyChecking=no -i "$SSH_KEY" "$SSH_KEY.pub" root@$LINODE_IP:/tmp

# SSH into the Linode to create the deploy user and set up SSH keys
ssh -o StrictHostKeyChecking=no -i "$SSH_KEY" root@$LINODE_IP /bin/bash <<EOF
echo "Root user logged in."

# Create deploy user if it doesn't exist
if ! id -u deploy > /dev/null 2>&1; then
  useradd -m -s /bin/bash deploy
  usermod -aG sudo deploy  # Add deploy user to sudo group
  echo "Deploy user created and added to sudo group."
else
  echo "Deploy user already exists."
fi

# Set up SSH for the deploy user
mkdir -p /home/deploy/.ssh
cat /tmp/$(basename $SSH_KEY).pub >> /home/deploy/.ssh/authorized_keys
chown -R deploy:deploy /home/deploy/.ssh
chmod 700 /home/deploy/.ssh
chmod 600 /home/deploy/.ssh/authorized_keys
rm /tmp/$(basename $SSH_KEY).pub

# Grant passwordless sudo privileges to deploy user
echo "deploy ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/deploy
chmod 440 /etc/sudoers.d/deploy

echo "SSH key and sudo setup completed for deploy user."
EOF

# Confirm SSH Connection for deploy user
ssh -o StrictHostKeyChecking=no -i "$SSH_KEY" deploy@$LINODE_IP "echo 'SSH connection successful for deploy user.'"

if [ $? -eq 0 ]; then
  echo "SSH connection confirmed for deploy user."
else
  echo "Error: SSH connection failed."
  exit 1
fi

echo "Deploy user setup completed."

# Trigger authorized_keys.sh and pass Linode IP
echo "Passing Linode IP to authorized_keys.sh: $LINODE_IP"
./authorized_keys.sh "$LINODE_IP"
