//linode.md
# Linode set up and scripts:


1. Install Linode CLI
if windows:

        curl -s https://api.linode.com/cli.sh | sudo bash

else:

    sudo apt update
    sudo apt install python3 python3-pip

1. Add .local/bin to Your PATH

Open your shell configuration file (.bashrc, .zshrc, or equivalent) in your home directory:


        nano ~/.bashrc

Add the following line at the end of the file:

    export PATH=$PATH:/home/nuser/.local/bin

Apply the Changes

    source ~/.bashrc
    source .env   
    #important else the values cannot be imported


Verify the Installation

    linode-cli --version

2. configure the CLI
    
    
    linode-cli configure

for this Linode API token. You can generate this from the Linode API Tokens page.

întsall this as linodes needs it to parse json

    sudo apt update
    sudo apt install jq

create a scripts:

check syntax error:

    bash -h your_script.sh

make executable:

    chmod +x your_script.sh


then for the provision:

    sudo apt update
    sudo apt install python3.11-venv
    
    cd deploy
    python3.11 -m venv venv
    source venv/bin/activate
    venv\Scripts\activate # on windows


deploy divers comnmands:


   sudo systemctl status uwsgi.service
   sudo journalctl -xeu uwsgi.service



venv related commands:

list all packages installed in venv:

      /mnt/persist/www/quartetsblog/shared/venv/bin/pip list


/mnt/persist/www/quartetsblog/current/src

/mnt/persist/www/quartetsblog/current/src/frontend

uwsgi issues:

nano /mnt/persist/uwsgi/conf.d/quartetsblog.ini
cat /mnt/persist/nginx/conf.d/quartetsblog.conf
add socket to file, was added to the provision.yml


 /etc/systemd/system/uwsgi.service

/etc/systemd/system/nginx.service

/etc/nginx/nginx.conf

/etc/nginx/sites-available/

/etc/nginx/sites-enabled/
sudo systemctl daemon-reload

/etc/systemd/system/pm2-deploy.service
/mnt/persist/nodejs/pm2_config.yml


sudo service nginx restart


sudo systemctl daemon-reload
sudo systemctl restart pm2-deploy.service
sudo systemctl status pm2-deploy.service




to do: ensure the deploy is a memeber of the www-data group

add it to www-data group if needed;

      sudo usermod -aG www-data deploy

check if the deploy user has sudo permissions;

      sudo -l -U deploy

Set up PM2 systemd job from scratch:

      pm2 startup systemd -u deploy --hp /home/deploy

Verify PM2 systemd service:

      sudo systemctl enable pm2-deploy.service
      sudo systemctl start pm2-deploy.service
      sudo systemctl status pm2-deploy.service


Loading quartetsblog.yml and Verifying it in PM2

      pm2 start /mnt/persist/nodejs/quartetsblog.yml --name quartetsblog

Save the PM2 process:

Ensure that the PM2 configuration is saved for future use after system reboots.

      pm2 save

Verify quartetsblog in the PM2 list:

      pm2 list

Verify Next.js Application Running on Port 3001

      pm2 logs quartetsblog

Testing from local machine:

      ssh -L 3001:localhost:3001 deploy@your-linode-ip

c
/mnt/persist/nodejs/quartetsblog.yml

##

cd /mnt/persist/www/quartetsblog/current/src/frontend/

npm install
npm audit fix
npm start



todo:


add to provision if not done before:
sudo rm /etc/nginx/sites-enabled/default
sudo rm /etc/nginx/sites-available/default

ensure that sites available is symlinked to sites enabled.

Nginx Global Configuration:

The /etc/nginx/nginx.conf is set up to include all configurations in sites-enabled



commands to run to check deploy:
sudo pm2 list
sudo lsof -i :3001
ps aux | grep node
sudo systemctl status



mkdir -p /var/log/nginx/
mkdir -p /var/log/nginx/

/mnt/persist/logs/nextjs_output.log
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log




## Save current working config on the system, ex:

    mkdir -p /mnt/persist/www/quartetsblog/shared/bak
    sudo cp /mnt/persist/nodejs/quartetsblog.yml /mnt/persist/www/quartetsblog/shared/bak/quartetsblog.yml.bak
    sudo cp /etc/systemd/system/pm2-deploy.service /etc/systemd/system/pm2-deploy.service.bak
    sudo cp /mnt/persist/nginx/conf.d/quartetsblog.conf /mnt/persist/www/quartetsblog/shared/bak/quartetsblog.conf.bak

    ls -ld /mnt/persist/www/quartetsblog/current/src/frontend/ /mnt/persist/nodejs/ /home/deploy/.pm2/ > /mnt/persist/www/quartetsblog/shared/bak/permissions_notes.txt
ne
