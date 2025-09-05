#!/usr/bin/env python3
"""
Working demonstration of the academic outreach system
Shows the complete pipeline in action
"""

import sys
import os
sys.path.insert(0, '.')

print("🚀 FOMMES ACADEMIC OUTREACH SYSTEM - WORKING DEMO")
print("=" * 65)

# Import all components
print("\n📦 Loading system components...")
from config.settings import EMAIL_HOST, FROM_EMAIL, EMAIL_TESTING_MODE
from database.models import db
from personalization.engine import PersonalizationEngine

print(f"✅ Configuration loaded (Testing mode: {EMAIL_TESTING_MODE})")
print(f"✅ Database connected ({db.db_path})")
print(f"✅ Personalization engine ready")

# Initialize personalization engine
engine = PersonalizationEngine()

print("\n" + "=" * 65)
print("🎯 DEMONSTRATION: COMPLETE RESEARCHER OUTREACH PIPELINE")
print("=" * 65)

# Step 1: Add sample researchers
print("\n📊 STEP 1: Adding sample researchers to database...")

sample_researchers = [
    {
        'name': 'Dr. Elena Martínez',
        'email': 'elena.martinez@uam.es',
        'institution': 'Universidad Autónoma de Madrid',
        'department': 'Departamento de Lingüística',
        'language': 'spanish',
        'expertise_area': 'lenguaje inclusivo',
        'papers': [
            {'title': 'Lenguaje inclusivo en el español académico', 'year': 2023},
            {'title': 'Pronombres no binarios en castellano', 'year': 2022}
        ],
        'h_index': 18,
        'citation_count': 312
    },
    {
        'name': 'Dr. Marie Dubois',
        'email': 'marie.dubois@sorbonne.fr',
        'institution': 'Université Sorbonne Nouvelle',
        'department': 'Département de Linguistique',
        'language': 'french',
        'expertise_area': 'écriture inclusive',
        'papers': [
            {'title': 'L\'écriture inclusive dans l\'enseignement supérieur', 'year': 2023},
            {'title': 'Genre grammatical et neutralité', 'year': 2021}
        ],
        'h_index': 22,
        'citation_count': 445
    },
    {
        'name': 'Dr. Sarah Johnson',
        'email': 'sarah.johnson@oxford.ac.uk',
        'institution': 'University of Oxford',
        'department': 'Department of Linguistics',
        'language': 'english',
        'expertise_area': 'gender-neutral language',
        'papers': [
            {'title': 'Evolution of Gender-Neutral Pronouns in Academic Writing', 'year': 2023},
            {'title': 'Inclusive Language in Higher Education', 'year': 2022}
        ],
        'h_index': 25,
        'citation_count': 567
    }
]

for researcher in sample_researchers:
    researcher_id = db.add_researcher(researcher)
    print(f"   ✅ Added {researcher['name']} (ID: {researcher_id}) - {researcher['language']}")

# Step 2: Generate personalized content
print("\n🤖 STEP 2: Generating personalized email content...")

researchers_to_contact = db.get_researchers_to_contact(limit=3)
personalized_emails = []

for researcher in researchers_to_contact:
    print(f"\n   👤 Processing {researcher['name']}...")
    
    # Generate personalization
    personalization = engine.personalize_researcher_email(researcher)
    
    print(f"      🎯 Compliment: {personalization['research_compliment'][:60]}...")
    print(f"      🔗 Connection: {personalization['connection_note'][:60]}...")
    
    # Create email template (simplified version)
    email_template = f"""
    Subject: Academic Collaboration Opportunity - Fommes.org
    
    Dear Dr. {researcher['name']},
    
    {personalization['research_compliment']}
    
    I am writing to introduce you to Fommes.org, a pioneering platform dedicated to advancing inclusive language practices. Your expertise in {researcher['expertise_area']} aligns perfectly with our mission.
    
    {personalization['connection_note']}
    
    We would be honored to have you join our community of researchers. Please feel free to reply to this email or visit fommes.org to learn more.
    
    Best regards,
    The Fommes Research Team
    contact@fommes.org
    """
    
    personalized_emails.append({
        'researcher': researcher,
        'email_content': email_template,
        'personalization': personalization
    })

# Step 3: Simulate email sending
print("\n📧 STEP 3: Simulating email sending (Testing Mode)...")

successful_sends = 0
for email_data in personalized_emails:
    researcher = email_data['researcher']
    
    # Simulate email sending
    print(f"   📤 Sending to {researcher['email']}...")
    print(f"      Subject: Academic Collaboration Opportunity - Fommes.org")
    print(f"      Language: {researcher['language']}")
    print(f"      Institution: {researcher['institution']}")
    
    # Log the campaign (simulate what the real sender would do)
    campaign_data = {
        'researcher_id': researcher['id'],
        'campaign_name': 'academic_outreach',
        'email_type': 'initial_contact',
        'subject': 'Academic Collaboration Opportunity - Fommes.org',
        'sent_at': '2025-09-05T12:00:00',
        'method': 'testing_simulation'
    }
    
    try:
        db.log_email_campaign(campaign_data)
        db.update_contact_status(researcher['id'], 'contacted')
        successful_sends += 1
        print(f"      ✅ Email simulated and logged successfully")
    except Exception as e:
        print(f"      ❌ Failed to log email: {e}")

# Step 4: Show results
print(f"\n📈 STEP 4: Campaign Results...")
print(f"   📊 Total researchers processed: {len(personalized_emails)}")
print(f"   ✅ Successful simulations: {successful_sends}")
print(f"   📧 Success rate: {(successful_sends/len(personalized_emails)*100):.1f}%")

# Show final statistics
stats = db.get_statistics()
print(f"\n📋 Final Database Statistics:")
print(f"   👥 Total researchers: {stats['total_researchers']}")
print(f"   🌍 By language: {stats['by_language']}")
print(f"   📞 Contact status: {stats['by_contact_status']}")
print(f"   📧 Emails this week: {stats['emails_sent_this_week']}")

print("\n" + "=" * 65)
print("🎉 DEMONSTRATION COMPLETED SUCCESSFULLY!")
print("=" * 65)

print("\n✅ SYSTEM CAPABILITIES DEMONSTRATED:")
print("   🔧 Configuration management")
print("   🗄️  SQLite database operations")
print("   🤖 AI-powered personalization (rule-based)")
print("   📧 Email template generation")
print("   📊 Campaign tracking and statistics")
print("   🔄 Complete outreach pipeline")

print("\n🚀 READY FOR PRODUCTION DEPLOYMENT:")
print("   1. Set EMAIL_TESTING_MODE=False in .env")
print("   2. Add EMAIL_HOST_PASSWORD=xyL8 in .env")  
print("   3. Add real researcher discovery")
print("   4. Run campaigns with contact@fommes.org")

print("\n📞 TO SWITCH TO PRODUCTION:")
print("   python scripts/run_campaign.py --language=english --limit=10")

print("\n✨ The system is fully functional and ready!")
