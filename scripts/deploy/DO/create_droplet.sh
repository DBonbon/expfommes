#!/bin/bash

# Load values from .env file
if [ -f .env ]; then
  export $(grep -v '^#' .env | xargs)
else
  echo "Error: .env file not found."
  exit 1
fi

# Check if required environment variables are set
if [ -z "$DO_API_TOKEN" ] || [ -z "$SSH_KEY" ] || [ -z "$DO_IMAGE" ] || [ -z "$DO_SIZE" ] || [ -z "$DO_REGION" ] || [ -z "$DO_DROPLET_NAME" ]; then
  echo "Error: Please set all required environment variables in the .env file."
  exit 1
fi

# Get the fingerprint of the SSH key
SSH_KEY_FINGERPRINT=$(ssh-keygen -E md5 -lf "$SSH_KEY.pub" | awk '{print $2}' | cut -d: -f2-)

# Create Droplet
create_response=$(curl -s -X POST -H 'Content-Type: application/json' \
  -H "Authorization: Bearer $DO_API_TOKEN" -d \
  '{"name":"'$DO_DROPLET_NAME'","region":"'$DO_REGION'","size":"'$DO_SIZE'","image":"'$DO_IMAGE'","ssh_keys":["'"$SSH_KEY_FINGERPRINT"'"]}' \
  "https://api.digitalocean.com/v2/droplets")

# Check if Droplet creation was successful
droplet_id=$(echo $create_response | jq -r '.droplet.id')

if [ -z "$droplet_id" ] || [ "$droplet_id" == "null" ]; then
  echo "Error: Droplet creation failed."
  echo "Response: $create_response"
  exit 1
else
  echo "Droplet created successfully. Droplet ID: $droplet_id"
fi

# Wait for the Droplet IP address to be assigned
while true; do
  sleep 5
  status_response=$(curl -s -H 'Content-Type: application/json' \
    -H "Authorization: Bearer $DO_API_TOKEN" \
    "https://api.digitalocean.com/v2/droplets/$droplet_id")

  droplet_ip=$(echo $status_response | jq -r '.droplet.networks.v4[0].ip_address')

  # Check if the Droplet has an IP address
  if [ -n "$droplet_ip" ] && [ "$droplet_ip" != "null" ]; then
    break
  fi
done

# Wait for SSH server to be ready
while ! nc -z $droplet_ip 22; do
  echo "Waiting for SSH server to be ready..."
  sleep 5
done

# Print Droplet IP address
echo "Droplet IP address: $droplet_ip"

# Copy SSH Key to the Droplet
scp -i $SSH_KEY $SSH_KEY.pub root@$droplet_ip:/tmp

# SSH into the Droplet to setup SSH Key for root user
ssh -i $SSH_KEY root@$droplet_ip /bin/bash <<EOF

echo "root user is logged to the server."
# Create .ssh directory if it doesn't exist
mkdir -p /root/.ssh

# Move the SSH public key to authorized_keys
cat /tmp/$(basename $SSH_KEY).pub >> /root/.ssh/authorized_keys

# Set appropriate permissions
chmod 700 /root/.ssh
chmod 600 /root/.ssh/authorized_keys

# Clean up temporary files
rm /tmp/$(basename $SSH_KEY).pub

# Confirmation message
echo "SSH key setup completed for root user."

EOF

# Check SSH Connection
ssh -i $SSH_KEY root@$droplet_ip "echo 'SSH connection successful for root user.'"

if [ $? -eq 0 ]; then
  echo "SSH connection confirmed."
else
  echo "Error: SSH connection failed."
  exit 1
fi

export droplet_ip1="${droplet_ip}"
export SSH_KEY1=$SSH_KEY
sleep 10

echo "Script create droplet execution completed."
