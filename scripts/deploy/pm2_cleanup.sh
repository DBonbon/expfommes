#!/bin/bash

# save: chmod +x pm2_cleanup.sh
# run ssh to the server then: sudo ./pm2_cleanup.sh

# Function to clean PM2 for a specific user
clean_pm2_for_user() {
    local user=$1
    echo "Cleaning PM2 for user: $user"
    sudo -u $user bash << EOF
    pm2 stop all
    pm2 delete all
    pm2 kill
    rm -rf ~/.pm2
EOF
}

# Clean PM2 for deploy user
clean_pm2_for_user deploy

# Clean PM2 for root user
sudo bash << EOF
pm2 stop all
pm2 delete all
pm2 kill
rm -rf /root/.pm2
EOF

# Remove any leftover PM2 pid files
sudo rm -f /var/run/pm2*.pid

# Kill any remaining PM2 processes
sudo pkill -f PM2

# Disable PM2 startup scripts
sudo pm2 unstartup systemd

# Remove PM2 global installation (optional, uncomment if you want to completely remove PM2)
# sudo npm remove -g pm2

echo "Thorough PM2 cleanup completed. Please check for any remaining processes."
