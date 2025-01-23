#!/bin/bash

# Load values from cleaned .env file
if [ -f .env ]; then
  source .env
else
  echo "Error: .env file not found."
  exit 1
fi

# Check if required environment variables are set
if [ -z "$LINODE_API_TOKEN" ] || [ -z "$SSH_KEY" ] || [ -z "$LINODE_IMAGE" ] || [ -z "$LINODE_SIZE" ] || [ -z "$LINODE_REGION" ] || [ -z "$LINODE_NAME" ]; then
  echo "Error: Please set all required environment variables in the .env file."
  exit 1
fi

# Proceed with Linode creation
linode-cli linodes create \
  --root_pass $(openssl rand -base64 32) \
  --image "$LINODE_IMAGE" \
  --region "$LINODE_REGION" \
  --type "$LINODE_SIZE" \
  --label "$LINODE_NAME" \
  --authorized_keys "$(cat $SSH_KEY.pub)"

# Get Linode ID
linode_id=$(linode-cli linodes list --label "$LINODE_NAME" --json | jq -r '.[0].id')

if [ -z "$linode_id" ]; then
  echo "Error: Linode creation failed."
  exit 1
else
  echo "Linode created successfully. Linode ID: $linode_id"
fi

# Wait for Linode to be assigned an IP
while true; do
  sleep 5
  linode_ip=$(linode-cli linodes view "$linode_id" --json | jq -r '.[0].ipv4[0]')

  if [ -n "$linode_ip" ]; then
    echo "Linode IP address: $linode_ip"
    break
  fi
done

# Wait for SSH server to be ready
while ! nc -z $linode_ip 22; do
  echo "Waiting for SSH server to be ready..."
  sleep 5
done

echo "Linode created and ready for SSH access."

# Add a delay before triggering the package installation to allow Linode to stabilize
echo "Waiting for 10 seconds to allow Linode to stabilize..."
sleep 10

# Trigger the add_deploy_user.sh script and pass the Linode IP
./add_deploy_user.sh "$linode_ip"
