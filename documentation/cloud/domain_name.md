1. Update the Domain's DNS Records on Namecheap

**Login to Namecheap:**
Go to Namecheap Login and log in to your account.

**Access Domain List:**
    Navigate to the "Domain List" tab from your dashboard.
    Click "Manage" next to fommes.org.

**Set DNS to Namecheap BasicDNS:**
    Under the "Nameservers" section, make sure "Namecheap BasicDNS" is selected. This allows you to manage DNS settings directly in Namecheap.

**Add DNS Records:**
    Scroll down to the "Advanced DNS" or "DNS Settings" section.
    
Add the following A Record:

        Type: A Record
        Host: @
        Value: <Your Linode IP> (e.g., 172.233.245.187)
        TTL: Automatic
    
Add another A Record for the www subdomain:

        Type: A Record
        Host: www
        Value: <Your Linode IP>
        TTL: Automatic

**Save Changes:**
    Save the DNS records. It might take a few minutes (up to 24 hours) to propagate globally.


2. Verify the Domain Resolution

Check DNS Propagation: Use an online tool like DNS Checker to ensure fommes.org points to your Linode IP.

Access Your Website: Open a browser and visit http://fommes.org. If you've configured SSL (e.g., with Let's Encrypt), ensure https://fommes.org works as well.

3. Verify Connection to Your Server via Domain:

SSH into your server using the domain name to ensure it's resolving correctly:

ssh deploy@fommes.org -i /path/to/your/private_key

If it works, your DNS resolution is functional.
