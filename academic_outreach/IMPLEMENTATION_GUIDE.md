# Fommes Academic Outreach System - Implementation Guide

## 🚀 Quick Start

This system has been designed to integrate seamlessly with your existing Fommes Django project. Follow these steps to get started:

### 1. Install Dependencies

```bash
cd /path/to/fommes/academic_outreach
pip install -r requirements.txt
```

### 2. Django Integration

Add to your `src/teki/settings/base.py`:

```python
INSTALLED_APPS = [
    # ... your existing apps
    'academic_outreach',
]

# Academic Outreach Settings
ACADEMIC_OUTREACH = {
    'DAILY_EMAIL_LIMIT': 50,
    'FOLLOW_UP_DELAY_DAYS': 7,
    'MIN_RELEVANCE_SCORE': 0.3,
}
```

### 3. Database Setup

```bash
cd /path/to/fommes/src
python manage.py makemigrations academic_outreach
python manage.py migrate
```

### 4. Initial Setup and Testing

```bash
cd /path/to/fommes/academic_outreach
python setup.py --full-setup
python test_system.py --quick
```

### 5. Test Run Discovery

```bash
python scripts/discover_researchers.py --test-mode --max-per-language 5
```

### 6. Test Email System

```bash
python scripts/daily_outreach.py --dry-run --test-mode
```

---

## 📊 System Architecture

### Core Components

1. **Research Discovery Engine**
   - Google Scholar scraping
   - Contact information extraction
   - Multi-language support

2. **Personalization Engine**
   - Automated paper analysis
   - Research compliment generation
   - Relevance scoring

3. **Email System**
   - Django email integration
   - Tracking and analytics
   - Template management

4. **Campaign Management**
   - Automated scheduling
   - Follow-up sequences
   - Performance monitoring

---

## 🎯 Usage Workflows

### Daily Operation (Automated)

```bash
# Set up cron job (runs daily at 9 AM)
0 9 * * * cd /path/to/fommes && python academic_outreach/scripts/daily_outreach.py

# Weekly analytics (Mondays at 8 AM)  
0 8 * * 1 cd /path/to/fommes && python academic_outreach/scripts/weekly_report.py
```

### Manual Operations

#### Discover New Researchers
```bash
# All languages, production limits
python scripts/discover_researchers.py

# Specific languages
python scripts/discover_researchers.py --languages english french german

# Test mode (limited results)
python scripts/discover_researchers.py --test-mode
```

#### Send Outreach Emails
```bash
# Dry run (test without sending)
python scripts/daily_outreach.py --dry-run

# Test mode (limited volume)
python scripts/daily_outreach.py --test-mode

# Force run (ignore daily limits)
python scripts/daily_outreach.py --force
```

#### Update Contact Information
```bash
python scripts/discover_researchers.py --update-existing
```

---

## 🛠 Configuration

### Environment Variables

Add to your `.env` file:

```bash
# Email Configuration (already configured)
EMAIL_HOST_PASSWORD=your_email_password

# Optional: Enhanced Services
OPENAI_API_KEY=your_openai_key  # For advanced personalization
SENDGRID_API_KEY=your_sendgrid_key  # Alternative email service

# Search Configuration
GOOGLE_SCHOLAR_API_KEY=your_key  # If available
```

### Customization Settings

Edit `academic_outreach/config/settings.py` to customize:

- Daily email limits
- Follow-up timing
- Relevance thresholds
- Search keywords
- Email templates

---

## 📧 Email Templates

Templates are located in `academic_outreach/email_system/templates/`:

- `initial_outreach.html` - First contact email
- `follow_up_1.html` - First follow-up email
- `follow_up_2.html` - Second follow-up email (if needed)

### Customizing Templates

Email templates use Django template syntax with these variables:

```django
{{ researcher_name }}
{{ research_compliment }}
{{ specific_paper_mention }}
{{ connection_note }}
{{ expertise_match }}
{{ institution }}
{{ sender_name }}
{{ tracking_id }}
```

---

## 📈 Monitoring and Analytics

### Django Admin Integration

Access researcher data and campaigns via Django admin:

```python
# In your admin.py
from academic_outreach.database.models import *

@admin.register(Researcher)
class ResearcherAdmin(admin.ModelAdmin):
    list_display = ['name', 'institution', 'language', 'contact_status', 'relevance_score']
    list_filter = ['language', 'contact_status', 'expertise_area']
    search_fields = ['name', 'institution', 'email']
```

### Key Metrics to Monitor

1. **Discovery Metrics**
   - New researchers found per day
   - Contact information success rate
   - Relevance score distribution

