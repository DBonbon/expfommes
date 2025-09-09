"""
Minimal email system for testing
"""
print("Starting sender_minimal.py")

try:
    from config.settings import FROM_EMAIL, TEMPLATES_DIR
    print("✅ Config imported")
except Exception as e:
    print(f"❌ Config failed: {e}")

try:
    from database.models import db
    print("✅ Database imported")
except Exception as e:
    print(f"❌ Database failed: {e}")

from pathlib import Path
from typing import Dict

print("Defining EmailTemplateManager...")

class EmailTemplateManager:
    """Manages email templates"""
    
    def __init__(self):
        print("EmailTemplateManager.__init__ called")
        self.templates_dir = Path(TEMPLATES_DIR)
        self.templates_dir.mkdir(parents=True, exist_ok=True)
        print("EmailTemplateManager initialized successfully")
    
    def load_template(self, template_name: str, language: str = 'english') -> Dict[str, str]:
        """Load email template for specific language"""
        return {
            'html': f"<h1>Test template for {language}</h1>",
            'text': f"Test template for {language}",
            'subject': f'Test Subject - {language}'
        }

print("Defining EmailSender...")

class EmailSender:
    """Simple email sender"""
    
    def __init__(self):
        print("EmailSender.__init__ called")
        
    def send_email(self, to_email: str, subject: str, html_content: str) -> bool:
        print(f"Would send email to {to_email}")
        return True

print("Creating instances...")
template_manager = EmailTemplateManager()
email_sender = EmailSender()

print("✅ sender_minimal.py completed successfully")
