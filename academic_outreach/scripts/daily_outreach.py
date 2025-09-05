"""
Daily outreach automation script
"""
import sys
import os
import logging
from datetime import datetime, timedelta
import django

# Add the project root to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'teki.settings.base')
django.setup()

from django.utils import timezone
from django.template.loader import get_template
from django.template import Template

from academic_outreach.config.settings import CAMPAIGN_CONFIG, EMAIL_CONFIG
from academic_outreach.database.models import (
    Researcher, EmailCampaign, EmailLog, OutreachAnalytics
)
from academic_outreach.email_system.sender import EmailSender
from academic_outreach.personalization.note_generator import PersonalizationEngine

logger = logging.getLogger(__name__)


class DailyOutreachManager:
    """
    Manages daily automated outreach campaigns
    """
    
    def __init__(self):
        self.email_sender = EmailSender()
        self.personalization_engine = PersonalizationEngine()
        self.daily_limit = CAMPAIGN_CONFIG['daily_email_limit']
        
    def run_daily_outreach(self, dry_run: bool = False) -> dict:
        """
        Execute daily outreach tasks
        
        Args:
            dry_run: If True, don't actually send emails
            
        Returns:
            Dictionary with execution results
        """
        results = {
            'date': datetime.now().date(),
            'initial_outreach_sent': 0,
            'follow_ups_sent': 0,
            'errors': [],
            'total_processed': 0
        }
        
        logger.info(f"Starting daily outreach (dry_run={dry_run})")
        
        try:
            # 1. Send initial outreach emails
            initial_results = self._send_initial_outreach(dry_run)
            results['initial_outreach_sent'] = initial_results['sent']
            results['errors'].extend(initial_results['errors'])
            
            # 2. Send follow-up emails
            followup_results = self._send_followup_emails(dry_run)
            results['follow_ups_sent'] = followup_results['sent']
            results['errors'].extend(followup_results['errors'])
            
            # 3. Update analytics
            if not dry_run:
                self._update_daily_analytics(results)
            
            results['total_processed'] = (
                results['initial_outreach_sent'] + results['follow_ups_sent']
            )
            
            logger.info(f"Daily outreach completed: {results['total_processed']} emails processed")
            
        except Exception as e:
            error_msg = f"Error in daily outreach: {e}"
            logger.error(error_msg)
            results['errors'].append(error_msg)
        
        return results
    
    def _send_initial_outreach(self, dry_run: bool = False) -> dict:
        """
        Send initial outreach emails to new researchers
        """
        # Calculate how many initial emails to send
        emails_sent_today = self._get_emails_sent_today()
        remaining_capacity = max(0, self.daily_limit - emails_sent_today)
        
        # Reserve some capacity for follow-ups (30%)
        initial_capacity = int(remaining_capacity * 0.7)
        
        if initial_capacity <= 0:
            logger.info("Daily email limit reached, skipping initial outreach")
            return {'sent': 0, 'errors': []}
        
        # Find researchers to contact
        candidates = self._find_initial_outreach_candidates(initial_capacity)
        
        if not candidates:
            logger.info("No candidates found for initial outreach")
            return {'sent': 0, 'errors': []}
        
        logger.info(f"Sending initial outreach to {len(candidates)} researchers")
        
        # Get or create campaign
        campaign = self._get_or_create_campaign('initial_outreach')
        
        # Generate personalization data
        personalization_data = self.personalization_engine.batch_generate_personalization(candidates)
        
        # Send emails
        if not dry_run:
            send_results = self.email_sender.send_batch_emails(
                candidates, campaign, personalization_data
            )
            return send_results
        else:
            logger.info(f"DRY RUN: Would send {len(candidates)} initial outreach emails")
            return {'sent': len(candidates), 'errors': []}
    
    def _send_followup_emails(self, dry_run: bool = False) -> dict:
        """
        Send follow-up emails to researchers who haven't responded
        """
        # Calculate remaining capacity
        emails_sent_today = self._get_emails_sent_today()
        remaining_capacity = max(0, self.daily_limit - emails_sent_today)
        
        if remaining_capacity <= 0:
            logger.info("Daily email limit reached, skipping follow-ups")
            return {'sent': 0, 'errors': []}
        
        # Find researchers needing follow-ups
        followup_candidates = self._find_followup_candidates(remaining_capacity)
        
        if not followup_candidates:
            logger.info("No candidates found for follow-ups")
            return {'sent': 0, 'errors': []}
        
        logger.info(f"Sending follow-ups to {len(followup_candidates)} researchers")
        
        # Get campaigns
        followup1_campaign = self._get_or_create_campaign('follow_up_1')
        
        # Split candidates by follow-up type
        first_followups = []
        
        for researcher in followup_candidates:
            # Check what type of follow-up is needed
            last_email = researcher.email_logs.filter(
                campaign__campaign_type='initial_outreach'
            ).order_by('-sent_at').first()
            
            if last_email and self._needs_first_followup(last_email):
                first_followups.append(researcher)
        
        results = {'sent': 0, 'errors': []}
        
        # Send first follow-ups
        if first_followups:
            personalization_data = self.personalization_engine.batch_generate_personalization(first_followups)
            
            if not dry_run:
                send_results = self.email_sender.send_batch_emails(
                    first_followups, followup1_campaign, personalization_data
                )
                results['sent'] += send_results['sent']
                results['errors'].extend(send_results['errors'])
            else:
                logger.info(f"DRY RUN: Would send {len(first_followups)} follow-up emails")
                results['sent'] = len(first_followups)
        
        return results
    
    def _find_initial_outreach_candidates(self, max_count: int) -> list:
        """
        Find researchers who haven't been contacted yet
        """
        candidates = Researcher.objects.filter(
            contact_status='not_contacted',
            email__isnull=False
        ).exclude(
            email__exact=''
        ).filter(
            relevance_score__gte=0.3  # Minimum relevance threshold
        ).order_by('-relevance_score', '-citation_count')[:max_count]
        
        return list(candidates)
    
    def _find_followup_candidates(self, max_count: int) -> list:
        """
        Find researchers who need follow-up emails
        """
        followup_delay = timedelta(days=CAMPAIGN_CONFIG['follow_up_delay_days'])
        cutoff_date = timezone.now() - followup_delay
        
        # Find researchers who were contacted but haven't responded
        candidates = Researcher.objects.filter(
            contact_status='contacted',
            last_contacted__lte=cutoff_date,
            email__isnull=False
        ).exclude(
            email__exact=''
        ).order_by('last_contacted')[:max_count]
        
        return list(candidates)
    
    def _needs_first_followup(self, last_email: EmailLog) -> bool:
        """
        Check if researcher needs first follow-up
        """
        followup_delay = timedelta(days=CAMPAIGN_CONFIG['follow_up_delay_days'])
        return (
            timezone.now() - last_email.sent_at >= followup_delay and
            last_email.status in ['sent', 'delivered', 'opened'] and
            not last_email.researcher.email_logs.filter(
                campaign__campaign_type='follow_up_1'
            ).exists()
        )
    
    def _get_or_create_campaign(self, campaign_type: str) -> EmailCampaign:
        """
        Get or create email campaign for the given type
        """
        today = timezone.now().date()
        
        campaign, created = EmailCampaign.objects.get_or_create(
            campaign_type=campaign_type,
            name=f"{campaign_type}_{today}",
            defaults={
                'subject_line': self._get_default_subject(campaign_type),
                'email_template': self._get_email_template(campaign_type),
                'target_languages': ['english', 'french', 'german', 'spanish', 'hebrew'],
                'min_relevance_score': 0.3,
                'created_at': timezone.now()
            }
        )
        
        if created:
            logger.info(f"Created new campaign: {campaign.name}")
        
        return campaign
    
    def _get_default_subject(self, campaign_type: str) -> str:
        """
        Get default subject line for campaign type
        """
        subjects = {
            'initial_outreach': "Research collaboration opportunity - {{ researcher_name }}",
            'follow_up_1': "Following up: Fommes.org research community"
        }
        return subjects.get(campaign_type, "Fommes.org research community")
    
    def _get_email_template(self, campaign_type: str) -> str:
        """
        Load email template for campaign type
        """
        try:
            # Try to load from Django templates
            template_name = f"academic_outreach/emails/{campaign_type}.html"
            template = get_template(template_name)
            return template.template.source
        except:
            # Fallback to file system
            template_path = os.path.join(
                os.path.dirname(__file__), 
                '..', 'email_system', 'templates', 
                f'{campaign_type}.html'
            )
            
            try:
                with open(template_path, 'r', encoding='utf-8') as f:
                    return f.read()
            except FileNotFoundError:
                logger.warning(f"Template not found: {template_path}")
                return self._get_fallback_template(campaign_type)
    
    def _get_fallback_template(self, campaign_type: str) -> str:
        """
        Get simple fallback template
        """
        return """
        <html>
        <body>
            <h2>Hello {{ researcher_name }}</h2>
            <p>{{ research_compliment }}</p>
            <p>We'd love to have you join the Fommes.org research community.</p>
            <p><a href="https://fommes.org/join">Join Fommes.org</a></p>
            <p>Best regards,<br>The Fommes Team</p>
        </body>
        </html>
        """
    
    def _get_emails_sent_today(self) -> int:
        """
        Get number of emails sent today
        """
        today = timezone.now().date()
        return EmailLog.objects.filter(
            sent_at__date=today,
            status__in=['sent', 'delivered', 'opened', 'clicked']
        ).count()
    
    def _update_daily_analytics(self, results: dict):
        """
        Update daily analytics with results
        """
        today = timezone.now().date()
        
        analytics, created = OutreachAnalytics.objects.get_or_create(
            period_type='daily',
            period_start=today,
            defaults={
                'period_end': today,
                'emails_sent': 0,
                'emails_opened': 0,
                'emails_clicked': 0,
                'responses_received': 0
            }
        )
        
        analytics.emails_sent += results['total_processed']
        analytics.save()
        
        logger.info(f"Updated daily analytics: {analytics.emails_sent} total emails sent")


