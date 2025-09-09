"""
Test script for Academic Outreach System
"""
import sys
import os
import logging
import django
from datetime import datetime

# Add the project root to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'teki.settings.base')
django.setup()

from academic_outreach.research_discovery.scholar_scraper import GoogleScholarScraper
from academic_outreach.research_discovery.contact_finder import ContactFinder
from academic_outreach.personalization.note_generator import PersonalizationEngine
from academic_outreach.personalization.paper_analyzer import PaperAnalyzer
from academic_outreach.email_system.sender import EmailSender
from academic_outreach.database.models import Researcher, ResearchPaper, EmailCampaign

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class OutreachSystemTester:
    """
    Test suite for the Academic Outreach System
    """
    
    def __init__(self):
        self.test_results = {}
        
    def run_all_tests(self):
        """
        Run all system tests
        """
        print("🧪 Running Academic Outreach System Tests")
        print("=" * 50)
        
        tests = [
            ("Database Models", self.test_database_models),
            ("Scholar Scraper", self.test_scholar_scraper),
            ("Contact Finder", self.test_contact_finder),
            ("Paper Analyzer", self.test_paper_analyzer),
            ("Personalization Engine", self.test_personalization_engine),
            ("Email System", self.test_email_system),
            ("End-to-End Workflow", self.test_end_to_end_workflow)
        ]
        
        for test_name, test_func in tests:
            print(f"\n🔍 Testing {test_name}...")
            try:
                result = test_func()
                self.test_results[test_name] = result
                status = "✅ PASSED" if result['success'] else "❌ FAILED"
                print(f"   {status}: {result['message']}")
            except Exception as e:
                self.test_results[test_name] = {'success': False, 'message': str(e)}
                print(f"   ❌ ERROR: {e}")
        
        # Print summary
        self.print_test_summary()
    
    def test_database_models(self):
        """
        Test database model creation and relationships
        """
        try:
            # Test Researcher model
            researcher = Researcher.objects.create(
                name="Test Researcher",
                email="test@example.com",
                institution="Test University",
                language="english",
                expertise_area="linguistics"
            )
            
            # Test ResearchPaper model
            paper = ResearchPaper.objects.create(
                researcher=researcher,
                title="Test Paper on Inclusive Language",
                abstract="This is a test abstract about inclusive language research.",
                publication_year=2023
            )
            
            # Test relationships
            assert researcher.papers.count() == 1
            assert paper.researcher == researcher
            
            # Clean up
            researcher.delete()
            
            return {
                'success': True,
                'message': 'Database models working correctly'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Database model test failed: {e}'
            }
    
    def test_scholar_scraper(self):
        """
        Test Google Scholar scraping functionality
        """
        try:
            scraper = GoogleScholarScraper()
            
            # Test with limited search
            test_keywords = ["gender-neutral language"]
            results = scraper.search_researchers(
                keywords=test_keywords,
                language="english",
                max_results=3  # Small number for testing
            )
            
            if len(results) > 0:
                # Check if results have expected structure
                first_result = results[0]
                required_fields = ['name', 'institution', 'research_keywords']
                
                for field in required_fields:
                    if field not in first_result:
                        raise Exception(f"Missing field in result: {field}")
                
                return {
                    'success': True,
                    'message': f'Found {len(results)} researchers, structure looks good'
                }
            else:
                return {
                    'success': False,
                    'message': 'No results found - may be rate limited or blocked'
                }
                
        except Exception as e:
            return {
                'success': False,
                'message': f'Scholar scraper test failed: {e}'
            }
    
    def test_contact_finder(self):
        """
        Test contact finding functionality
        """
        try:
            contact_finder = ContactFinder()
            
            # Test with mock researcher data
            test_researcher_data = {
                'name': 'John Smith',
                'institution': 'Harvard University',
                'google_scholar_url': '',
                'research_keywords': ['linguistics', 'gender studies']
            }
            
            # Test email pattern construction
            email = contact_finder._construct_email_patterns(
                "John Smith", "Harvard University"
            )
            
            # Test email validation
            if email:
                is_valid = contact_finder._is_plausible_email(email)
                if not is_valid:
                    raise Exception(f"Generated invalid email: {email}")
            
            return {
                'success': True,
                'message': f'Contact finder working, generated email: {email or "None"}'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Contact finder test failed: {e}'
            }
    
    def test_paper_analyzer(self):
        """
        Test paper analysis functionality
        """
        try:
            analyzer = PaperAnalyzer()
            
            # Create test researcher and paper
            researcher = Researcher.objects.create(
                name="Test Researcher",
                email="test@example.com",
                institution="Test University",
                language="english",
                expertise_area="linguistics"
            )
            
            paper = ResearchPaper.objects.create(
                researcher=researcher,
                title="Gender-Neutral Pronouns in Modern English",
                abstract="This study examines the usage patterns of gender-neutral pronouns in contemporary English, focusing on 'they/them' pronouns and emerging neopronouns. The research analyzes corpus data to understand acceptance and implementation of inclusive language practices.",
                publication_year=2023
            )
            
            # Test analysis
            analysis = analyzer.analyze_paper(paper)
            
            # Check if analysis contains expected elements
            required_fields = ['themes', 'relevance_score', 'key_terms']
            for field in required_fields:
                if field not in analysis:
                    raise Exception(f"Missing field in analysis: {field}")
            
            # Check if relevance score is reasonable
            if not (0 <= analysis['relevance_score'] <= 1):
                raise Exception(f"Invalid relevance score: {analysis['relevance_score']}")
            
            # Clean up
            researcher.delete()
            
            return {
                'success': True,
                'message': f'Paper analyzed successfully, relevance: {analysis["relevance_score"]:.2f}'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Paper analyzer test failed: {e}'
            }
    
    def test_personalization_engine(self):
        """
        Test personalization engine
        """
        try:
            engine = PersonalizationEngine()
            
            # Create test researcher
            researcher = Researcher.objects.create(
                name="Dr. Jane Smith",
                email="jane.smith@university.edu",
                institution="University of Testing",
                language="english",
                expertise_area="sociolinguistics"
            )
            
            # Add a test paper
            paper = ResearchPaper.objects.create(
                researcher=researcher,
                title="Inclusive Language in Academic Writing",
                abstract="Research on inclusive language practices in academic contexts.",
                publication_year=2023,
                relevance_score=0.8
            )
            
            # Generate personalization
            personalization = engine.generate_personalization_data(researcher)
            
            # Check required fields
            required_fields = [
                'researcher_name', 'research_compliment', 'connection_note',
                'expertise_match', 'specific_research_area'
            ]
            
            for field in required_fields:
                if field not in personalization:
                    raise Exception(f"Missing personalization field: {field}")
                if not personalization[field]:
                    raise Exception(f"Empty personalization field: {field}")
            
            # Test subject line generation
            subject = engine.generate_subject_line(researcher, 'initial')
            if not subject:
                raise Exception("Empty subject line generated")
            
            # Clean up
            researcher.delete()
            
            return {
                'success': True,
                'message': f'Personalization generated successfully for {personalization["researcher_name"]}'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Personalization engine test failed: {e}'
            }
    
    def test_email_system(self):
        """
        Test email system functionality
        """
        try:
            email_sender = EmailSender()
            
            # Create test campaign
            campaign = EmailCampaign.objects.create(
                name="Test Campaign",
                campaign_type="initial_outreach",
                subject_line="Test Subject - {{ researcher_name }}",
                email_template="<h1>Hello {{ researcher_name }}</h1><p>{{ research_compliment }}</p>"
            )
            
            # Create test researcher
            researcher = Researcher.objects.create(
                name="Test Researcher",
                email="test@example.com",
                institution="Test University",
                language="english"
            )
            
            # Test personalization
            test_data = {
                'researcher_name': 'Test Researcher',
                'research_compliment': 'Your excellent work'
            }
            
            # Test content personalization
            subject = email_sender._personalize_content(campaign.subject_line, test_data)
            content = email_sender._personalize_content(campaign.email_template, test_data)
            
            if "Test Researcher" not in subject:
                raise Exception("Subject personalization failed")
            
            if "Test Researcher" not in content:
                raise Exception("Content personalization failed")
            
            # Test tracking link addition
            content_with_tracking = email_sender._add_tracking_links(content, "test123")
            
            # Clean up
            campaign.delete()
            researcher.delete()
            
            return {
                'success': True,
                'message': 'Email system working correctly'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Email system test failed: {e}'
            }
    
    def test_end_to_end_workflow(self):
        """
        Test complete end-to-end workflow
        """
        try:
            # 1. Create researcher data (simulating discovery)
            researcher = Researcher.objects.create(
                name="Dr. End-to-End Test",
                email="e2e@test.com",
                institution="Workflow University",
                language="english",
                expertise_area="linguistics",
                contact_status="not_contacted",
                relevance_score=0.7
            )
            
            # 2. Add research paper
            paper = ResearchPaper.objects.create(
                researcher=researcher,
                title="End-to-End Testing of Inclusive Language Systems",
                abstract="A comprehensive test of automated outreach systems for academic research.",
                publication_year=2023
            )
            
            # 3. Analyze paper
            analyzer = PaperAnalyzer()
            analysis = analyzer.analyze_paper(paper)
            
            # 4. Generate personalization
            engine = PersonalizationEngine()
            personalization = engine.generate_personalization_data(researcher)
            
            # 5. Create campaign
            campaign = EmailCampaign.objects.create(
                name="E2E Test Campaign",
                campaign_type="initial_outreach",
                subject_line="E2E Test - {{ researcher_name }}",
                email_template="<h1>Hello {{ researcher_name }}</h1>"
            )
            
            # 6. Test email preparation (don't actually send)
            email_sender = EmailSender()
            subject = email_sender._personalize_content(campaign.subject_line, personalization)
            content = email_sender._personalize_content(campaign.email_template, personalization)
            
            # 7. Verify all components worked
            if not subject or not content:
                raise Exception("Email preparation failed")
            
            if researcher.papers.count() != 1:
                raise Exception("Paper not associated with researcher")
            
            # Clean up
            researcher.delete()
            campaign.delete()
            
            return {
                'success': True,
                'message': 'End-to-end workflow completed successfully'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'End-to-end workflow test failed: {e}'
            }
    
    def print_test_summary(self):
        """
        Print test results summary
        """
        print("\n" + "=" * 50)
        print("🧪 TEST RESULTS SUMMARY")
        print("=" * 50)
        
        passed = sum(1 for result in self.test_results.values() if result['success'])
        total = len(self.test_results)
        
        print(f"Tests passed: {passed}/{total}")
        print(f"Success rate: {(passed/total)*100:.1f}%")
        
        print("\n📊 Detailed Results:")
        for test_name, result in self.test_results.items():
            status = "✅ PASS" if result['success'] else "❌ FAIL"
            print(f"  {status}: {test_name}")
            if not result['success']:
                print(f"      Error: {result['message']}")
        
        if passed == total:
            print("\n🎉 All tests passed! The system is ready for use.")
            print("\n📋 Next steps:")
            print("1. Run: python scripts/discover_researchers.py --test-mode")
            print("2. Run: python scripts/daily_outreach.py --dry-run --test-mode")
            print("3. Set up production environment variables")
            print("4. Configure cron jobs for automation")
        else:
            print(f"\n⚠️  {total - passed} tests failed. Please review and fix issues before proceeding.")
    
    def run_specific_test(self, test_name):
        """
        Run a specific test by name
        """
        test_methods = {
            'database': self.test_database_models,
            'scraper': self.test_scholar_scraper,
            'contact': self.test_contact_finder,
            'analyzer': self.test_paper_analyzer,
            'personalization': self.test_personalization_engine,
            'email': self.test_email_system,
            'e2e': self.test_end_to_end_workflow
        }
        
        if test_name not in test_methods:
            print(f"❌ Test '{test_name}' not found. Available tests: {list(test_methods.keys())}")
            return
        
        print(f"🔍 Running {test_name} test...")
        try:
            result = test_methods[test_name]()
            status = "✅ PASSED" if result['success'] else "❌ FAILED"
            print(f"{status}: {result['message']}")
        except Exception as e:
            print(f"❌ ERROR: {e}")


