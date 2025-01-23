# Stystem jobs general



## Reboot notes:

### Theory:

1. Use tmpfiles.d for Managing Ephemeral Directories:

Systemd has a built-in mechanism called tmpfiles.d that can be used to manage temporary directories like /run/uwsgi. You can define rules for creating and managing these directories on reboot.

2. Create a tmpfiles.d Configuration File:

In this approach, you create a file under /etc/tmpfiles.d/ that will instruct systemd to create the necessary directories at boot time.
This file will contain the necessary information to create all the required directories and set the correct permissions.


### **Example Solution Using tmpfiles.d:**

**Step 1: Create a tmpfiles.d Configuration File**

Create a new file at 

    /etc/tmpfiles.d/uwsgi.conf (you can name it however you prefer).

    sudo touch /etc/tmpfiles.d/uwsgi.conf
    sudo nano /etc/tmpfiles.d/uwsgi.conf

Add the following lines to handle multiple uWSGI apps and their respective socket directories:
ini

    d /run/uwsgi/app/quartetsblog 0755 deploy www-data -
    d /run/uwsgi/app/anotherapp 0755 deploy www-data -
    d /run/uwsgi/app/yetanotherapp 0755 deploy www-data -

* The d directive creates a directory.
* /run/uwsgi/app/<app_name> specifies the path to the directory.
* 0755 sets the directory permissions.
* deploy www-data sets the owner and group for the directory.
* The - at the end means no specific age for the directory.

**Step 2: Reload systemd-tmpfiles to Apply the New Configuration**

After adding the configuration file, tell systemd to apply it:

    sudo systemd-tmpfiles --create /etc/tmpfiles.d/uwsgi.conf

This command creates the necessary directories immediately based on the configuration file. After every reboot, systemd-tmpfiles will automatically recreate those directories.

**Step 3: Ensure the Systemd Service for tmpfiles Is Active**

Systemd will automatically apply the rules in /etc/tmpfiles.d/ on every boot. You can verify that systemd-tmpfiles is enabled and running by using the following commands:

    sudo systemctl status systemd-tmpfiles-setup

If it’s not enabled, you can enable it:

    sudo systemctl enable systemd-tmpfiles-setup
