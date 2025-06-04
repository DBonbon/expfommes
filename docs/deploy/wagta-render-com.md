# Complete Django Deployment Guide for Render.com

## Overview
This guide walks you through deploying a Django/Wagtail application to Render.com from GitHub. This setup assumes you have a Django project with requirements files (not Poetry) and want to deploy with PostgreSQL.

## Prerequisites
- GitHub repository with Django project
- Render.com account
- Domain name (optional)

## Project Structure Expected
```
your-repo/
├── src/
│   ├── manage.py
│   ├── requirements/
│   │   ├── base.txt
│   │   ├── prod.txt
│   │   └── ...
│   ├── teki/ (or your project name)
│   │   ├── settings/
│   │   │   ├── base.py
│   │   │   └── prod.py
│   │   └── wsgi.py
│   └── (other Django apps)
└── (other files)
```

## Step 1: Create PostgreSQL Database

1. **Login to Render.com**
2. **Click "New +" → "PostgreSQL"**
3. **Configure Database:**
   - **Name:** `your-project-db` (e.g., `fommes-db`)
   - **Database Name:** `your_database_name` (e.g., `fommes_db`)
   - **User:** `your_database_user` (e.g., `fommes_user`)
   - **Region:** Choose closest to your users
   - **Plan:** Free (for testing) or paid
4. **Click "Create Database"**
5. **Save Database Credentials:**
   - Copy the External Database URL
   - Note down: Host, Port, Database Name, User, Password

## Step 2: Create Web Service

1. **Click "New +" → "Web Service"**
2. **Connect Repository:**
   - Choose "Connect a repository"
   - Select your GitHub repository
   - Click "Connect"

## Step 3: Configure Web Service

### Basic Configuration
- **Name:** `your-service-name` (e.g., `fommes-django`)
- **Language:** `Python`
- **Region:** Same as your database
- **Branch:** `main` (or your default branch)
- **Root Directory:** Leave blank

### Build & Start Commands

**Build Command:**
```bash
cd src && pip install -r requirements/prod.txt && python manage.py migrate && python manage.py collectstatic --noinput && python manage.py createcachetable cache_table && python manage.py createcachetable cache_table_rendition && python manage.py setup_postgis && python manage.py wagtail_change_site_domain --site_id=1 --new_site_domain=$RENDER_EXTERNAL_HOSTNAME && python manage.py set_locales && python manage.py create_superuser_if_none_exists --user=$DJANGO_SUPERUSER_USERNAME --password=$DJANGO_SUPERUSER_PASSWORD && python manage.py wagtail_replace_default_site_root_page
```

**Start Command:**
```bash
cd src && gunicorn --bind 0.0.0.0:$PORT teki.wsgi:application
```

> **Note:** Replace `teki` with your actual Django project name in the start command.

## Step 4: Environment Variables

Add these environment variables in the "Environment" section:

### Required Variables
```
SECRET_KEY=your-super-secret-django-key-50-chars-long-and-random
DJANGO_SETTINGS_MODULE=teki.settings.prod
ALLOWED_HOSTS=your-service-name.onrender.com,localhost,127.0.0.1
```

### Database Configuration
```
DATABASE_NAME=your_database_name
DATABASE_USER=your_database_user
DATABASE_PASSWORD=your_database_password
DATABASE_HOST=your_database_host
DATABASE_PORT=5432
DATABASE_CONN_MAX_AGE=60
```

> **Get these values from your PostgreSQL service created in Step 1**

### File Storage
```
MEDIA_PATH=/opt/render/project/src/media
STATIC_PATH=/opt/render/project/src/staticfiles
```

### Frontend & CORS (if applicable)
```
FRONTEND_URL=https://your-frontend-domain.com
CORS_ALLOWED_ORIGINS=https://your-frontend-domain.com,http://localhost:3000
CSRF_TRUSTED_ORIGINS=https://your-service-name.onrender.com,https://your-frontend-domain.com
```

### Security Settings
```
CSRF_COOKIE_SAMESITE=None
CSRF_COOKIE_HTTPONLY=false
SESSION_COOKIE_SAMESITE=None
```

### Email Configuration
```
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.example.com
EMAIL_PORT=587
EMAIL_USE_TLS=true
EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
DEFAULT_FROM_EMAIL=noreply@yourdomain.com
```

