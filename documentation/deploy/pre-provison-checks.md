🛠️ Step 1: Pre-Provision Checks

Before provisioning, check if the system meets requirements:
✅ Check if Deploy is a Sudo User

sudo -l -U deploy

    If deploy is a sudo user, it should show:

(ALL : ALL) ALL

If not, add deploy to sudoers:

sudo usermod -aG sudo deploy


2.
✅ Check if PostgreSQL is Running

sudo systemctl status postgresql

    If not running, start it:

sudo systemctl start postgresql
sudo systemctl enable postgresql

📌 Updated postgres1 Context in deploy1

This update ensures:

    Database Name & User: fommes
    Database Password: Generated dynamically via Ansible
    Root User:
        Can access PostgreSQL without a password.
        Can manage all PostgreSQL tasks.
    Deploy User:
        Is a sudo user (at OS level).
        Exists in PostgreSQL as a superuser.
        Can log into fommes with the generated password.
    Authentication Rules (pg_hba.conf):
        Root logs in without a password.
        Deploy uses password authentication.

🛠️ Step 1: Pre-Provision Checks

Before provisioning, check if the system meets requirements:
✅ Check if Deploy is a Sudo User

sudo -l -U deploy

    If deploy is a sudo user, it should show:

(ALL : ALL) ALL

If not, add deploy to sudoers:

    sudo usermod -aG sudo deploy

✅ Check if PostgreSQL is Running

sudo systemctl status postgresql

    If not running, start it:

    sudo systemctl start postgresql
    sudo systemctl enable postgresql

✅ Check if Root Can Log in Without Password

sudo -u postgres psql -c "SELECT 'Root authentication works' AS status;"

    If this fails, check pg_hba.conf.

✅ Check if Deploy Exists in PostgreSQL

sudo -u postgres psql -c "\du" | grep deploy

    If deploy is missing, it will not appear in the list.
