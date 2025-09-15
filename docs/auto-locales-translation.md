# Wagtail Auto-Translation Implementation Guide

### This isn't a summary but rather in depth explenation of the auto-translation command. 

## Overview
This guide documents the implementation of automated translation for Wagtail CMS using Wagtail Localize and Google Translate API. The solution automatically translates newly published English pages to other locales while preserving manual translation edits.

## Wagtail Localize Translation States

### 1. Alias Pages (Initial State)
- **What**: Mirror pages that display content from the source locale
- **Behavior**: Show English content but appear in French/Hebrew sections
- **Editing**: Cannot be edited directly - changes sync from source
- **Admin Message**: "This page hasn't been translated yet. It is mirroring the English page."

### 2. Translatable Pages (After Translation Request)
- **What**: Independent pages with their own translatable content
- **Behavior**: Display locale-specific content
- **Editing**: Can be edited independently without affecting source
- **Admin Interface**: Shows translation fields with source/target text boxes

### 3. Published Translations
- **What**: Live, translated pages visible to users
- **Behavior**: Fully functional pages in target locale
- **SEO**: Proper URLs with locale prefixes (e.g., `/fr/page-name`)

## Implementation Phases

### Phase 1: Setup and Testing
1. **Environment Preparation**
   - Install required packages: `googletrans==4.0.0rc1`
   - Configure Wagtail Localize with desired locales (en, fr, he)
   - Verify locale sync is working correctly

2. **Command Development**
   - Created `practical_auto_translate` management command
   - Implemented alias-to-translatable conversion
   - Added Google Translate integration with fallback
   - Configured field exclusions (icons, URLs, slugs)

3. **Testing**
   - Tested with mock data and real content
   - Verified alias conversion workflow
   - Confirmed translation quality and field handling

### Phase 2: Production Deployment

#### Initial Bulk Translation
```bash
# Translate all existing pages (one-time setup)
python manage.py practical_auto_translate --days-back 365 --target-locales fr

# For older sites, increase days as needed
python manage.py practical_auto_translate --days-back 3000 --target-locales fr
```

#### Daily Automated Translation
```bash
# Set up cron job for new pages (add to crontab)
crontab -e

# Add this line to run daily at 2 AM
0 2 * * * cd /path/to/your/project && python manage.py practical_auto_translate --days-back 1 --target-locales fr
```

## Command Usage

### Basic Commands
```bash
# Translate new pages from last day (production default)
python manage.py practical_auto_translate --target-locales fr

# Translate pages from specific time period
python manage.py practical_auto_translate --days-back 7 --target-locales fr

# Dry run to preview changes without executing
python manage.py practical_auto_translate --dry-run --days-back 30 --target-locales fr

# Use mock translator for testing
python manage.py practical_auto_translate --use-mock --target-locales fr
```

### Multiple Locales
```bash
# Translate to multiple languages
python manage.py practical_auto_translate --target-locales fr he
```

## Key Features

### Automatic Alias Conversion
- Detects when target pages are aliases
- Automatically converts them to translatable pages
- Creates necessary translation records and sources

### Smart Field Handling
- **Translated**: Text content, headings, descriptions
- **Preserved**: URLs, slugs, icon names, images, videos
- **Context-Aware**: Handles StreamField blocks appropriately

### Safe Operation
- Only processes newly published pages (`live=True`, recent `first_published_at`)
- Preserves existing translations (won't overwrite manual edits)
- Skips already-translated content
- Graceful error handling with detailed logging

### Google Translate Integration
- Real-time translation using Google Translate API
- Automatic rate limiting and error handling
- Fallback to mock translations if API fails

## Workflow Process

1. **Content Creation**: Editor creates English page with content
2. **Publishing**: Editor publishes the English page
3. **Detection**: Cron job detects newly published English page
4. **Conversion**: Script converts French alias to translatable page
5. **Translation**: Content gets translated using Google Translate
6. **Publishing**: Translated French page is automatically published
7. **Manual Refinement**: Editors can manually edit French translations if needed

## Production Monitoring

### Check Translation Status
```bash
# View current translation state
python manage.py shell
```

```python
from wagtail.models import Page, Locale

# Check French pages
fr_pages = Page.objects.filter(locale__language_code='fr')
alias_count = fr_pages.filter(alias_of__isnull=False).count()
translated_count = fr_pages.count() - alias_count

print(f"French pages: {fr_pages.count()}")
print(f"Aliases: {alias_count}")
print(f"Translated: {translated_count}")
```

### Troubleshooting

**Issue**: "No translation record found"
- **Cause**: Page needs translation setup
- **Solution**: Run command, it will auto-convert aliases

**Issue**: Mock translations instead of Google Translate
- **Cause**: Google Translate API not available or failing
- **Solution**: Check `googletrans` installation and API connectivity

**Issue**: Existing translations overwritten
- **Cause**: Should not happen - script preserves existing translations
- **Solution**: Check logs for errors in import process

## Best Practices

1. **Initial Setup**: Run bulk translation during low-traffic hours
2. **Monitoring**: Review translation quality periodically
3. **Manual Editing**: Edit translations after auto-translation as needed
4. **Backup**: Ensure database backups before bulk operations
5. **Rate Limits**: Monitor Google Translate API usage and costs

## Configuration Notes

- **Default source locale**: English (`en`)
- **Target locales**: Configurable (currently `fr`, optionally `he`)
- **Processing window**: Last 1 day for cron, configurable for bulk
- **Translation tool**: Google Translate API with mock fallback
- **Scheduling**: Daily at 2 AM via cron job

This implementation provides a robust, production-ready solution for automated multilingual content management in Wagtail CMS.