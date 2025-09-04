#!/usr/bin/env python
"""
Script to add Join Us content to the About page
Run with: python manage.py shell < scripts/create_joinus.py
"""

import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'teki.settings.dev')
django.setup()

from main.pages.about import AboutPage
from wagtail.models import Page

def create_joinus_content():
    """Add Join Us section to the About page"""
    
    # Get the first live About page
    try:
        about_page = AboutPage.objects.filter(live=True).first()
        
        if not about_page:
            print("No live About page found. Please create an About page first.")
            return
            
        print(f"Found About page: {about_page.title} (ID: {about_page.id})")
        print(f"URL: {about_page.url}")
        print(f"Parent: {about_page.get_parent().title}")
    except Exception as e:
        print(f"Error finding About page: {e}")
        return
    
    # Prepare the Join Us block data
    join_us_data = {
        'type': 'join_us',
        'value': {
            'heading': 'Join the Fumanist Movement',
            'intro': 'Create your free account and start building a more inclusive linguistic future. Connect with a global community of creators, scholars, and change-makers.',
            
            # Benefits section
            'benefits_title': 'What You Get',
            'benefits': [
                {
                    'title': 'Free Personal Blog',
                    'description': 'Create your own blog with custom domain options to share your fumanist perspectives and ideas.'
                },
                {
                    'title': 'Collaborative Workspace',
                    'description': 'Work together on group projects and initiatives with our built-in collaboration tools.'
                },
                {
                    'title': 'Language Resources',
                    'description': 'Access comprehensive fumanist language guides, dictionaries, and educational materials.'
                },
                {
                    'title': 'Community Forums',
                    'description': 'Join discussion groups and connect with like-minded individuals from around the world.'
                },
                {
                    'title': 'Publishing Platform',
                    'description': 'Share your research, articles, and creative works with our publishing tools.'
                },
                {
                    'title': 'Global Network',
                    'description': 'Network with scholars, creators, and activists in the fumanist language community.'
                },
                {
                    'title': 'Creative Apps',
                    'description': 'Experiment with language using our interactive tools and creative applications.'
                },
                {
                    'title': 'Free Infrastructure',
                    'description': 'Enjoy free hosting, technical support, and platform maintenance.'
                }
            ],
            
            # CTA section
            'cta_title': 'Get Started',
            'cta_description': 'Ready to join our community? Create your free account and start your fumanist journey today.',
            'cta': {
                'text': 'Join Fommes',
                'cta_url': '/register',  # You can change this to the actual registration URL
                'cta_page': None
            },
            
            # FAQ section
            'faq_title': 'Getting Started Guide & FAQ',
            'faqs': [
                {
                    'question': '🌟 What happens after I register?',
                    'answer': 'Once you create your account, you\'ll receive a welcome email with your login credentials. You can immediately access your dashboard where you can set up your blog, join communities, and start exploring our collaborative tools.'
                },
                {
                    'question': '📝 How do I start my blog?',
                    'answer': 'After logging in, go to "My Blog" in your dashboard. Choose a blog name and design template. Our intuitive editor makes it easy to write and publish your first post about fumanist language or any topic you\'re passionate about.'
                },
                {
                    'question': '👥 How can I create or join groups?',
                    'answer': 'Visit the "Communities" section to browse existing groups by topic, language, or region. To create a new group, click "Create Community," choose your focus area, and invite others to join your initiative.'
                },
                {
                    'question': '🤝 What collaboration tools are available?',
                    'answer': 'Our platform includes shared document editing, project management tools, discussion forums, and real-time messaging. Perfect for co-authoring research, organizing events, or developing fumanist language resources together.'
                },
                {
                    'question': '🌍 Can I use Fommes in different languages?',
                    'answer': 'Yes! Fommes is multilingual and supports fumanist language development in various linguistic contexts. You can create content in your preferred language and connect with speakers from around the world.'
                },
                {
                    'question': '📚 Where can I learn more about fumanist language?',
                    'answer': 'Your dashboard includes a "Resources" section with guides, examples, and research materials. You can also join our "Newcomers" group where experienced community members share tips and answer questions.'
                },
                {
                    'question': '💡 How do I customize my profile and blog?',
                    'answer': 'Go to "Profile Settings" to upload your photo, write your bio, and set your interests. For your blog, use the "Customize" option to choose themes, add widgets, and create custom pages that reflect your fumanist perspective.'
                }
            ]
        }
    }
    
    # Check if Join Us block already exists
    existing_join_us = False
    for block in about_page.body:
        if block.block_type == 'join_us':
            existing_join_us = True
            break
    
    if existing_join_us:
        print("Join Us section already exists in About page. Skipping...")
        return
    
    # Add the Join Us block to the About page
    from wagtail.blocks.stream_block import StreamBlockValidationError
    
    try:
        # Get existing body content
        current_body = list(about_page.body.raw_data) if about_page.body.raw_data else []
        
        # Add the new Join Us block
        current_body.append({
            'type': 'join_us',
            'value': join_us_data['value']
        })
        
        # Update the body with new content
        about_page.body = current_body
        
        # Save the page
        about_page.save()
        
        print("✅ Successfully added Join Us section to About page!")
        print(f"Added {len(join_us_data['value']['benefits'])} benefits")
        print(f"Added {len(join_us_data['value']['faqs'])} FAQ items")
        print("\nYou can now view the About page in the Wagtail admin or frontend.")
        
    except Exception as e:
        print(f"Error adding Join Us section: {e}")
        return

if __name__ == '__main__':
    create_joinus_content()
