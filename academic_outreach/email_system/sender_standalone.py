"""
Email system for academic outreach using SendGrid
"""
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from pathlib import Path
import json

try:
    import sendgrid
    from sendgrid.helpers.mail import Mail, Email, To, Content
    SENDGRID_AVAILABLE = True
except ImportError:
    SENDGRID_AVAILABLE = False
    logging.warning("SendGrid not available, using SMTP fallback")

from config.settings import (
    SENDGRID_API_KEY, FROM_EMAIL, FROM_NAME, 
    EMAIL_SUBJECTS, TEMPLATES_DIR
)
from database.models import db

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EmailSender:
    """Handles email sending with multiple backends"""
    
    def __init__(self):
        self.sendgrid_client = None
        if SENDGRID_AVAILABLE and SENDGRID_API_KEY and SENDGRID_API_KEY != 'your_sendgrid_api_key_here':
            self.sendgrid_client = sendgrid.SendGridAPIClient(api_key=SENDGRID_API_KEY)
        
        # Ensure templates directory exists
        Path(TEMPLATES_DIR).mkdir(parents=True, exist_ok=True)
    
    def send_email(self, to_email: str, subject: str, html_content: str, 
                   text_content: str = None, researcher_id: int = None) -> bool:
        """Send email using available backend"""
        try:
            if self.sendgrid_client:
                return self._send_via_sendgrid(to_email, subject, html_content, text_content, researcher_id)
            else:
                return self._send_via_smtp(to_email, subject, html_content, text_content, researcher_id)
        except Exception as e:
            logger.error(f"Error sending email to {to_email}: {e}")
            if researcher_id:
                self._log_email_error(researcher_id, str(e))
            return False
    
    def _send_via_sendgrid(self, to_email: str, subject: str, html_content: str, 
                          text_content: str = None, researcher_id: int = None) -> bool:
        """Send email via SendGrid"""
        try:
            from_email = Email(FROM_EMAIL, FROM_NAME)
            to_email_obj = To(to_email)
            
            # Create mail object
            mail = Mail(
                from_email=from_email,
                to_emails=to_email_obj,
                subject=subject,
                html_content=html_content
            )
            
            if text_content:
                mail.content = [
                    Content("text/plain", text_content),
                    Content("text/html", html_content)
                ]
            
            # Add tracking
            mail.tracking_settings = {
                "click_tracking": {"enable": True},
                "open_tracking": {"enable": True},
                "subscription_tracking": {"enable": True}
            }
            
            # Send email
            response = self.sendgrid_client.send(mail)
            
            if response.status_code in [200, 202]:
                logger.info(f"Email sent successfully to {to_email}")
                if researcher_id:
                    self._log_email_sent(researcher_id, subject, "sendgrid")
                return True
            else:
                logger.error(f"SendGrid error: {response.status_code} - {response.body}")
                return False
                
        except Exception as e:
            logger.error(f"SendGrid sending error: {e}")
            return False
    
    def _send_via_smtp(self, to_email: str, subject: str, html_content: str, 
                      text_content: str = None, researcher_id: int = None) -> bool:
        """Send email via SMTP (fallback)"""
        try:
            # This is a basic SMTP implementation
            # You'll need to configure SMTP settings in your .env file
            smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
            smtp_port = int(os.getenv('SMTP_PORT', '587'))
            smtp_username = os.getenv('SMTP_USERNAME', FROM_EMAIL)
            smtp_password = os.getenv('SMTP_PASSWORD', '')
            
            if not smtp_password:
                logger.error("SMTP password not configured")
                return False
            
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = subject
            msg['From'] = f"{FROM_NAME} <{FROM_EMAIL}>"
            msg['To'] = to_email
            
            # Add text and HTML parts
            if text_content:
                part1 = MIMEText(text_content, 'plain')
                msg.attach(part1)
            
            part2 = MIMEText(html_content, 'html')
            msg.attach(part2)
            
            # Send email
            with smtplib.SMTP(smtp_server, smtp_port) as server:
                server.starttls()
                server.login(smtp_username, smtp_password)
                server.send_message(msg)
            
            logger.info(f"Email sent successfully via SMTP to {to_email}")
            if researcher_id:
                self._log_email_sent(researcher_id, subject, "smtp")
            return True
            
        except Exception as e:
            logger.error(f"SMTP sending error: {e}")
            return False
    
    def _log_email_sent(self, researcher_id: int, subject: str, method: str):
        """Log successful email send"""
        try:
            campaign_data = {
                'researcher_id': researcher_id,
                'campaign_name': 'academic_outreach',
                'email_type': 'initial_contact',
                'subject': subject,
                'sent_at': datetime.now().isoformat(),
                'method': method
            }
            db.log_email_campaign(campaign_data)
            
            # Update researcher status
            db.update_contact_status(researcher_id, 'contacted')
            
        except Exception as e:
            logger.error(f"Error logging email sent: {e}")
    
    def _log_email_error(self, researcher_id: int, error_message: str):
        """Log email sending error"""
        try:
            campaign_data = {
                'researcher_id': researcher_id,
                'campaign_name': 'academic_outreach',
                'email_type': 'initial_contact',
                'sent_at': datetime.now().isoformat(),
                'error_message': error_message
            }
            db.log_email_campaign(campaign_data)
            
        except Exception as e:
            logger.error(f"Error logging email error: {e}")