2. **Outreach Metrics**
   - Email delivery rates
   - Open and click rates
   - Response rates by language/expertise

3. **Conversion Metrics**
   - Platform signups
   - Article submissions
   - Long-term engagement

---

## 🎯 Target Metrics

Based on your original plan:

- **Discovery Rate**: 50+ new researchers/day
- **Email Deliverability**: >95% inbox placement
- **Response Rate**: 10-15%
- **Platform Signups**: 5-10% of responses
- **Article Contributions**: 2-3% of contacts

---

## 🔧 Troubleshooting

### Common Issues

#### 1. No researchers found
```bash
# Check search configuration
python test_system.py --test scraper

# Try different keywords
python scripts/discover_researchers.py --languages english --max-per-language 10
```

#### 2. Email not sending
```bash
# Test email configuration
python test_system.py --test email

# Check Django email settings
python manage.py shell
>>> from django.core.mail import send_mail
>>> send_mail('Test', 'Test message', 'contact@fommes.org', ['your@email.com'])
```

#### 3. Database errors
```bash
# Run migrations
python manage.py makemigrations academic_outreach
python manage.py migrate

# Test database connectivity
python test_system.py --test database
```

#### 4. Rate limiting issues
- Increase delays in `config/settings.py`
- Use proxy rotation (configure in SEARCH_CONFIG)
- Reduce daily limits temporarily

---

## 🚦 Production Deployment

### 1. Security Checklist

- [ ] Set strong database passwords
- [ ] Use environment variables for API keys
- [ ] Enable HTTPS for all tracking links
- [ ] Implement rate limiting
- [ ] Set up monitoring and alerting

### 2. Performance Optimization

- [ ] Use Redis for caching
- [ ] Implement proxy rotation for scraping
- [ ] Set up email queue management
- [ ] Monitor memory usage during large batches

### 3. Legal Compliance

- [ ] GDPR compliance (unsubscribe links implemented)
- [ ] CAN-SPAM compliance (sender identification)
- [ ] University email policies review
- [ ] Data retention policy implementation

### 4. Backup and Recovery

- [ ] Database backup automation
- [ ] Email template versioning
- [ ] Configuration backup
- [ ] Contact data export capability

---

## 📞 Support and Maintenance

### Regular Tasks

**Daily:**
- Monitor email delivery rates
- Check for bounced emails
- Review new responses

**Weekly:**
- Analyze campaign performance
- Update researcher contact status
- Clean up bounced email addresses

**Monthly:**
- Review and update email templates
- Analyze conversion metrics
- Update search keywords if needed
- Export analytics reports

### Getting Help

1. **Check logs**: `academic_outreach/logs/outreach.log`
2. **Run diagnostics**: `python test_system.py`
3. **Review Django admin**: Check campaign and researcher data
4. **Monitor email provider**: Check for delivery issues

---

## 🎯 Success Metrics Dashboard

Create a simple dashboard to monitor:

```python
# Add to your Django views
def outreach_dashboard(request):
    context = {
        'total_researchers': Researcher.objects.count(),
        'contacted_this_week': Researcher.objects.filter(
            last_contacted__gte=timezone.now() - timedelta(days=7)
        ).count(),
        'response_rate': calculate_response_rate(),
        'pending_followups': get_pending_followups().count(),
    }
    return render(request, 'outreach_dashboard.html', context)
```

---

## 🚀 Scaling Considerations

As your outreach grows:

1. **Database Performance**
   - Add indexes for frequently queried fields
   - Consider database partitioning for large datasets
   - Implement archiving for old campaign data

2. **Email Volume**
   - Use professional email service (SendGrid, Mailgun)
   - Implement email queue management
   - Set up dedicated IP addresses

3. **Processing Power**
   - Use Celery for background tasks
   - Implement distributed scraping
   - Cache frequently accessed data

4. **Monitoring**
   - Set up comprehensive logging
   - Implement health checks
   - Use monitoring tools (Sentry, New Relic)

---

## 📝 Conclusion

This Academic Outreach System provides a complete pipeline for:

1. **Discovering** researchers across 5 languages
2. **Analyzing** their work for relevance to Fommes
3. **Personalizing** outreach messages
4. **Automating** email campaigns
5. **Tracking** results and optimizing performance

The system is designed to integrate seamlessly with your existing Fommes platform while maintaining high standards for email deliverability and academic professionalism.

**Next Steps:**
1. Complete the setup process
2. Run initial tests
3. Start with a small batch of researchers
4. Monitor and optimize based on results
5. Scale up to full production volumes

Good luck with your academic outreach campaign! 🎓✨