def main():
    """
    Main testing function
    """
    import argparse
    
    parser = argparse.ArgumentParser(description='Test Academic Outreach System')
    parser.add_argument('--test', choices=[
        'database', 'scraper', 'contact', 'analyzer', 
        'personalization', 'email', 'e2e'
    ], help='Run specific test')
    parser.add_argument('--quick', action='store_true',
                       help='Run quick tests only (skip slow network tests)')
    
    args = parser.parse_args()
    
    tester = OutreachSystemTester()
    
    if args.test:
        tester.run_specific_test(args.test)
    else:
        if args.quick:
            print("Running quick tests (skipping network-dependent tests)...")
            # Run tests that don't require network access
            quick_tests = [
                ("Database Models", tester.test_database_models),
                ("Contact Finder", tester.test_contact_finder),
                ("Paper Analyzer", tester.test_paper_analyzer),
                ("Personalization Engine", tester.test_personalization_engine),
                ("Email System", tester.test_email_system),
            ]
            
            for test_name, test_func in quick_tests:
                print(f"\n🔍 Testing {test_name}...")
                try:
                    result = test_func()
                    tester.test_results[test_name] = result
                    status = "✅ PASSED" if result['success'] else "❌ FAILED"
                    print(f"   {status}: {result['message']}")
                except Exception as e:
                    tester.test_results[test_name] = {'success': False, 'message': str(e)}
                    print(f"   ❌ ERROR: {e}")
            
            tester.print_test_summary()
        else:
            tester.run_all_tests()


if __name__ == "__main__":
    main()