class EmailTemplateManager:
    """Manages email templates"""
    
    def __init__(self):
        self.templates_dir = Path(TEMPLATES_DIR)
        self.templates_dir.mkdir(parents=True, exist_ok=True)
    
    def load_template(self, template_name: str, language: str = 'english') -> Dict[str, str]:
        """Load email template for specific language"""
        try:
            template_file = self.templates_dir / f"{template_name}_{language}.html"
            
            if template_file.exists():
                with open(template_file, 'r', encoding='utf-8') as f:
                    html_content = f.read()
                
                # Also try to load text version
                text_file = self.templates_dir / f"{template_name}_{language}.txt"
                text_content = ""
                if text_file.exists():
                    with open(text_file, 'r', encoding='utf-8') as f:
                        text_content = f.read()
                
                return {
                    'html': html_content,
                    'text': text_content,
                    'subject': EMAIL_SUBJECTS.get(language, EMAIL_SUBJECTS['english'])
                }
            else:
                # Fall back to default template
                return self._get_default_template(language)
                
        except Exception as e:
            logger.error(f"Error loading template: {e}")
            return self._get_default_template(language)
    
    def _get_default_template(self, language: str) -> Dict[str, str]:
        """Get default email template"""
        templates = {
            'english': {
                'html': self._get_english_html_template(),
                'text': self._get_english_text_template(),
                'subject': 'Academic Collaboration Opportunity - Fommes.org'
            },
            'french': {
                'html': self._get_french_html_template(),
                'text': self._get_french_text_template(),
                'subject': 'Opportunité de collaboration académique - Fommes.org'
            },
            'german': {
                'html': self._get_german_html_template(),
                'text': self._get_german_text_template(),
                'subject': 'Akademische Zusammenarbeit - Fommes.org'
            },
            'spanish': {
                'html': self._get_spanish_html_template(),
                'text': self._get_spanish_text_template(),
                'subject': 'Oportunidad de colaboración académica - Fommes.org'
            },
            'hebrew': {
                'html': self._get_hebrew_html_template(),
                'text': self._get_hebrew_text_template(),
                'subject': 'הזדמנות לשיתוף פעולה אקדמי - Fommes.org'
            }
        }
        
        return templates.get(language, templates['english'])
    
    def _get_english_html_template(self) -> str:
        return """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Academic Collaboration - Fommes.org</title>
</head>
<body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
    <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
        <h2 style="color: #2c3e50;">Academic Collaboration Opportunity</h2>
        
        <p>Dear Dr. {researcher_name},</p>
        
        <p>{research_compliment}</p>
        
        <p>I am writing to introduce you to <strong>Fommes.org</strong>, a pioneering platform dedicated to advancing inclusive language practices across different cultures and languages. Your expertise in {expertise_area} aligns perfectly with our mission to create a more linguistically inclusive world.</p>
        
        <h3 style="color: #2c3e50;">About Fommes.org</h3>
        <p>Fommes.org is an innovative academic platform that:</p>
        <ul>
            <li>Promotes research on gender-neutral and inclusive language</li>
            <li>Facilitates cross-linguistic collaboration</li>
            <li>Provides a space for publishing cutting-edge research</li>
            <li>Connects researchers working on language inclusivity worldwide</li>
        </ul>
        
        <h3 style="color: #2c3e50;">Collaboration Invitation</h3>
        <p>We would be honored to have you join our community of researchers. We invite you to:</p>
        <ol>
            <li><strong>Join our platform</strong> as a contributing researcher</li>
            <li><strong>Share your expertise</strong> through our research network</li>
            <li><strong>Publish 1-3 articles</strong> from your existing body of work on our platform</li>
            <li><strong>Collaborate</strong> with international researchers in your field</li>
        </ol>
        
        <p>{connection_note}</p>
        
        <p>Your work on "{specific_paper}" particularly resonates with our platform's goals. We believe your insights would greatly benefit our growing community of researchers and practitioners.</p>
        
        <p>Please feel free to reply to this email or visit our website at <a href="https://fommes.org" style="color: #3498db;">fommes.org</a> to learn more.</p>
        
        <p>Best regards,<br>
        <strong>The Fommes Research Team</strong><br>
        <a href="mailto:contact@fommes.org">contact@fommes.org</a><br>
        <a href="https://fommes.org">fommes.org</a></p>
        
        <hr style="margin-top: 30px; border: none; border-top: 1px solid #eee;">
        <p style="font-size: 12px; color: #666;">
            This email was sent because your research aligns with our mission of promoting inclusive language.
            If you would prefer not to receive future communications, please <a href="{unsubscribe_link}">unsubscribe here</a>.
        </p>
    </div>
</body>
</html>
"""
    
    def _get_english_text_template(self) -> str:
        return """
Dear Dr. {researcher_name},

{research_compliment}

I am writing to introduce you to Fommes.org, a pioneering platform dedicated to advancing inclusive language practices across different cultures and languages. Your expertise in {expertise_area} aligns perfectly with our mission.

About Fommes.org:
- Promotes research on gender-neutral and inclusive language
- Facilitates cross-linguistic collaboration
- Provides a space for publishing cutting-edge research
- Connects researchers working on language inclusivity worldwide

We invite you to:
1. Join our platform as a contributing researcher
2. Share your expertise through our research network
3. Publish 1-3 articles from your existing work on our platform
4. Collaborate with international researchers in your field

{connection_note}

Your work on "{specific_paper}" particularly resonates with our platform's goals.

If you're interested, please reply to this email or visit fommes.org to learn more.

Best regards,
The Fommes Research Team
contact@fommes.org
fommes.org

---
To unsubscribe: {unsubscribe_link}
"""
    
    def _get_french_html_template(self) -> str:
        return """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Collaboration Académique - Fommes.org</title>
</head>
<body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
    <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
        <h2 style="color: #2c3e50;">Opportunité de Collaboration Académique</h2>
        
        <p>Cher/Chère Dr. {researcher_name},</p>
        
        <p>{research_compliment}</p>
        
        <p>Je vous écris pour vous présenter <strong>Fommes.org</strong>, une plateforme pionnière dédiée à l'avancement des pratiques de langage inclusif à travers différentes cultures et langues. Votre expertise en {expertise_area} s'aligne parfaitement avec notre mission.</p>
        
        <p>Nous vous invitons à rejoindre notre communauté et à partager votre expertise.</p>
        
        <p>Cordialement,<br>
        <strong>L'équipe de recherche Fommes</strong><br>
        <a href="mailto:contact@fommes.org">contact@fommes.org</a></p>
        
        <hr style="margin-top: 30px; border: none; border-top: 1px solid #eee;">
        <p style="font-size: 12px; color: #666;">
            <a href="{unsubscribe_link}">Se désabonner</a>
        </p>
    </div>
</body>
</html>
"""
    
    def _get_french_text_template(self) -> str:
        return """
Cher/Chère Dr. {researcher_name},

{research_compliment}

Je vous présente Fommes.org, une plateforme dédiée au langage inclusif. Votre expertise en {expertise_area} nous intéresse beaucoup.

Nous vous invitons à rejoindre notre communauté de recherche.

Cordialement,
L'équipe Fommes
contact@fommes.org

Se désabonner: {unsubscribe_link}
"""
    
    def _get_german_html_template(self) -> str:
        return """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Akademische Zusammenarbeit - Fommes.org</title>
</head>
<body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
    <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
        <h2 style="color: #2c3e50;">Akademische Zusammenarbeit</h2>
        
        <p>Liebe/r Dr. {researcher_name},</p>
        
        <p>{research_compliment}</p>
        
        <p>Ich möchte Ihnen <strong>Fommes.org</strong> vorstellen, eine Plattform für inklusive Sprache. Ihre Expertise in {expertise_area} passt perfekt zu unserer Mission.</p>
        
        <p>Wir laden Sie ein, unserer Forschungsgemeinschaft beizutreten.</p>
        
        <p>Mit freundlichen Grüßen,<br>
        <strong>Das Fommes-Forschungsteam</strong><br>
        <a href="mailto:contact@fommes.org">contact@fommes.org</a></p>
        
        <hr style="margin-top: 30px; border: none; border-top: 1px solid #eee;">
        <p style="font-size: 12px; color: #666;">
            <a href="{unsubscribe_link}">Abmelden</a>
        </p>
    </div>
</body>
</html>
"""
    
    def _get_german_text_template(self) -> str:
        return """
Liebe/r Dr. {researcher_name},

{research_compliment}

Ich stelle Ihnen Fommes.org vor, eine Plattform für inklusive Sprache.

Wir laden Sie zur Zusammenarbeit ein.

Mit freundlichen Grüßen,
Das Fommes-Team
contact@fommes.org

Abmelden: {unsubscribe_link}
"""
    
    def _get_spanish_html_template(self) -> str:
        return """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Colaboración Académica - Fommes.org</title>
</head>
<body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
    <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
        <h2 style="color: #2c3e50;">Oportunidad de Colaboración Académica</h2>
        
        <p>Estimado/a Dr. {researcher_name},</p>
        
        <p>{research_compliment}</p>
        
        <p>Le escribo para presentarle <strong>Fommes.org</strong>, una plataforma dedicada al lenguaje inclusivo. Su experiencia en {expertise_area} se alinea con nuestra misión.</p>
        
        <p>Le invitamos a unirse a nuestra comunidad de investigación.</p>
        
        <p>Cordialmente,<br>
        <strong>El equipo de investigación de Fommes</strong><br>
        <a href="mailto:contact@fommes.org">contact@fommes.org</a></p>
        
        <hr style="margin-top: 30px; border: none; border-top: 1px solid #eee;">
        <p style="font-size: 12px; color: #666;">
            <a href="{unsubscribe_link}">Darse de baja</a>
        </p>
    </div>
</body>
</html>
"""
    
    def _get_spanish_text_template(self) -> str:
        return """
Estimado/a Dr. {researcher_name},

{research_compliment}

Le presento Fommes.org, una plataforma para el lenguaje inclusivo.

Le invitamos a colaborar con nosotros.

Cordialmente,
El equipo Fommes
contact@fommes.org

Darse de baja: {unsubscribe_link}
"""
    
    def _get_hebrew_html_template(self) -> str:
        return """
<!DOCTYPE html>
<html dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>שיתוף פעולה אקדמי - Fommes.org</title>
</head>
<body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333; direction: rtl;">
    <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
        <h2 style="color: #2c3e50;">הזדמנות לשיתוף פעולה אקדמי</h2>
        
        <p>ד"ר {researcher_name} נכבד/ה,</p>
        
        <p>{research_compliment}</p>
        
        <p>אני כותב/ת להציג בפניך את <strong>Fommes.org</strong>, פלטפורמה לשפה כוללנית. המומחיות שלך ב{expertise_area} מתאימה למשימה שלנו.</p>
        
        <p>אנו מזמינים אותך להצטרף לקהילת המחקר שלנו.</p>
        
        <p>בכבוד רב,<br>
        <strong>צוות המחקר של Fommes</strong><br>
        <a href="mailto:contact@fommes.org">contact@fommes.org</a></p>
        
        <hr style="margin-top: 30px; border: none; border-top: 1px solid #eee;">
        <p style="font-size: 12px; color: #666;">
            <a href="{unsubscribe_link}">הסרה מהרשימה</a>
        </p>
    </div>
</body>
</html>
"""
    
    def _get_hebrew_text_template(self) -> str:
        return """
ד"ר {researcher_name} נכבד/ה,

{research_compliment}

אני מציג/ה בפניך את Fommes.org, פלטפורמה לשפה כוללנית.

אנו מזמינים אותך לשתף פעולה.

בכבוד,
צוות Fommes
contact@fommes.org

הסרה מהרשימה: {unsubscribe_link}
"""

