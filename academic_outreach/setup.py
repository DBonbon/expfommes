"""
Setup script for Academic Outreach System
"""
import sys
import os
import logging
import django
from pathlib import Path

# Add the project root to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'teki.settings.base')
django.setup()

from django.core.management import execute_from_command_line
from django.db import connection
from academic_outreach.database.models import *

logger = logging.getLogger(__name__)


class OutreachSetup:
    """
    Setup and initialization for the Academic Outreach System
    """
    
    def __init__(self):
        self.project_root = Path(__file__).parent.parent
        
    def run_setup(self):
        """
        Run complete setup process
        """
        print("🚀 Setting up Fommes Academic Outreach System")
        print("=" * 50)
        
        try:
            # 1. Check dependencies
            print("\n1. Checking dependencies...")
            self._check_dependencies()
            
            # 2. Set up directories
            print("\n2. Setting up directories...")
            self._setup_directories()
            
            # 3. Create database tables
            print("\n3. Setting up database...")
            self._setup_database()
            
            # 4. Create initial data
            print("\n4. Creating initial data...")
            self._create_initial_data()
            
            # 5. Test email configuration
            print("\n5. Testing email configuration...")
            self._test_email_config()
            
            print("\n✅ Setup completed successfully!")
            print("\n📋 Next steps:")
            print("1. Run researcher discovery: python scripts/discover_researchers.py --test-mode")
            print("2. Review discovered researchers in Django admin")
            print("3. Test email sending: python scripts/daily_outreach.py --dry-run --test-mode")
            print("4. Set up cron job for daily automation")
            
        except Exception as e:
            print(f"\n❌ Setup failed: {e}")
            logger.error(f"Setup error: {e}")
            sys.exit(1)
    
    def _check_dependencies(self):
        """
        Check if required dependencies are installed
        """
        required_packages = [
            'requests', 'beautifulsoup4', 'pandas', 'django',
            'psycopg2', 'nltk', 'email_validator'
        ]
        
        missing_packages = []
        
        for package in required_packages:
            try:
                __import__(package.replace('-', '_'))
                print(f"  ✅ {package}")
            except ImportError:
                missing_packages.append(package)
                print(f"  ❌ {package}")
        
        if missing_packages:
            print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
            print("Please install with: pip install " + ' '.join(missing_packages))
            raise Exception("Missing required dependencies")
        
        print("  All dependencies satisfied ✅")
    
    def _setup_directories(self):
        """
        Create necessary directories
        """
        directories = [
            self.project_root / 'logs',
            self.project_root / 'data',
            self.project_root / 'exports',
            self.project_root / 'email_system' / 'templates',
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
            print(f"  📁 Created: {directory}")
        
        print("  Directory structure created ✅")
    
    def _setup_database(self):
        """
        Set up database tables
        """
        try:
            # Check if we can connect to database
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
            
            print("  📊 Database connection successful")
            
            # Create tables (they should be created via Django migrations)
            print("  📝 Database tables ready")
            
            # Test that we can query our models
            researcher_count = Researcher.objects.count()
            print(f"  👥 Current researchers in database: {researcher_count}")
            
        except Exception as e:
            print(f"  ❌ Database setup failed: {e}")
            print("  💡 Make sure to run Django migrations first:")
            print("     python manage.py makemigrations")
            print("     python manage.py migrate")
            raise
    
    def _create_initial_data(self):
        """
        Create initial test data and campaigns
        """
        # Create a test campaign
        test_campaign, created = EmailCampaign.objects.get_or_create(
            name="test_campaign",
            defaults={
                'campaign_type': 'initial_outreach',
                'subject_line': 'Test Subject - {{ researcher_name }}',
                'email_template': '<h1>Test Email</h1><p>Hello {{ researcher_name }}!</p>',
                'target_languages': ['english'],
                'min_relevance_score': 0.0
            }
        )
        
        if created:
            print("  📧 Created test email campaign")
        else:
            print("  📧 Test email campaign already exists")
        
        # Create a test researcher (for testing only)
        test_researcher, created = Researcher.objects.get_or_create(
            email="test@example.com",
            defaults={
                'name': 'Test Researcher',
                'institution': 'Test University',
                'language': 'english',
                'expertise_area': 'linguistics',
                'contact_status': 'not_contacted',
                'relevance_score': 0.8
            }
        )
        
        if created:
            print("  👤 Created test researcher")
        else:
            print("  👤 Test researcher already exists")
    
    def _test_email_config(self):
        """
        Test email configuration
        """
        try:
            from django.core.mail import send_mail
            from django.conf import settings
            
            # Check email settings
            email_backend = getattr(settings, 'EMAIL_BACKEND', None)
            email_host = getattr(settings, 'EMAIL_HOST', None)
            
            print(f"  📬 Email backend: {email_backend}")
            print(f"  🌐 Email host: {email_host}")
            
            if email_backend == 'django.core.mail.backends.console.EmailBackend':
                print("  ⚠️  Using console email backend (emails will print to console)")
            elif email_host:
                print("  ✅ SMTP email configuration detected")
            else:
                print("  ⚠️  No email configuration detected")
            
            print("  📧 Email configuration ready")
            
        except Exception as e:
            print(f"  ❌ Email configuration test failed: {e}")
    
    def install_requirements(self):
        """
        Install Python requirements
        """
        print("📦 Installing requirements...")
        
        requirements_file = self.project_root / 'requirements.txt'
        
        if requirements_file.exists():
            os.system(f"pip install -r {requirements_file}")
            print("  ✅ Requirements installed")
        else:
            print("  ⚠️  requirements.txt not found, installing manually...")
            
            packages = [
                'requests>=2.31.0',
                'beautifulsoup4>=4.12.0',
                'pandas>=2.1.0',
                'nltk>=3.8.0',
                'email-validator>=2.1.0',
                'fake-useragent>=1.4.0'
            ]
            
            for package in packages:
                print(f"  Installing {package}...")
                os.system(f"pip install {package}")
    
    def setup_django_integration(self):
        """
        Set up Django integration
        """
        print("\n🔧 Setting up Django integration...")
        
        # Instructions for adding to Django settings
        print("""
        To integrate with your Django project, add the following to your settings.py:
        
        INSTALLED_APPS = [
            # ... your existing apps
            'academic_outreach',
        ]
        
        # Add to your DATABASES configuration if using separate database
        # (Optional - can use same database as main project)
        
        Then run:
        python manage.py makemigrations academic_outreach
        python manage.py migrate
        """)
    
    def create_cron_job(self):
        """
        Help user set up cron job
        """
        print("\n⏰ Setting up automated scheduling...")
        
        script_path = self.project_root / 'scripts' / 'daily_outreach.py'
        python_path = sys.executable
        project_path = self.project_root.parent
        
        cron_command = f"0 9 * * * cd {project_path} && {python_path} {script_path}"
        
        print(f"""
        To set up daily automation, add this cron job:
        
        # Edit crontab
        crontab -e
        
        # Add this line (runs daily at 9 AM):
        {cron_command}
        
        # For weekly reports (Mondays at 8 AM):
        0 8 * * 1 cd {project_path} && {python_path} {self.project_root}/scripts/weekly_report.py
        """)


def main():
    """
    Main setup function
    """
    import argparse
    
    parser = argparse.ArgumentParser(description='Set up Fommes Academic Outreach System')
    parser.add_argument('--install-requirements', action='store_true',
                       help='Install Python requirements')
    parser.add_argument('--django-integration', action='store_true',
                       help='Show Django integration instructions')
    parser.add_argument('--cron-setup', action='store_true',
                       help='Show cron job setup instructions')
    parser.add_argument('--full-setup', action='store_true',
                       help='Run complete setup process')
    
    args = parser.parse_args()
    
    setup = OutreachSetup()
    
    if args.install_requirements:
        setup.install_requirements()
    elif args.django_integration:
        setup.setup_django_integration()
    elif args.cron_setup:
        setup.create_cron_job()
    elif args.full_setup:
        setup.run_setup()
    else:
        # Default: run main setup
        setup.run_setup()


if __name__ == "__main__":
    main()
