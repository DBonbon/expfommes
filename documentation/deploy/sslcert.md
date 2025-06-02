# SSLCert.yml 

SSl was a bit complex to set up manually. 

so there are two chapter here:

- through a sslcert.yml
- manual set up

this script should be run after the deploy.yml

## challange:

- During the initial deployment (provision.yml), SSL settings are commented out to allow Nginx to start without requiring SSL certificates.

- When obtaining the SSL certificate, Certbot needs the ACME challenge to be served, requiring us to uncomment and reload Nginx for it to work.

- Once the certificate is obtained, we need to enable full SSL, un-commenting the ssl_certificate and ssl_certificate_key directives.


## Maneul set up
# **SSL Setup Guide for Linode with Auto-Renewal**

## **📌 Step 1: Install Certbot and Required Packages**

### **1.1: Update System Packages**
```bash
sudo apt update
```

### **1.2: Install Certbot and the NGINX Plugin**
```bash
sudo apt install certbot python3-certbot-nginx -y
```

### **1.3: Verify Installation**
```bash
certbot --version
```
✅ **Expected Output Example:**
```
certbot 2.x.x
```

---

## **📌 Step 2: Prepare NGINX for SSL**

### **2.1: Create ACME Challenge Directory**
Let’s Encrypt uses this directory to verify domain ownership.
```bash
sudo mkdir -p /var/www/letsencrypt/.well-known/acme-challenge/
sudo chown -R www-data:www-data /var/www/letsencrypt/
sudo chmod -R 755 /var/www/letsencrypt/
```

### **2.2: Add ACME Challenge Location to NGINX**

🔹 **Edit the NGINX configuration file:**
```bash
sudo nano /etc/nginx/sites-available/fommes.conf
```

🔹 **Add this block inside the `server { listen 80; }` block:**
```nginx
location ^~ /.well-known/acme-challenge/ {
    alias /var/www/letsencrypt/.well-known/acme-challenge/;
    allow all;
}
```

🔹 **Test NGINX configuration:**
```bash
sudo nginx -t
```
✅ **Expected Output:**
```
nginx: configuration file /etc/nginx/nginx.conf test is successful
```

🔹 **Reload NGINX:**
```bash
sudo systemctl reload nginx
```

🔹 **Test if NGINX serves the challenge correctly:**
```bash
echo "test123" | sudo tee /var/www/letsencrypt/.well-known/acme-challenge/testfile
curl -IL http://fommes.org/.well-known/acme-challenge/testfile
```
✅ **Expected Output (HTTP 200 OK):**
```
HTTP/1.1 200 OK
```

---

## **📌 Step 3: Obtain SSL Certificate**

Run Certbot to obtain the SSL certificate:
```bash
sudo certbot certonly --webroot -w /var/www/letsencrypt -d fommes.org -d www.fommes.org
```

✅ **Expected Output (Success Case):**
```
Successfully received certificate.
Certificate is saved at: /etc/letsencrypt/live/fommes.org/fullchain.pem
Key is saved at: /etc/letsencrypt/live/fommes.org/privkey.pem
```

🔹 **Verify that the certificate files exist:**
```bash
sudo ls -l /etc/letsencrypt/live/fommes.org/
```
✅ **Expected Files:**
```
cert.pem
chain.pem
fullchain.pem
privkey.pem
```

---

## **📌 Step 4: Update NGINX for HTTPS**

### **4.1: Modify `fommes.conf` for HTTPS**
🔹 **Edit NGINX configuration:**
```bash
sudo nano /etc/nginx/sites-available/fommes.conf
```

🔹 **Add the HTTPS `server {}` block:**
```nginx
server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name fommes.org www.fommes.org;

    ssl_certificate /etc/letsencrypt/live/fommes.org/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/fommes.org/privkey.pem;

    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_prefer_server_ciphers on;
    ssl_ciphers 'ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384';

    root /mnt/persist/www/fommes/current/src;

    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header Host $http_host;
    }
}
```

### **4.2: Redirect HTTP to HTTPS**
Modify the **HTTP (`listen 80;`) block** to **redirect all traffic to HTTPS**:
```nginx
server {
    listen 80;
    listen [::]:80;
    server_name fommes.org www.fommes.org;

    location ^~ /.well-known/acme-challenge/ {
        alias /var/www/letsencrypt/.well-known/acme-challenge/;
        allow all;
    }

    # Redirect all HTTP traffic to HTTPS
    return 301 https://$host$request_uri;
}
```

### **4.3: Test and Reload NGINX**
🔹 **Test NGINX configuration:**
```bash
sudo nginx -t
```
✅ **Expected Output:**
```
nginx: configuration file /etc/nginx/nginx.conf test is successful
```

🔹 **Reload NGINX:**
```bash
sudo systemctl reload nginx
```

🔹 **Test HTTPS connection:**
```bash
curl -IL https://fommes.org
```
✅ **Expected Output:**
```
HTTP/2 200
```

---

## **📌 Step 5: Enable Auto-Renewal**

### **5.1: Check if Certbot Auto-Renewal is Active**
```bash
sudo systemctl list-timers | grep certbot
```
✅ **If Certbot is active, you will see something like:**
```
Fri 2025-01-31 07:37:16 UTC      10h Thu 2025-01-30 17:21:27 UTC            - certbot.timer                  certbot.service
```

### **5.2: Test Manual Renewal**
```bash
sudo certbot renew --dry-run
```
✅ **Expected Output:**
```
Congratulations, all renewals succeeded.
```

### **5.3: Enable Certbot Systemd Timer (if not already enabled)**
```bash
sudo systemctl enable certbot.timer
sudo systemctl start certbot.timer
```

### **5.4: Alternative – Set Up a Cron Job**
```bash
sudo crontab -e
```
Add this line:
```
0 3 * * * certbot renew --quiet && systemctl reload nginx
```

---

## **📌 Final SSL Check**
Verify the certificate expiration date:
```bash
sudo openssl x509 -noout -dates -in /etc/letsencrypt/live/fommes.org/fullchain.pem
```
✅ **Expected Output Example:**
```
notBefore=Jan 30 21:16:00 2025 GMT
notAfter=Apr 30 21:16:00 2025 GMT
```

🚀 **SSL is fully installed, and automatic renewal is configured!**

