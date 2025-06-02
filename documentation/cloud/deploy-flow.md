# Linode creation

1. run test_linode commands manually. 

2. validate all scripts:
   
    +x chmod scipt_name.sh

3. run:
    
the scripts are desgined to avoid overlapping, duplicates tasks. I.e. feel free to re-run them in case of an error. 

    ./create_linode.sh

this create a cloud space on linode and call the add-deploy-user

this should then trigger, subsequently:

    - add_deploy_user.sh 
add deploy user with full root rights. 

    - authorized_keys.sh
ensures the ssh key is properly set up at the linode side for root and deploy.

    - folders_setjup.sh
creating folders so systemd-jobs and packages can be located accordance the providsion and deploy architecture.

    - install_packages.sh
all the goodies needed to run the cloud service
    
    - systemd_jobs.sh
set up nginx, pm2, uwsgi jobs necessary for the provision. 



if all works try:
ssh -i $ssh-key root@$linode_ip
ssh -i /home/nuser/.ssh/fommes root@172.233.245.187
ssh -i /home/nuser/.ssh/fommes deploy@172.233.245.187

## Troubleshooting Steps

1. If either root or deploy login fails:

    Check Permissions on the Linode: SSH into the Linode as a working user (e.g., root) and verify:

ls -la /root/.ssh
ls -la /home/deploy/.ssh

2. Check Permissions on the Linode: SSH into the Linode as a working user (e.g., root) and verify:

ls -la /root/.ssh
ls -la /home/deploy/.ssh

4. Verify the contents of the authorized_keys file 
to ensure it has the right ssh-key added to the cloud


    cat /root/.ssh/authorized_keys

i.e. againts this:

Run the following command to view the public key:

    cat ~/.ssh/fommes.pub

if it isn't go to profile, drop down menu, ssh, add ssh

**Step 1: Start the SSH Agent**

Run the following command to start the SSH agent:

    eval $(ssh-agent)

This will start the SSH agent and set the necessary environment variables for your shell session.

**Step 2: Add the SSH Key**

Now add your SSH key:

    eval $(ssh-agent)
    ssh-add /home/nuser/.ssh/fommes

You should see a confirmation that the key has been added, such as:

    Identity added: /home/nuser/.ssh/fommes (/home/nuser/.ssh/fommes)

**Step 3: Verify the Key**

Check if the key is successfully added:

    ssh-add -l

This should list the fingerprint of your key.
$
**Step 4: Test SSH Connection**

Test the connection to your Linode server to ensure the key is being used:

    ssh root@fommes.org




on the server ensure paswordless etc ion the sshd:

3. SSH Daemon Configuration

While SSH works manually, ensure the SSH daemon on your server allows passwordless authentication using public keys.

What to Check on the Server:

Log in manually:

    ssh root@fommes.org

Inspect the SSH daemon configuration:

    sudo cat /etc/ssh/sshd_config

Ensure the following settings:

    PermitRootLogin yes
    PubkeyAuthentication yes
    PasswordAuthentication no

Restart the SSH daemon if changes are made:

    sudo systemctl restart sshd
