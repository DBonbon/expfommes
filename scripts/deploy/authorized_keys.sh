#!/bin/bash

# Ensure the Linode IP is passed as an argument
if [ -z "$1" ]; then
  echo "Error: Please provide the Linode IP as an argument."
  exit 1
fi

LINODE_IP="$1"

# Load environment variables from .env
if [ -f .env ]; then
  source .env
else
  echo "Error: .env file not found."
  exit 1
fi

# Verify required variables
if [ -z "$SSH_KEY" ]; then
  echo "Error: Please set SSH_KEY in the .env file."
  exit 1
fi

# Paths
SSH_KEY_PUB="${SSH_KEY}.pub"
REMOTE_TMP_KEY="/tmp/$(basename $SSH_KEY_PUB)"

# Verify the SSH public key exists
if [ ! -f "$SSH_KEY_PUB" ]; then
  echo "Error: Public key file not found at $SSH_KEY_PUB."
  exit 1
fi

# Copy the public key to the Linode
scp -o StrictHostKeyChecking=no -i "$SSH_KEY" "$SSH_KEY_PUB" root@$LINODE_IP:$REMOTE_TMP_KEY

# SSH into the Linode to configure SSH settings and set up authorized_keys
ssh -o StrictHostKeyChecking=no -i "$SSH_KEY" root@$LINODE_IP /bin/bash <<EOF
echo "Configuring SSH settings and setting up authorized_keys..."

# Function to set up authorized_keys for a user
setup_authorized_keys() {
  local USERNAME="\$1"
  local HOME_DIR="\$2"
  local TMP_KEY="\$3"

  echo "Setting up authorized_keys for user: \$USERNAME"

  # Ensure .ssh directory exists
  mkdir -p "\$HOME_DIR/.ssh"

  # Prevent duplicates: Only append if the key is not already present
  if ! grep -Fxq "\$(cat \$TMP_KEY)" "\$HOME_DIR/.ssh/authorized_keys"; then
    cat "\$TMP_KEY" >> "\$HOME_DIR/.ssh/authorized_keys"
    echo "Public key added to \$HOME_DIR/.ssh/authorized_keys for \$USERNAME."
  else
    echo "Public key already exists in \$HOME_DIR/.ssh/authorized_keys for \$USERNAME."
  fi

  # Set permissions
  chmod 700 "\$HOME_DIR/.ssh"
  chmod 600 "\$HOME_DIR/.ssh/authorized_keys"

  # Ensure correct ownership
  if [ "\$USERNAME" != "root" ]; then
    chown -R "\$USERNAME:\$USERNAME" "\$HOME_DIR/.ssh"
  fi
}

# Configure SSH daemon settings
echo "Configuring SSH daemon settings..."
sed -i 's/^#PermitRootLogin.*/PermitRootLogin yes/' /etc/ssh/sshd_config
sed -i 's/^#PubkeyAuthentication.*/PubkeyAuthentication yes/' /etc/ssh/sshd_config
sed -i 's/^#PasswordAuthentication.*/PasswordAuthentication no/' /etc/ssh/sshd_config

# Set up for root
setup_authorized_keys "root" "/root" "$REMOTE_TMP_KEY"

# Set up for deploy (only if user exists)
if id -u deploy > /dev/null 2>&1; then
  setup_authorized_keys "deploy" "/home/deploy" "$REMOTE_TMP_KEY"
else
  echo "Deploy user does not exist. Skipping deploy setup."
fi

# Restart SSH service to apply changes
echo "Restarting SSH service..."
systemctl restart sshd

# Clean up the temporary key
rm -f "$REMOTE_TMP_KEY"

echo "SSH configuration and authorized_keys setup completed."
EOF

# Verify `deploy` sudo permissions
ssh -o StrictHostKeyChecking=no -i "$SSH_KEY" root@$LINODE_IP /bin/bash <<EOF
echo "Verifying sudo permissions for deploy user..."
if sudo -lU deploy 2>/dev/null | grep -q "(ALL) NOPASSWD:ALL"; then
  echo "Deploy user has correct sudo permissions."
else
  echo "Adding sudo permissions for deploy user..."
  echo "deploy ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/deploy
  chmod 440 /etc/sudoers.d/deploy
  echo "Sudo permissions for deploy user configured."
fi
EOF

echo "Passing Linode IP to folders_setup.sh: $LINODE_IP"
./folders_setup.sh "$LINODE_IP"
