#!/bin/bash

# Load environment variables
source .env

# Install doctl
sudo snap install doctl

# Authenticate doctl
sudo -E doctl auth init

# Verify the installation
sudo -E doctl account get
