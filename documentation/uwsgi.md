# uwsgi


run comamnds:

    /mnt/persist/www/quartetsblog/shared/venv/bin/python /mnt/persist/www/quartetsblog/current/src/manage.py migrate --noinput


i.e. "path to venv" "path to manage.py file" "command" --noinput

makemigrqations

    /mnt/persist/www/quartetsblog/shared/venv/bin/python /mnt/persist/www/quartetsblog/current/src/manage.py migrate --noinput

colelct static

    /mnt/persist/www/quartetsblog/shared/venv/bin/python /mnt/persist/www/quartetsblog/current/src/manage.py collectstatic --noinput



find env vars:

/mnt/persist/www/quartetsblog/shared/venv/bin/python /mnt/persist/www/quartetsblog/current/src/manage.py shell

import os
print(os.getenv('ALLOWED_HOSTS'))


run uwsgi manually with https;
uwsgi --ini /mnt/persist/uwsgi/conf.d/quartetsblog.ini --https-socket :8000 --https :8000,/etc/letsencrypt/live/shmil.org/fullchain.pem,/etc/letsencrypt/live/shmil.org/privkey.pem



Todo:
sudo usermod -aG ssl-cert deploy

sudo apt-get install uwsgi-plugin-python3 uwsgi-plugin-ssl


create a reload file:
sudo touch /mnt/persist/www/quartetsblog/reload
sudo chmod 664 /mnt/persist/www/quartetsblog/reload


when uwsgi ini runs manually, ensure to close it before reruning deploy.yml:

sudo systemctl stop uwsgi

verify 

ps aux | grep uwsgi


sudo kill -9 <process_id>




sudo mkdir -p /run/uwsgi/app/quartetsblog
sudo chown www-data:www-data /run/uwsgi/app/quartetsblog
sudo chmod 775 /run/uwsgi/app/quartetsblog


sudo mkdir -p /run/uwsgi/app/{{ project_slug }}
sudo chown www-data:www-data /run/uwsgi/app/{{ project_slug }}
sudo chmod 775 /run/uwsgi/app/{{ project_slug }}

cat > test.ini << EOF
[uwsgi]
http-socket = :4000
chdir = /mnt/persist/www/fommes-stage/current/src
module = tekistage.wsgi:application
virtualenv = /mnt/persist/www/fommes-stage/shared/venv
pythonpath = /mnt/persist/www/fommes-stage/current/src
master = true
processes = 1
env = DJANGO_SETTINGS_MODULE=tekistage.settings.dev
logto = /tmp/uwsgi-test.log
EOF