"""
Main orchestration script for academic outreach system
"""
import time
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
import json
from pathlib import Path

from config.settings import (
    MAX_EMAILS_PER_DAY, MAX_EMAILS_PER_HOUR, 
    MAX_RESEARCHERS_PER_RUN, DELAY_BETWEEN_REQUESTS
)
from database.models import db
from research_discovery.scholar_search import discover_researchers
from personalization.engine import personalize_email_for_researcher
from email_system.sender import send_researcher_email

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OutreachOrchestrator:
    """Main orchestrator for the academic outreach campaign"""
    
    def __init__(self):
        self.daily_email_count = 0
        self.hourly_email_count = 0
        self.last_hour_reset = datetime.now().hour
        self.last_daily_reset = datetime.now().date()
    
    def run_discovery_phase(self, language: str = None, max_results: int = None) -> List[Dict[str, Any]]:
        """Run the research discovery phase"""
        try:
            logger.info("Starting research discovery phase...")
            
            max_results = max_results or MAX_RESEARCHERS_PER_RUN
            
            if language:
                languages = [language]
            else:
                languages = ['english', 'french', 'german', 'spanish', 'hebrew']
            
            all_researchers = []
            for lang in languages:
                logger.info(f"Discovering researchers for {lang}...")
                researchers = discover_researchers(lang, max_results // len(languages))
                all_researchers.extend(researchers)
                
                logger.info(f"Found {len(researchers)} researchers for {lang}")
                
                # Delay between languages
                time.sleep(DELAY_BETWEEN_REQUESTS * 2)
            
            logger.info(f"Discovery phase completed. Total researchers found: {len(all_researchers)}")
            return all_researchers
            
        except Exception as e:
            logger.error(f"Error in discovery phase: {e}")
            return []
    
    def run_outreach_phase(self, language: str = None, max_emails: int = None) -> Dict[str, Any]:
        """Run the email outreach phase"""
        try:
            logger.info("Starting outreach phase...")
            
            # Check rate limits
            self._update_rate_limits()
            
            max_emails = max_emails or min(
                MAX_EMAILS_PER_DAY - self.daily_email_count,
                MAX_EMAILS_PER_HOUR - self.hourly_email_count
            )
            
            if max_emails <= 0:
                logger.warning("Rate limit reached, skipping outreach")
                return {'sent': 0, 'failed': 0, 'message': 'Rate limit reached'}
            
            # Get researchers to contact
            researchers = db.get_researchers_to_contact(language, max_emails)
            
            if not researchers:
                logger.info("No researchers to contact")
                return {'sent': 0, 'failed': 0, 'message': 'No researchers to contact'}
            
            logger.info(f"Contacting {len(researchers)} researchers...")
            
            results = {'sent': 0, 'failed': 0, 'errors': []}
            
            for researcher in researchers:
                try:
                    # Check rate limits again
                    self._update_rate_limits()
                    if (self.daily_email_count >= MAX_EMAILS_PER_DAY or 
                        self.hourly_email_count >= MAX_EMAILS_PER_HOUR):
                        logger.warning("Rate limit reached during outreach")
                        break
                    
                    # Personalize email
                    logger.info(f"Personalizing email for {researcher['name']}")
                    personalization = personalize_email_for_researcher(researcher)
                    
                    # Update researcher with personalization
                    researcher.update(personalization)
                    
                    # Send email
                    success = send_researcher_email(researcher)
                    
                    if success:
                        results['sent'] += 1
                        self.daily_email_count += 1
                        self.hourly_email_count += 1
                        logger.info(f"Email sent successfully to {researcher['name']}")
                    else:
                        results['failed'] += 1
                        logger.warning(f"Failed to send email to {researcher['name']}")
                    
                    # Rate limiting delay
                    time.sleep(DELAY_BETWEEN_REQUESTS)
                    
                except Exception as e:
                    results['failed'] += 1
                    error_msg = f"Error contacting {researcher.get('name', 'unknown')}: {e}"
                    results['errors'].append(error_msg)
                    logger.error(error_msg)
                    continue
            
            logger.info(f"Outreach phase completed. Sent: {results['sent']}, Failed: {results['failed']}")
            return results
            
        except Exception as e:
            logger.error(f"Error in outreach phase: {e}")
            return {'sent': 0, 'failed': 0, 'errors': [str(e)]}
    
    def run_full_campaign(self, language: str = None, discovery_max: int = None, 
                         outreach_max: int = None) -> Dict[str, Any]:
        """Run both discovery and outreach phases"""
        try:
            logger.info("Starting full campaign...")
            
            campaign_results = {
                'start_time': datetime.now().isoformat(),
                'discovery': {'researchers_found': 0},
                'outreach': {'sent': 0, 'failed': 0},
                'errors': []
            }
            
            # Phase 1: Discovery
            try:
                researchers = self.run_discovery_phase(language, discovery_max)
                campaign_results['discovery']['researchers_found'] = len(researchers)
            except Exception as e:
                error_msg = f"Discovery phase failed: {e}"
                campaign_results['errors'].append(error_msg)
                logger.error(error_msg)
            
            # Phase 2: Outreach
            try:
                outreach_results = self.run_outreach_phase(language, outreach_max)
                campaign_results['outreach'] = outreach_results
            except Exception as e:
                error_msg = f"Outreach phase failed: {e}"
                campaign_results['errors'].append(error_msg)
                logger.error(error_msg)
            
            campaign_results['end_time'] = datetime.now().isoformat()
            campaign_results['duration_minutes'] = (
                datetime.fromisoformat(campaign_results['end_time']) - 
                datetime.fromisoformat(campaign_results['start_time'])
            ).total_seconds() / 60
            
            logger.info(f"Full campaign completed in {campaign_results['duration_minutes']:.1f} minutes")
            
            # Save results
            self._save_campaign_results(campaign_results)
            
            return campaign_results
            
        except Exception as e:
            logger.error(f"Error in full campaign: {e}")
            return {'errors': [str(e)]}
    
    def _update_rate_limits(self):
        """Update rate limiting counters"""
        current_hour = datetime.now().hour
        current_date = datetime.now().date()
        
        # Reset hourly counter
        if current_hour != self.last_hour_reset:
            self.hourly_email_count = 0
            self.last_hour_reset = current_hour
        
        # Reset daily counter
        if current_date != self.last_daily_reset:
            self.daily_email_count = 0
            self.last_daily_reset = current_date
    
    def _save_campaign_results(self, results: Dict[str, Any]):
        """Save campaign results to file"""
        try:
            results_dir = Path("logs")
            results_dir.mkdir(exist_ok=True)
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            results_file = results_dir / f"campaign_results_{timestamp}.json"
            
            with open(results_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Campaign results saved to {results_file}")
            
        except Exception as e:
            logger.error(f"Error saving campaign results: {e}")
    
    def get_campaign_status(self) -> Dict[str, Any]:
        """Get current campaign status"""
        try:
            self._update_rate_limits()
            
            stats = db.get_statistics()
            
            status = {
                'current_time': datetime.now().isoformat(),
                'rate_limits': {
                    'daily_emails_sent': self.daily_email_count,
                    'daily_limit': MAX_EMAILS_PER_DAY,
                    'hourly_emails_sent': self.hourly_email_count,
                    'hourly_limit': MAX_EMAILS_PER_HOUR,
                    'can_send_emails': (
                        self.daily_email_count < MAX_EMAILS_PER_DAY and
                        self.hourly_email_count < MAX_EMAILS_PER_HOUR
                    )
                },
                'database_stats': stats,
                'next_allowed_email': self._get_next_allowed_email_time()
            }
            
            return status
            
        except Exception as e:
            logger.error(f"Error getting campaign status: {e}")
            return {'error': str(e)}
    
    def _get_next_allowed_email_time(self) -> str:
        """Calculate when the next email can be sent"""
        try:
            now = datetime.now()
            
            # If under limits, can send now
            if (self.daily_email_count < MAX_EMAILS_PER_DAY and 
                self.hourly_email_count < MAX_EMAILS_PER_HOUR):
                return "now"
            
            # If hourly limit reached, wait until next hour
            if self.hourly_email_count >= MAX_EMAILS_PER_HOUR:
                next_hour = now.replace(minute=0, second=0, microsecond=0) + timedelta(hours=1)
                return next_hour.isoformat()
            
            # If daily limit reached, wait until tomorrow
            if self.daily_email_count >= MAX_EMAILS_PER_DAY:
                tomorrow = now.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)
                return tomorrow.isoformat()
            
            return "unknown"
            
        except Exception as e:
            logger.error(f"Error calculating next allowed email time: {e}")
            return "error"

# Global orchestrator instance
orchestrator = OutreachOrchestrator()

def run_daily_outreach(language: str = None) -> Dict[str, Any]:
    """Run daily outreach campaign"""
    logger.info("Starting daily outreach campaign...")
    return orchestrator.run_full_campaign(language=language)

def run_discovery_only(language: str = None, max_results: int = 50) -> List[Dict[str, Any]]:
    """Run discovery phase only"""
    logger.info("Running discovery phase only...")
    return orchestrator.run_discovery_phase(language, max_results)

def run_outreach_only(language: str = None, max_emails: int = None) -> Dict[str, Any]:
    """Run outreach phase only"""
    logger.info("Running outreach phase only...")
    return orchestrator.run_outreach_phase(language, max_emails)

def get_status() -> Dict[str, Any]:
    """Get current system status"""
    return orchestrator.get_campaign_status()

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "discovery":
            language = sys.argv[2] if len(sys.argv) > 2 else None
            results = run_discovery_only(language)
            print(f"Discovery completed. Found {len(results)} researchers.")
            
        elif command == "outreach":
            language = sys.argv[2] if len(sys.argv) > 2 else None
            results = run_outreach_only(language)
            print(f"Outreach completed. Sent: {results.get('sent', 0)}, Failed: {results.get('failed', 0)}")
            
        elif command == "full":
            language = sys.argv[2] if len(sys.argv) > 2 else None
            results = run_daily_outreach(language)
            print(f"Full campaign completed. Results: {results}")
            
        elif command == "status":
            status = get_status()
            print(f"System status: {json.dumps(status, indent=2)}")
            
        else:
            print("Usage: python orchestrator.py [discovery|outreach|full|status] [language]")
    else:
        # Default: run status check
        status = get_status()
        print(f"System status: {json.dumps(status, indent=2)}")