# Create global instances
email_sender = EmailSender()
template_manager = EmailTemplateManager()

def send_researcher_email(researcher: Dict[str, Any]) -> bool:
    """Send initial contact email to researcher"""
    try:
        template = template_manager.load_template('initial_contact', researcher['language'])
        
        # Prepare template variables
        template_vars = {
            'researcher_name': researcher.get('name', 'Researcher'),
            'research_compliment': f"Your innovative work on {researcher.get('expertise_area', 'inclusive language')} caught our attention.",
            'expertise_area': researcher.get('expertise_area', 'linguistics'),
            'specific_paper': researcher.get('papers', [{}])[0].get('title', 'your research') if researcher.get('papers') else 'your research',
            'connection_note': f"Your research at {researcher.get('institution', 'your institution')} aligns perfectly with our mission.",
            'institution': researcher.get('institution', 'your institution'),
            'unsubscribe_link': f"https://fommes.org/unsubscribe?email={researcher.get('email', '')}"
        }
        
        # Fill template
        html_content = template['html'].format(**template_vars)
        text_content = template['text'].format(**template_vars) if template['text'] else None
        
        # Send email
        return email_sender.send_email(
            to_email=researcher['email'],
            subject=template['subject'],
            html_content=html_content,
            text_content=text_content,
            researcher_id=researcher.get('id')
        )
        
    except Exception as e:
        logger.error(f"Error sending researcher email: {e}")
        return False

if __name__ == "__main__":
    # Test email system
    print("Testing email system...")
    
    # Test template loading
    template = template_manager.load_template('initial_contact', 'english')
    print(f"Template loaded: {len(template['html'])} characters")
    
    print("Email system test completed!")
