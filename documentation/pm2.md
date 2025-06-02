# Summary: Resolving PM2 Double Daemon Issues

Here’s a clear summary of the steps we followed to resolve the PM2 issue and avoid double daemon services, along with key points to pay attention to:

## Steps Followed:

1. **PM2 Cleanup:**
   - We ran `pm2_cleanup.sh` to clean all PM2 processes, both for the `root` and `deploy` users.
   - Verified cleanup by checking for any residual PM2 processes:

    ```bash
    ps aux | grep -i pm2 | grep deploy
    ps aux | grep -i pm2 | grep root
    ```

2. **Systemd Jobs Setup:**
   - Ran `systemd_jobs.sh` to set up systemd jobs for PM2, Nginx, and uWSGI services.
   - After running the script, verified the system state by checking for PM2 processes again (no PM2 processes should start unless triggered explicitly).

3. **Provisioning (`provision.yml`):**
   - Ran the `provision.yml` file to ensure all necessary components (virtualenv, dependencies, ACLs) are correctly set up.
   - Verified again that no PM2 processes had been triggered unintentionally.

4. **Deployment (`deploy.yml`):**
   - Deployed the Django and Next.js application using the `deploy.yml` file.
   - Ensured that the `pm2 reload` command used the correct user (`deploy`) to prevent creating double services.
   - Verified the deployment by checking that only the correct `deploy`-owned PM2 service was running.

## Issues to Pay Attention To:

- **Double Daemon Creation:**
   - Ensure that PM2 is triggered only through the correct user (`deploy`) and not accidentally triggered as `root`.
   - Verify that PM2 processes are not already running for both users before executing any PM2 commands.

- **PM2 Service Files:**
   - Ensure the `pm2-deploy.service` file is configured to run under the `deploy` user with correct environment variables and paths to avoid conflicting with `root` processes.

- **Verification Steps:**
   - After each step, verify the system state by checking for any running PM2 processes using:

    ```bash
    ps aux | grep -i pm2 | grep deploy
    ps aux | grep -i pm2 | grep root
    ```

- **Safe Command Usage:**
   - To avoid unintentionally triggering PM2 daemons, use `pm2 list` or `ps` commands carefully. Do not use commands that start or resurrect PM2 processes unless you are certain of the user context.

- **Consistent User Context:**
   - Ensure that all scripts and tasks related to PM2 are run under the `deploy` user to maintain consistency and avoid ownership conflicts between `root` and `deploy`.

## 1. Changes from Pipit Project:

- **PM2 Config Changes:**
   - Commented out `gid` and `uid` in the `pm2_config.yml.j2` file to avoid permission conflicts.

    ```yaml
    apps:
      - name: {{ project_slug }}
        script: npm
        args: start
        cwd: {{ ansistrano_deploy_to }}/current/src/frontend/
        exec_mode: fork
        instances: 0
        max_memory_restart: "350M"
        #uid: deploy
        #gid: www-data
        env:
          PORT: {{ 3000+(pm2_application_count.stdout|int) }}
          NODE_ENV: production
    ```

- **PM2 Reload Task Changes:**
   - Modified the `after-symlink.yml` task to reload PM2 as the `deploy` user rather than `root`.

    ```yaml
    - name: Reload PM2 app
      become: yes
      become_user: deploy
      shell: "pm2 reload /mnt/persist/nodejs/{{ project_slug }}.yml"
    ```

## About

**PM2** is responsible for process management (starting, stopping, and monitoring your Next.js app). It should be able to manage multiple applications dynamically by reading from configuration files like pm2.yml or by using individual commands.

A PM2 systemd job is a service unit file that defines how the system should manage PM2, the process manager for Node.js applications.
The job makes sure PM2 itself runs as a service, so it can manage your Node.js applications automatically, without requiring manual intervention after reboots.

**Next.js** Application: Should be deployed and configured to run on a specific port (e.g., 3000).

Should listen to incoming requests from the correct environment (production or development).

**PM2 configuration file**, which instructs PM2 to start your Next.js application. This file defines how the application should be started, including which directory to run the app from, the environment, and port settings.

PM2 serves as a process manager. It will read the quartetsblog.yml file and launch the Next.js application using the details provided:



When the root user runs pm2 startup systemd, it creates a systemd unit file named pm2-root.service that is tied specifically to the root user.
This systemd service ensures that PM2 runs as the root user and will manage processes that belong to the root user (i.e., applications started by root using PM2).
To check its status or enable it to start on boot, you can run:

    sudo systemctl enable pm2-deploy
    sudo systemctl status pm2-deploy

The PM2 process will use the root’s PM2 configuration located at /root/.pm2.

checks: check if PM2 starts automatically on system boot via systemd:

    sudo systemctl status pm2-deploy.service


Generate a systemd unit file for PM2 using:

    pm2 startup systemd

This command generates the service file (e.g., pm2-root.service).
Enable the service so that it starts on boot:

    sudo systemctl enable pm2-deploy

Check the status of the service:

    sudo systemctl status pm2-deploy

This can be however inactive, if there is no application that is running in the pm2.


commands to run ad deploy for the root pm2 service:

    sudo pm2 start /mnt/persist/nodejs/quartetsblog.yml
    sudo pm2 reload /mnt/persist/nodejs/quartetsblog.yml
    
    sudo -u deploy pm2 start /mnt/persist/nodejs/quartetsblog.yml
    /etc/systemd/system/pm2-deploy.service
Ensure PM2 is Running on Boot:
    
    sudo pm2 startup systemd
    sudo pm2 save


adding logs:
    
    sudo mkdir -p /mnt/persist/nodejs/logs/
    sudo chown deploy:www-data /mnt/persist/nodejs/logs/
    sudo chmod 775 /mnt/persist/nodejs/logs/

    sudo pm2 reload /mnt/persist/nodejs/quartetsblog.yml
    sudo pm2 logs quartetsblog



/mnt/persist/www/quartetsblog/current/src/frontend/.env.next

 ## usefull command lines:

    sudo lsof -i :3000

    sudo pm2 stop all
    sudo pm2 delete all
    ps aux | grep pm2

    sudo killall -9 node  # Ensures all Node.js instances are stopped
    pm2 show quartetsblog


it's normal if then after i can see color or God deamons:

deploy@localhost:~$ ps aux | grep pm2
root       29694  0.0  5.0 1026136 49324 ?       Ssl  Oct10   0:00 PM2 v5.4.2: God Daemon (/root/.pm2)
deploy     36012  0.0  0.2   6480  2188 pts/2    S+   08:30   0:00 grep --color=auto pm2


mamual start:

    sudo pm2 start /mnt/persist/nodejs/quartetsblog.yml

reload pm2 with the custominze file:

    sudo pm2 reload /mnt/persist/nodejs/quartetsblog.yml


pm2 logs quartetsblog

    sudo systemctl restart pm2-deploy.service

    cd /mnt/persist/www/quartetsblog/current/src/frontend/


    `sudo tail -f /mnt/persist/logs/nextjs_output.log`
    sudo tail -f /mnt/persist/logs/nextjs_error.log
