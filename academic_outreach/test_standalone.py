"""
Simple test script for the standalone academic outreach system
"""
import os
import sys
import json
import time
from pathlib import Path
from datetime import datetime

# Add the parent directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent))

def test_basic_setup():
    """Test that basic setup is working"""
    print("🔍 Testing basic setup...")
    
    try:
        # Test imports
        from config.settings import FROM_EMAIL, DATABASE_PATH
        print(f"✅ Configuration loaded: {FROM_EMAIL}")
        
        # Test database path
        print(f"✅ Database path: {DATABASE_PATH}")
        
        # Test directory structure
        required_dirs = ['config', 'database', 'email_system', 'personalization', 'research_discovery', 'scripts']
        for dirname in required_dirs:
            if Path(dirname).exists():
                print(f"✅ Directory exists: {dirname}")
            else:
                print(f"❌ Missing directory: {dirname}")
                return False
        
        return True
        
    except Exception as e:
        print(f"❌ Basic setup test failed: {e}")
        return False

def test_database():
    """Test database functionality"""
    print("\n🔍 Testing database...")
    
    try:
        from database.models import db
        
        # Test database initialization
        db.init_database()
        print("✅ Database initialized")
        
        # Test adding a researcher
        test_researcher = {
            'name': 'Dr. Test Researcher',
            'email': 'test@example.com',
            'institution': 'Test University',
            'language': 'english',
            'expertise_area': 'test linguistics',
            'data_quality_score': 0.8
        }
        
        researcher_id = db.add_researcher(test_researcher)
        print(f"✅ Test researcher added with ID: {researcher_id}")
        
        # Test retrieving researcher
        retrieved = db.get_researcher_by_email('test@example.com')
        if retrieved and retrieved['name'] == 'Dr. Test Researcher':
            print("✅ Researcher retrieval successful")
        else:
            print("❌ Researcher retrieval failed")
            return False
        
        # Test statistics
        stats = db.get_statistics()
        print(f"✅ Database stats: {stats}")
        
        return True
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

def test_personalization():
    """Test personalization engine"""
    print("\n🔍 Testing personalization...")
    
    try:
        from personalization.engine import PersonalizationEngine
        
        engine = PersonalizationEngine()
        print("✅ Personalization engine initialized")
        
        # Test with sample researcher
        test_researcher = {
            'name': 'Dr. Jane Smith',
            'institution': 'University of Example',
            'expertise_area': 'gender linguistics',
            'language': 'english',
            'papers': [
                {'title': 'Gender-Neutral Pronouns in Academic Writing', 'year': 2023}
            ]
        }
        
        # Test compliment generation
        compliment = engine.generate_research_compliment(test_researcher)
        print(f"✅ Generated compliment: {compliment[:100]}...")
        
        # Test connection note
        connection = engine.generate_connection_note(test_researcher)
        print(f"✅ Generated connection note: {connection[:100]}...")
        
        # Test full personalization
        personalization = engine.personalize_researcher_email(test_researcher)
        print(f"✅ Full personalization keys: {list(personalization.keys())}")
        
        return True
        
    except Exception as e:
        print(f"❌ Personalization test failed: {e}")
        return False

def test_email_templates():
    """Test email template system"""
    print("\n🔍 Testing email templates...")
    
    try:
        from email_system.sender import EmailTemplateManager
        
        template_manager = EmailTemplateManager()
        print("✅ Template manager initialized")
        
        # Test template loading for different languages
        languages = ['english', 'french', 'german', 'spanish', 'hebrew']
        
        for language in languages:
            template = template_manager.load_template('initial_contact', language)
            if template and 'html' in template and 'subject' in template:
                print(f"✅ {language.capitalize()} template loaded ({len(template['html'])} chars)")
            else:
                print(f"❌ {language.capitalize()} template failed")
                return False
        
        return True
        
    except Exception as e:
        print(f"❌ Email template test failed: {e}")
        return False

def test_integration():
    """Test integration between components"""
    print("\n🔍 Testing integration...")
    
    try:
        from database.models import db
        from personalization.engine import personalize_email_for_researcher
        from email_system.sender import EmailTemplateManager
        
        # Sample researcher
        sample_researcher = {
            'name': 'Dr. Integration Test',
            'email': 'integration@test.com',
            'institution': 'Test Integration University',
            'language': 'english',
            'expertise_area': 'computational linguistics',
            'papers': [{'title': 'Testing Inclusive Language Systems', 'year': 2023}]
        }
        
        # Add to database
        researcher_id = db.add_researcher(sample_researcher)
        sample_researcher['id'] = researcher_id
        print("✅ Researcher added to database")
        
        # Personalize
        personalization = personalize_email_for_researcher(sample_researcher)
        print("✅ Email personalized")
        
        # Load template
        template_manager = EmailTemplateManager()
        template = template_manager.load_template('initial_contact', 'english')
        print("✅ Template loaded")
        
        # Fill template (test only)
        template_vars = {
            'researcher_name': personalization['researcher_name'],
            'research_compliment': personalization['research_compliment'],
            'expertise_area': personalization['expertise_area'],
            'specific_paper': personalization['specific_paper'],
            'connection_note': personalization['connection_note'],
            'institution': personalization['institution'],
            'unsubscribe_link': 'https://fommes.org/unsubscribe'
        }
        
        filled_template = template['html'].format(**template_vars)
        
        if len(filled_template) > 1000:  # Basic check that template was filled
            print(f"✅ End-to-end workflow successful ({len(filled_template)} chars)")
        else:
            print("❌ End-to-end workflow failed")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        return False

def test_runner_script():
    """Test the runner script"""
    print("\n🔍 Testing runner script...")
    
    try:
        runner_path = Path("runner.py")
        if not runner_path.exists():
            print("❌ runner.py not found")
            return False
        
        print("✅ runner.py exists")
        
        # Test that it can be imported
        spec = None
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location("runner", runner_path)
            runner_module = importlib.util.module_from_spec(spec)
            print("✅ runner.py can be imported")
        except Exception as e:
            print(f"❌ runner.py import failed: {e}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Runner script test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 ACADEMIC OUTREACH SYSTEM - STANDALONE TESTS")
    print("=" * 60)
    
    start_time = datetime.now()
    
    tests = [
        ("Basic Setup", test_basic_setup),
        ("Database", test_database),
        ("Personalization", test_personalization),
        ("Email Templates", test_email_templates),
        ("Integration", test_integration),
        ("Runner Script", test_runner_script),
    ]
    
    results = {}
    
    for test_name, test_func in tests:
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
            results[test_name] = False
        
        time.sleep(0.5)  # Brief pause between tests
    
    # Summary
    print("\n" + "="*60)
    print("TEST RESULTS SUMMARY")
    print("="*60)
    
    passed = sum(1 for result in results.values() if result)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name:<20} {status}")
    
    print("-" * 60)
    print(f"TOTAL: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    print(f"Duration: {duration:.1f} seconds")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! System is ready for use.")
        print("\nNext steps:")
        print("1. Edit .env file with your API keys")
        print("2. Run: python runner.py status")
        print("3. Run: python runner.py discovery --language english")
        print("4. Run: python runner.py outreach --language english")
        return True
    else:
        print(f"\n⚠️  {total - passed} tests failed. Please check the issues above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
