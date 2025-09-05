# Fommes Academic Outreach System

## Overview
Automated system to identify and contact academics working on inclusive/gender-free language research across multiple languages (English, French, Hebrew, German, Spanish).

## System Architecture

```
academic_outreach/
├── config/
│   ├── settings.py              # Configuration and API keys
│   └── email_templates/         # HTML email templates
├── research_discovery/
│   ├── scholar_scraper.py       # Google Scholar search
│   ├── profile_extractor.py     # Extract researcher profiles
│   ├── paper_analyzer.py        # Analyze paper relevance
│   └── contact_finder.py        # Find email addresses
├── email_system/
│   ├── sender.py               # Email sending functions
│   ├── tracker.py              # Open/click tracking
│   └── templates/              # Email templates
├── personalization/
│   ├── paper_analyzer.py       # Extract paper themes
│   ├── relevance_scorer.py     # Score relevance to Fommes
│   ├── note_generator.py       # Generate personal notes
│   └── template_filler.py      # Fill email templates
├── campaign_manager/
│   ├── scheduler.py            # Schedule email sends
│   ├── tracker.py              # Track responses
│   ├── followup.py             # Automated follow-ups
│   └── analytics.py            # Campaign performance
├── database/
│   ├── models.py               # Database models
│   └── migrations/             # Database migrations
└── scripts/
    ├── daily_outreach.py       # Daily automation script
    └── weekly_report.py        # Analytics reporting
```

## Phase Implementation

### Phase 1: Email Infrastructure ✓ (Leveraging existing Django email)
- Using existing fommes.org email configuration
- SendGrid/SMTP already configured
- Will extend with tracking and templates

### Phase 2: Researcher Discovery Engine (Current)
- Multi-language keyword search
- Google Scholar + university directory scraping
- Contact extraction and validation

### Phase 3: Personalization Engine
- Automated research note generation
- Specific paper analysis
- Connection to Fommes mission

### Phase 4: Campaign Orchestration
- Automated daily outreach
- Follow-up sequences
- Analytics and optimization

## Languages and Keywords

### Search Terms by Language
- **English**: gender-neutral language, inclusive language, pronoun innovation
- **French**: langage inclusif, écriture inclusive, genre grammatical  
- **German**: geschlechtergerechte Sprache, Genderlinguistik
- **Spanish**: lenguaje inclusivo, lenguaje no sexista
- **Hebrew**: שפה כוללנית, שפה נטולת מגדר

## Getting Started

1. Install dependencies: `pip install -r requirements.txt`
2. Set up environment variables in `config/settings.py`
3. Run database migrations: `python manage.py migrate`
4. Start researcher discovery: `python scripts/discover_researchers.py`
5. Launch daily automation: Set up cron job for `scripts/daily_outreach.py`

## Success Metrics
- **Discovery Rate**: 50+ new researchers/day
- **Email Deliverability**: >95% inbox placement
- **Response Rate**: Target 10-15%
- **Platform Signups**: 5-10% of responses
