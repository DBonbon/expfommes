Below is a **clean developer memo** you can keep in your repo or notes.
It reflects **exactly the workflow you just tested** (PowerShell + GitHub + Render).
No unnecessary theory, only **repeatable steps**.

---

# SSH Setup & Usage Guide (Windows / PowerShell)

This document describes a **clean, repeatable SSH workflow** for development using:

* Windows + PowerShell
* GitHub
* Render.com
* OpenSSH

It explains how to create keys, register them with services, connect via SSH, and copy files.

---

# 1. SSH Directory Structure

All SSH files are stored in:

```
C:\Users\<username>\.ssh\
```

Example:

```
C:\Users\yrfri\.ssh\
    config
    id_ed25519
    id_ed25519.pub
    render_ed25519
    render_ed25519.pub
    known_hosts
```

Meaning:

| File                 | Purpose             |
| -------------------- | ------------------- |
| `id_ed25519`         | GitHub private key  |
| `id_ed25519.pub`     | GitHub public key   |
| `render_ed25519`     | Render private key  |
| `render_ed25519.pub` | Render public key   |
| `known_hosts`        | Servers you trusted |
| `config`             | SSH configuration   |

---

# 2. Ensure SSH Agent is Running

Check agent:

```powershell
Get-Service ssh-agent
```

If not running:

```powershell
Start-Service ssh-agent
```

Load keys:

```powershell
ssh-add $HOME\.ssh\id_ed25519
ssh-add $HOME\.ssh\render_ed25519
```

Verify:

```powershell
ssh-add -l
```

Expected output example:

```
256 SHA256:xxxxx github-yrfri (ED25519)
256 SHA256:xxxxx render-yrfri (ED25519)
```

---

# 3. Creating a New SSH Key

Example: create key for a new service.

```
ssh-keygen -t ed25519 -C "service-name"
```

Save to:

```
C:\Users\<username>\.ssh\service_name
```

Example:

```
C:\Users\yrfri\.ssh\render_ed25519
```

Do **not share the private key**.

---

# 4. Get Public Key

Display the public key:

```powershell
Get-Content $HOME\.ssh\render_ed25519.pub
```

Copy the full line:

```
ssh-ed25519 AAAA.... comment
```

Paste it into the service dashboard.

---

# 5. SSH Config File

Location:

```
C:\Users\<username>\.ssh\config
```

Example configuration:

```
Host github.com
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519

Host render
  HostName ssh.render.com
  User git
  IdentityFile ~/.ssh/render_ed25519

Host ssh.frankfurt.render.com
  StrictHostKeyChecking no
  UserKnownHostsFile /dev/null
```

Purpose:

| Setting               | Purpose                                |
| --------------------- | -------------------------------------- |
| Host                  | alias                                  |
| HostName              | real server                            |
| IdentityFile          | SSH key used                           |
| StrictHostKeyChecking | disable verification for dynamic hosts |
| UserKnownHostsFile    | avoid host rotation errors             |

---

# 6. Test GitHub SSH

Test authentication:

```powershell
ssh -T git@github.com
```

Expected response:

```
Hi USERNAME! You've successfully authenticated.
```

---

# 7. Use SSH with Git Repositories

Switch repo remote to SSH:

```
git remote set-url origin git@github.com:USER/repo.git
```

Verify:

```
git remote -v
```

Push normally:

```
git push origin main
```

---

# 8. Connect to Render Shell

Render dashboard provides command:

```
ssh srv-xxxxx@ssh.frankfurt.render.com
```

Run from PowerShell:

```
ssh srv-xxxxx@ssh.frankfurt.render.com
```

You enter the container:

```
render@srv-xxxxx:~/project/src$
```

Project path:

```
/opt/render/project/src
```

---

# 9. Inspect Files on Render

Example commands:

```
pwd
ls
cd /opt/render/project/src
```

---

# 10. Copy Files from Render to Local

Exit container first:

```
exit
```

Use `scp` from local machine:

```
scp srv-xxxxx@ssh.frankfurt.render.com:/opt/render/project/src/file.sql .
```

Example:

```
scp srv-xxxxx@ssh.frankfurt.render.com:/opt/render/project/src/fommes_backup.sql .
```

File will download to the current folder.

---

# 11. Alternative File Transfer (more reliable)

If `scp` fails:

```
ssh srv-xxxxx@ssh.frankfurt.render.com "cat /opt/render/project/src/file.sql" > file.sql
```

---

# 12. First-Time SSH Connection

You may see:

```
Are you sure you want to continue connecting (yes/no)?
```

Type:

```
yes
```

The server fingerprint will be stored in:

```
~/.ssh/known_hosts
```

---

# 13. Fix Host Key Errors

If SSH reports:

```
bad signature
```

Remove cached key:

```
ssh-keygen -R hostname
```

Example:

```
ssh-keygen -R ssh.frankfurt.render.com
```

Then reconnect.

---

# 14. Important Notes

### SSH Keys

Never share:

```
private_key
```

Only share:

```
public_key.pub
```

---

### Render Containers

Render shells connect to **temporary containers**.

Files may disappear after redeploy.

Use SSH mainly for:

* debugging
* inspecting environment
* copying temporary files

---

# 15. Minimal Workflow Summary

Typical workflow:

### start session

```
ssh-add $HOME\.ssh\id_ed25519
ssh-add $HOME\.ssh\render_ed25519
```

### push code

```
git push
```

### connect to container

```
ssh srv-xxxxx@ssh.frankfurt.render.com
```

### copy file

```
scp srv-xxxxx@ssh.frankfurt.render.com:/path/file .
```

---

# End of Document

---

If you'd like, I can also give you a **much cleaner “professional SSH layout” (10x better)** that large projects use when they have many keys (GitHub, servers, CI, staging, etc.). It prevents the **key sprawl problem** you originally wanted to solve.


this should be done later **much cleaner “professional SSH layout” (10x better)** as not a priority.D