def main():
    """
    Main function for command-line execution
    """
    import argparse
    
    parser = argparse.ArgumentParser(description='Run daily academic outreach automation')
    parser.add_argument('--dry-run', action='store_true',
                       help='Run without actually sending emails')
    parser.add_argument('--test-mode', action='store_true',
                       help='Run with reduced limits for testing')
    parser.add_argument('--force', action='store_true',
                       help='Force execution even if daily limit reached')
    
    args = parser.parse_args()
    
    # Set up logging for console output
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    logger.setLevel(logging.INFO)
    
    # Initialize outreach manager
    outreach_manager = DailyOutreachManager()
    
    # Adjust limits for test mode
    if args.test_mode:
        outreach_manager.daily_limit = 5
        logger.info("Running in test mode with reduced limits")
    
    # Check if we should run (unless forced)
    if not args.force:
        emails_sent_today = outreach_manager._get_emails_sent_today()
        if emails_sent_today >= outreach_manager.daily_limit:
            print(f"Daily email limit ({outreach_manager.daily_limit}) already reached. "
                  f"Use --force to override.")
            return
    
    # Run outreach
    results = outreach_manager.run_daily_outreach(dry_run=args.dry_run)
    
    # Print results
    print("\n=== DAILY OUTREACH RESULTS ===")
    print(f"Date: {results['date']}")
    print(f"Initial outreach sent: {results['initial_outreach_sent']}")
    print(f"Follow-ups sent: {results['follow_ups_sent']}")
    print(f"Total processed: {results['total_processed']}")
    
    if results['errors']:
        print("\n=== ERRORS ===")
        for error in results['errors']:
            print(f"- {error}")
    
    print(f"\nMode: {'DRY RUN' if args.dry_run else 'LIVE'}")
    
    if args.dry_run:
        print("\nNo emails were actually sent. Remove --dry-run to send emails.")


if __name__ == "__main__":
    main()