### Superuser (for automated creation)
```
DJANGO_SUPERUSER_USERNAME=admin
DJANGO_SUPERUSER_EMAIL=admin@yourdomain.com
DJANGO_SUPERUSER_PASSWORD=YourSecureAdminPassword123
```

### Monitoring (optional)
```
SENTRY_DSN=
SENTRY_ENVIRONMENT=prod
```

## Step 5: Deploy

1. **Review all settings**
2. **Click "Create Web Service"**
3. **Monitor deployment logs** for any errors
4. **Wait for "Your service is live 🎉" message**

## Step 6: Verify Deployment

### Check Service Status
1. **Visit your service URL:** `https://your-service-name.onrender.com`
2. **Check admin access:** `https://your-service-name.onrender.com/wt/admin/`
3. **Login with superuser credentials** created during deployment

### Test Key Features
- [ ] Homepage loads without errors
- [ ] Admin panel accessible
- [ ] Static files loading correctly
- [ ] Database connections working
- [ ] CORS working (if frontend connected)

## Step 7: Post-Deployment Configuration

### Custom Domain (Optional)
1. **Go to service settings**
2. **Add custom domain**
3. **Update DNS records** as instructed
4. **Update environment variables:**
   ```
   ALLOWED_HOSTS=your-custom-domain.com,your-service-name.onrender.com
   CSRF_TRUSTED_ORIGINS=https://your-custom-domain.com,https://your-service-name.onrender.com
   ```

### SSL Certificate
- Render automatically provides SSL certificates
- Custom domains get Let's Encrypt certificates

## Common Issues & Solutions

### 1. "Bad Request" (400 Error)
**Cause:** ALLOWED_HOSTS misconfiguration  
**Solution:** Update ALLOWED_HOSTS to include your actual Render domain

### 2. "Not Found" (404 Error)
**Cause:** URL configuration issues  
**Solution:** Check your Django URL patterns and try different admin URLs

### 3. "Module not found" Errors
**Cause:** Missing dependencies  
**Solution:** Ensure all dependencies are in requirements/prod.txt

### 4. Database Connection Errors
**Cause:** Incorrect database credentials  
**Solution:** Verify all DATABASE_* environment variables

### 5. Static Files Not Loading
**Cause:** STATIC_PATH or collectstatic issues  
**Solution:** Check STATIC_PATH and ensure collectstatic runs in build command

## Debugging Commands

### Access Service Shell
1. **Go to Render dashboard**
2. **Select your service**
3. **Click "Shell" tab**
4. **Run debugging commands:**

```bash
# Check if manage.py is accessible
cd src && ls -la

# Test Django setup
python manage.py check

# Check database connection
python manage.py dbshell

# List all URLs
python manage.py show_urls

# Create superuser manually (if build failed)
python manage.py createsuperuser

# Check logs
tail -f /var/log/render.log
```

## Security Checklist

- [ ] Strong SECRET_KEY generated
- [ ] Database credentials secure
- [ ] ALLOWED_HOSTS properly configured
- [ ] CSRF settings configured for production
- [ ] Admin password is strong
- [ ] Environment variables don't contain sensitive data in repository

## Maintenance

### Updates & Redeployment
1. **Push changes to GitHub**
2. **Render auto-deploys** from connected branch
3. **Monitor deployment logs**
4. **Test functionality after deployment**

### Scaling
- **Upgrade Render plan** for more resources
- **Add environment-specific settings** as needed
- **Monitor performance** and adjust accordingly

## Next Steps

1. **Set up monitoring** (Sentry, logs)
2. **Configure email service** (SendGrid, Mailgun)
3. **Set up CI/CD pipeline** with GitHub Actions
4. **Add health checks** and monitoring
5. **Configure backup strategy** for database

## Useful Links

- [Render.com Documentation](https://render.com/docs)
- [Django Deployment Checklist](https://docs.djangoproject.com/en/stable/howto/deployment/checklist/)
- [Wagtail Deployment Guide](https://docs.wagtail.org/en/stable/advanced_topics/deploying.html)

---

**Note:** Replace all placeholder values (your-service-name, your-domain.com, etc.) with your actual values before deployment.