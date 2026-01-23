# Render.com Cron Job Setup

This document explains how to set up scheduled tasks using Render.com's Cron Job service for the fommes project, including database backup and automated translation.

## Available Cron Jobs

### 1. Database Backup (Existing)
- Backs up the production database on a schedule
- Uses `scripts/backup_render_db.sh`

### 2. Automated Translation (New)
- Automatically translates newly published Wagtail pages
- Supports multiple languages: French, Hebrew, German, Japanese
- Uses `scripts/auto_translate.sh`

## Directory Structure
```
requirements/
├── prod.txt                    # Python dependencies for production
scripts/
├── backup_render_db.sh         # Database backup script
├── auto_translate.sh           # Translation automation script (Linux/macOS)
└── auto_translate.ps1          # Translation automation script (Windows)
src/teki/management/commands/
└── auto_translate_pages.py     # Django management command for translation
logs/                           # Generated log files
```

## Database Backup Cron Job

### Configuration
- **Root Directory**: `./`
- **Build Command**: `pip install -r requirements/prod.txt`
- **Start Command**: `bash scripts/backup_render_db.sh`
- **Schedule**: `0 3 * * *` (daily at 3:00 AM)
- **Environment Variables**: Database credentials (DATABASE_HOST, DATABASE_NAME, etc.)

## Automated Translation Cron Job

### Configuration
- **Root Directory**: `./`
- **Build Command**: `cd src && pip install -r requirements/prod.txt`
- **Start Command**: `bash scripts/auto_translate.sh`
- **Schedule**: `0 2 * * *` (daily at 2:00 AM)

### Environment Variables for Translation
Add these in your Render dashboard:

#### Required for Production
```bash
# Database connection (inherited from main service)
DATABASE_HOST=your-db-host
DATABASE_NAME=your-db-name
DATABASE_USER=your-db-user
DATABASE_PASSWORD=your-db-password
DATABASE_PORT=5432

# Django settings
SECRET_KEY=your-secret-key
DJANGO_SETTINGS_MODULE=teki.settings.prod
ALLOWED_HOSTS=your-domain.com
```

#### Translation Configuration (Optional)
```bash
# Translation settings with defaults
AUTO_TRANSLATE_TARGET_LANG=fr,he,de,jp    # Comma-separated languages
AUTO_TRANSLATE_SOURCE_LANG=en             # Source language (default: en)
AUTO_TRANSLATE_BACKEND=googletrans         # Backend: local, googletrans
AUTO_TRANSLATE_DAYS_BACK=1                # Days to look back (default: 1)
AUTO_TRANSLATE_DELAY=1.0                  # Delay between API calls (default: 1.0)
AUTO_TRANSLATE_PAGE_TYPES="ArticlePage HomePage AboutPage"  # Page types to translate
```

## Translation Backends

### 1. Local Testing Backend (Budget-Friendly)
- **Backend**: `local`
- **Cost**: Free
- **Quality**: Mock translations for testing
- **Usage**: Perfect for local development and testing the workflow

### 2. Google Translate Backend
- **Backend**: `googletrans`
- **Cost**: Free tier available (with limits)
- **Quality**: Good for basic content
- **Setup**: 
  ```bash
  pip install googletrans==4.0.0rc1
  ```

### 3. Future Backends (Extensible)
- **Claude API**: High-quality translations (when budget allows)
- **DeepL API**: Professional translation quality
- **Azure Translator**: Enterprise-grade translations

## Local Development & Testing

### Windows (PowerShell)
```powershell
# Test with dry run
.\scripts\auto_translate.ps1 -DryRun

# Test specific language
.\scripts\auto_translate.ps1 -TargetLang "fr" -Backend "local"

# Test with Google Translate
.\scripts\auto_translate.ps1 -TargetLang "fr" -Backend "googletrans"
```

### Linux/macOS
```bash
# Make script executable
chmod +x scripts/auto_translate.sh

# Test with dry run
AUTO_TRANSLATE_BACKEND=local scripts/auto_translate.sh

# Test specific language
AUTO_TRANSLATE_TARGET_LANG=fr AUTO_TRANSLATE_BACKEND=local scripts/auto_translate.sh
```

### Django Management Command
```bash
# Basic usage
python manage.py auto_translate_pages --help

# Dry run to see what would be translated
python manage.py auto_translate_pages --dry-run --target-lang=fr

# Translate with local backend (testing)
python manage.py auto_translate_pages --backend=local --target-lang=fr

# Translate with Google Translate
python manage.py auto_translate_pages --backend=googletrans --target-lang=fr --delay=2.0

# Translate multiple page types
python manage.py auto_translate_pages --page-types ArticlePage HomePage --target-lang=fr

# Look back 7 days for pages to translate
python manage.py auto_translate_pages --days-back=7 --target-lang=fr
```

## Production Deployment Steps

### 1. Add Translation Dependencies
Ensure `requirements/prod.txt` includes:
```
googletrans==4.0.0rc1  # For Google Translate backend
```

### 2. Create Render Cron Job
1. Go to Render Dashboard
2. Create new Cron Job
3. Connect your repository
4. Configure as described above
5. Add environment variables

### 3. Monitor and Test
- Check cron job logs in Render dashboard
- Verify translations are created in Wagtail admin
- Monitor API usage if using paid translation services

## Monitoring & Logging

### Log Files
- Logs are stored in `logs/` directory
- Format: `auto_translate_YYYYMMDD_HHMMSS.log`
- Include timestamps and detailed operation information

### Troubleshooting

#### Common Issues
1. **Translation API limits exceeded**
   - Increase delay between requests
   - Switch to local backend for testing

2. **Missing target locale**
   - Ensure locale exists in Wagtail admin
   - Run `python manage.py set_locales` to create missing locales

3. **Permission errors**
   - Verify cron job has access to database
   - Check environment variables are set correctly

4. **Script not executable**
   ```bash
   chmod +x scripts/auto_translate.sh
   ```

#### Debug Commands
```bash
# Check available locales
python manage.py shell -c "from wagtail.models import Locale; print(list(Locale.objects.values_list('language_code', flat=True)))"

# Check recent pages
python manage.py shell -c "from main.pages import ArticlePage; from django.utils import timezone; from datetime import timedelta; print(ArticlePage.objects.filter(last_published_at__gte=timezone.now() - timedelta(days=1)).count())"
```

## Cost Considerations

### Development Phase (Free)
- Use `local` backend for testing workflow
- Verify page detection and field extraction
- Test cron job scheduling

### Production Phase (Budget-Friendly)
- Start with Google Translate free tier
- Monitor usage and costs
- Upgrade to premium services when budget allows

### Translation Quality Upgrade Path
1. **Phase 1**: Local testing → Workflow validation
2. **Phase 2**: Google Translate → Basic production translations
3. **Phase 3**: Claude/DeepL API → High-quality translations

## Security Notes

- Store API keys securely in Render environment variables
- Never commit translation API credentials to repository
- Use separate API keys for development and production
- Monitor API usage to prevent unexpected charges

## How It Works
- On each scheduled run, Render clones your repo, installs dependencies from `requirements/prod.txt`, and runs the backup script.
- The script connects to your production database and saves a backup file.

## Troubleshooting
- Check the cron job logs in the Render dashboard for errors or output.
- Make sure the script is executable and all environment variables are set.
- Adjust paths if your repo structure changes.

## Notes
- The cron job service is independent from your main web service but uses the same codebase.
- You do not need to create a new requirements file or move your script.
- You can delete or edit the cron job from the Render dashboard at any time.

---

_Last updated: 2025-09-09_
