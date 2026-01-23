"""
Configuration management for academic outreach system
"""
import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
load_dotenv()

# Base paths
BASE_DIR = Path(__file__).parent.parent
DATABASE_DIR = BASE_DIR / 'database'
TEMPLATES_DIR = BASE_DIR / 'templates'

# Ensure directories exist
DATABASE_DIR.mkdir(exist_ok=True)
TEMPLATES_DIR.mkdir(exist_ok=True)

# Email Configuration - Production Fommes.org SMTP
EMAIL_HOST = os.getenv('EMAIL_HOST', 'mail.privateemail.com')
EMAIL_PORT = int(os.getenv('EMAIL_PORT', '587'))
EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER', 'contact@fommes.org')
EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD', '')  # Set in .env file
EMAIL_USE_TLS = os.getenv('EMAIL_USE_TLS', 'True').lower() == 'true'
FROM_EMAIL = os.getenv('FROM_EMAIL', 'contact@fommes.org')
FROM_NAME = os.getenv('FROM_NAME', 'Fommes Research Team')

# Testing mode - set to False when ready for production
EMAIL_TESTING_MODE = os.getenv('EMAIL_TESTING_MODE', 'True').lower() == 'true'

# Database Configuration
DATABASE_PATH = os.getenv('DATABASE_PATH', str(DATABASE_DIR / 'researchers.db'))

# Rate limiting settings
MAX_EMAILS_PER_DAY = int(os.getenv('MAX_EMAILS_PER_DAY', '50'))
MAX_EMAILS_PER_HOUR = int(os.getenv('MAX_EMAILS_PER_HOUR', '10'))
MAX_RESEARCHERS_PER_RUN = int(os.getenv('MAX_RESEARCHERS_PER_RUN', '20'))

# Search settings
DELAY_BETWEEN_REQUESTS = float(os.getenv('DELAY_BETWEEN_REQUESTS', '2'))
USE_PROXIES = os.getenv('USE_PROXIES', 'false').lower() == 'true'

# Optional APIs
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
GOOGLE_CSE_ID = os.getenv('GOOGLE_CSE_ID')

# Search keywords by language
SEARCH_KEYWORDS = {
    'english': [
        'gender-neutral language',
        'inclusive language', 
        'pronoun innovation',
        'gender-free language',
        'linguistic inclusivity',
        'non-binary pronouns',
        'gender linguistics'
    ],
    'french': [
        'langage inclusif',
        'écriture inclusive',
        'genre grammatical',
        'langage non-sexiste',
        'pronoms inclusifs',
        'linguistique du genre'
    ],
    'german': [
        'geschlechtergerechte Sprache',
        'Genderlinguistik',
        'gendergerechte Sprache',
        'Sprachgerechtigkeit',
        'inklusive Sprache'
    ],
    'spanish': [
        'lenguaje inclusivo',
        'lenguaje no sexista',
        'lingüística de género',
        'pronombres inclusivos',
        'lenguaje neutro'
    ],
    'hebrew': [
        'שפה כוללנית',
        'שפה נטולת מגדר',
        'בלשנות מגדרית',
        'שפה מגדרית'
    ]
}

# Email template subjects
EMAIL_SUBJECTS = {
    'english': 'Academic Collaboration Opportunity - Fommes.org',
    'french': 'Opportunité de collaboration académique - Fommes.org',
    'german': 'Akademische Zusammenarbeit - Fommes.org',
    'spanish': 'Oportunidad de colaboración académica - Fommes.org',
    'hebrew': 'הזדמנות לשיתוף פעולה אקדמי - Fommes.org'
}

def validate_config():
    """Validate that essential configuration is present"""
    issues = []
    
    if not EMAIL_HOST_PASSWORD:
        issues.append("EMAIL_HOST_PASSWORD not configured in .env file")
    
    if not FROM_EMAIL:
        issues.append("FROM_EMAIL not configured")
    
    return issues

if __name__ == "__main__":
    issues = validate_config()
    if issues:
        print("Configuration issues found:")
        for issue in issues:
            print(f"- {issue}")
    else:
        print("Configuration validated successfully!")
