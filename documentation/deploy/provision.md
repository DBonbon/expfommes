# **Provisioning Playbook Documentation**

This Ansible playbook sets up a **Python virtual environment**, configures **PostgreSQL**, **uWSGI**, and **NGINX**, and prepares the deployment environment for a Wagtail/Django project. The SSL setup and ACME challenge handling are currently **commented out** for later integration.

## **Table of Contents**
- [Setup Overview](#setup-overview)
- [Variables](#variables)
- [Task Breakdown](#task-breakdown)
  - [Python Virtual Environment](#python-virtual-environment)
  - [PostgreSQL Configuration](#postgresql-configuration)
  - [uWSGI Configuration](#uwsgi-configuration)
  - [NGINX Configuration](#nginx-configuration)
  - [Generating Environment Files](#generating-environment-files)
  - [Cron Jobs](#cron-jobs)
  - [Commented-out SSL Configuration](#commented-out-ssl-configuration)
- [Handlers](#handlers)
- [Future Work](#future-work)

---

## **Setup Overview**
- Installs **Python virtual environment** and dependencies.
- Configures **PostgreSQL authentication** to allow root access without a password.
- Sets up **uWSGI** to serve the application.
- Configures **NGINX** as a reverse proxy.
- Fetches **Linode's public IP** dynamically.
- Generates **Django** and **Next.js** environment files.

---

## **Variables**
```yaml
ansistrano_deploy_to: /mnt/persist/www/{{ project_slug }}
ansible_user: root
system_python_interpreter: /usr/bin/python3
venv_path: "{{ ansistrano_deploy_to }}/shared/venv"
venv_python_interpreter: "{{ venv_path }}/bin/python"
venv_pip: "{{ venv_path }}/bin/pip"
postgresql_version: "16"


# Provisioning Playbook Documentation

## Task Breakdown

### Python Virtual Environment

Creates a **virtual environment** for isolated package management.

```yaml
- name: Create Python virtual environment
  command: python3 -m venv {{ venv_path }}
  args:
    creates: "{{ venv_python_interpreter }}"
```

Ensures that **pip and related tools** are up to date.

```yaml
- name: Upgrade pip, setuptools, and wheel
  command: "{{ venv_pip }} install --upgrade pip setuptools wheel packaging"
  args:
    creates: "{{ venv_path }}/lib/python*/site-packages/packaging"
```

---

### PostgreSQL Configuration

- Allows **root** to access PostgreSQL without a password.
- Ensures **peer authentication** for the `postgres` user.
- Restarts PostgreSQL after modifying `pg_hba.conf`.

```yaml
- name: Configure PostgreSQL authentication (pg_hba.conf)
  block:
    - name: Allow root user to access PostgreSQL without a password
      lineinfile:
        path: /etc/postgresql/{{ postgresql_version }}/main/pg_hba.conf
        insertafter: '^# "local" is for Unix domain socket connections only'
        line: 'local   all   all   peer'

    - name: Allow postgres user to authenticate without a password
      lineinfile:
        path: /etc/postgresql/{{ postgresql_version }}/main/pg_hba.conf
        regexp: '^local\s+all\s+postgres\s+\w+'
        line: 'local   all   postgres   peer'
        owner: postgres
        group: postgres
        mode: '0644'
  notify: Restart PostgreSQL
```

**Verifies authentication:**

```yaml
- name: Verify PostgreSQL authentication
  command: sudo -u postgres psql -c "SELECT 'Authentication successful' AS status;"
  register: pg_auth_test
  changed_when: false
  ignore_errors: true

- name: Fail if PostgreSQL authentication test fails
  fail:
    msg: "PostgreSQL authentication failed! The 'postgres' user could not log in without a password."
  when: pg_auth_test.rc != 0
```

**Creates database and user:**

```yaml
- name: Create PostgreSQL database
  postgresql_db:
    name: "{{ database_name }}"
    lc_collate: en_US.utf8
    lc_ctype: en_US.utf8
    template: template0
  become_user: postgres

- name: Create PostgreSQL user
  postgresql_user:
    name: "{{ database_user }}"
    password: "{{ database_password }}"
    db: "{{ database_name }}"
  become_user: postgres
```

---

### uWSGI Configuration

- **uWSGI** is used to serve the Django application.
- Configuration is placed in `/mnt/persist/uwsgi/conf.d/`.

```yaml
- name: Configure uWSGI
  block:
    - name: Create uWSGI config file
      template:
        src: files/uwsgi.ini.j2
        dest: "/mnt/persist/uwsgi/conf.d/{{ project_slug }}.ini"
        mode: 0664
```

Symlinks configuration:

```yaml
- name: Symlink uWSGI config to apps-available and apps-enabled
  file:
    src: "/mnt/persist/uwsgi/conf.d/{{ project_slug }}.ini"
    dest: "{{ item }}"
    state: link
  loop:
    - "/etc/uwsgi/apps-available/{{ project_slug }}.ini"
    - "/etc/uwsgi/apps-enabled/{{ project_slug }}.ini"
```

---

### NGINX Configuration

```yaml
- name: Remove default NGINX configs
  file:
    path: "{{ item }}"
    state: absent
  loop:
    - "/etc/nginx/sites-available/default"
    - "/etc/nginx/sites-enabled/default"
```

Deploys custom **NGINX** configuration:

```yaml
- name: Deploy custom NGINX config
  template:
    src: files/nginx.conf.j2
    dest: "/mnt/persist/nginx/conf.d/{{ project_slug }}.conf"
    mode: '0664'
```

Symlinks the **NGINX configuration**:

```yaml
- name: Symlink NGINX config
  file:
    src: "/mnt/persist/nginx/conf.d/{{ project_slug }}.conf"
    dest: "{{ item }}"
    state: link
  loop:
    - "/etc/nginx/sites-available/{{ project_slug }}.conf"
    - "/etc/nginx/sites-enabled/{{ project_slug }}.conf"
```

---

### Generating Environment Files

Fetches **Linode public IP** dynamically:

```yaml
- name: Fetch Linode public IP
  command: "curl -s ifconfig.me"
  register: linode_public_ip
  changed_when: false

- name: Set Linode IP as a fact
  set_fact:
    linode_ip: "{{ linode_public_ip.stdout }}"
```

Generates **Django and Next.js `.env` files**:

```yaml
- name: Create Django .env file
  template:
    src: files/.env.j2
    dest: "{{ ansistrano_deploy_to }}/shared/.env"
    owner: deploy
    group: www-data
    mode: 0664
```

---

### Cron Jobs

Schedules **Wagtail cron jobs** and **Certbot renewal**:

```yaml
- name: Add Wagtail cron job
  lineinfile:
    path: /mnt/persist/etc/crontab
    line: "0 * * * * www-data {{ ansistrano_deploy_to }}/shared/venv/bin/python {{ ansistrano_deploy_to }}/current/src/manage.py publish_scheduled_pages"
    create: yes
    mode: 0644
```

---

## Commented-out SSL Configuration

- The **SSL setup** using Certbot is currently **disabled**.
- It includes:
  - Creating the **ACME challenges directory**.
  - Installing **Certbot**.
  - **Generating an SSL certificate** using Let's Encrypt.

```yaml
# - name: Install Certbot and NGINX plugin
#   apt:
#     name:
#       - certbot
#       - python3-certbot-nginx
#     state: present
#     update_cache: yes
```

---

## Handlers

Restart **PostgreSQL** if configuration changes:

```yaml
handlers:
  - name: Restart PostgreSQL
    become: true
    service:
      name: postgresql
      state: restarted
```

---

## Future Work

- **Re-enable SSL configuration** after ensuring NGINX and PostgreSQL are fully stable.
- **Verify allowed hosts** in `.env` to prevent unintended access issues.

---

This documentation ensures clarity for future maintenance and updates. 🚀


