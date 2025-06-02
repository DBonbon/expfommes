📌 Verification Checklist for PostgreSQL Deployment (postgres1 in deploy1)
🛠️ System-Level Checks

✅ Check 1: PostgreSQL Service is Running

sudo systemctl status postgresql

    Expected Output:

    Active: active (running) since ...

✅ Check 2: Root User Can Log In Without a Password

sudo -u postgres psql -c "SELECT 'Root authentication works' AS status;"

    Expected Output:

     status
    ------------------
     Root authentication works

✅ Check 3: Deploy User Exists in OS

id deploy

    Expected Output:

    uid=1001(deploy) gid=1001(deploy) groups=1001(deploy),27(sudo)

    (Confirming deploy is part of the sudo group)

✅ Check 4: PostgreSQL is Listening for Connections on localhost

sudo -u postgres psql -c "SHOW listen_addresses;"

    Expected Output:

     listen_addresses
    ------------------
     localhost

✅ Check 5: pg_hba.conf is Correct

sudo cat /etc/postgresql/16/main/pg_hba.conf | grep -E 'local|host'

    Expected Lines:

    local   all   postgres   peer
    local   all   all   md5
    host all deploy 127.0.0.1/32 md5

🎯 PostgreSQL-Specific Checks

✅ Check 6: deploy User Exists in PostgreSQL and is a Superuser

sudo -u postgres psql -c "\du" | grep deploy

    Expected Output:

    deploy    | Superuser, Create role, Create DB

✅ Check 7: fommes Database Exists and is Owned by fommes

sudo -u postgres psql -d fommes -c "SELECT datname, pg_catalog.pg_get_userbyid(datdba) FROM pg_database WHERE datname = 'fommes';"

    Expected Output:

     datname | pg_get_userbyid
    ---------+-----------------
     fommes  | fommes

✅ Check 8: deploy User Can Log In to PostgreSQL

PS  copy password from:

   cat /mnt/persist/www/fommes/shared/.env

PGPASSWORD="your_database_password" psql -U deploy -d fommes -h 127.0.0.1 -c "SELECT 'Deploy authentication works' AS status;"

    Expected Output:

     status
    ------------------------
     Deploy authentication works

✅ Check 9: PostGIS Extension is Installed and Works

PGPASSWORD="your_database_password" psql -U deploy -d fommes -h 127.0.0.1 -c "SELECT postgis_version();"

    Expected Output:

     postgis_version
    ------------------
     3.4 USE_GEOS=1 USE_PROJ=1 USE_STATS=1

✅ Check 10: Deploy User Has Permissions on fommes Database

sudo -u postgres psql -d fommes -c "SELECT grantee, privilege_type FROM information_schema.role_table_grants WHERE grantee = 'deploy';"

    Expected Output: (Shows privileges like SELECT, INSERT, UPDATE, etc.)

✅ Check 11: No Authentication Issues in PostgreSQL Logs

sudo journalctl -u postgresql --no-pager | grep "authentication failed"

    Expected Output: (No output, meaning no authentication failures.)
