"""
Simple, clean email sender that works
"""
import logging
from typing import Dict
from config.settings import EMAIL_TESTING_MODE
from database.models import db

logger = logging.getLogger(__name__)

class EmailSender:
    """Simple email sender for testing mode"""
    
    def __init__(self):
        pass
    
    def send_email(self, to_email: str, subject: str, body: str, 
                   researcher_data: Dict = None) -> Dict:
        """Send email (simulation mode only for now)"""
        try:
            if EMAIL_TESTING_MODE:
                return self._simulate_email(to_email, subject, body, researcher_data)
            else:
                # For production, we'd implement SMTP here
                return {'success': False, 'error': 'Production mode not implemented yet'}
        except Exception as e:
            logger.error(f"Error in email system: {e}")
            return {'success': False, 'error': str(e)}
    
    def _simulate_email(self, to_email: str, subject: str, body: str, 
                       researcher_data: Dict = None) -> Dict:
        """Simulate email sending for testing"""
        logger.info(f"📧 [SIMULATION] Email to {to_email}")
        logger.info(f"📧 [SIMULATION] Subject: {subject}")
        
        # Log to database
        if researcher_data:
            try:
                db.log_email_campaign(
                    researcher_email=to_email,
                    subject=subject,
                    status='simulated',
                    method='smtp_simulation'
                )
            except Exception as e:
                logger.warning(f"Could not log to database: {e}")
        
        return {'success': True, 'method': 'simulation'}
