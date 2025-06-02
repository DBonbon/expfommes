# to do:


## Stage phase: for this to have a meaning with 
different data, env etc, there is a need to create 

differnent paht, files, etc'

that means:

Adding scripts to folders_setup.sh to stage_folders_setup.sh

also think about the systemd jobs and also about the creating the correct 
webservers vars in stage.yml, here below I only change the 

ansistrano_deploy_to:

webservers:
  hosts:
    stage1:
      ansible_user: deploy
      ansistrano_deploy_to: "/mnt/persist/www/stage_shmil/"
      ansible_port: 22
      ansible_host: stage.shmil.org
      domain: stage.shmil.org
      stage_name: stage

as long as this isn't handled, we should run only prod.yml



2j. add these to the folder_setup script:

    sudo mkdir -p /mnt/persist/nodejs/
    sudo chown deploy:www-data /mnt/persist/nodejs/
    sudo chmod 775 /mnt/persist/nodejs/


Packages to install on droplets:

    net-tools


DetailProduct:

Add categories side bar

Language switcher:

Adjust styling 

drowdown menu 

useRef,  is used to close the dropdown menu when I click outside the dropdown, 

verify it's applied to all dropdowns. 
