# scripts/populate_why_it_works_hub_page.py
from wagtail.models import Page
from main.pages.platform import PlatformPage

page = PlatformPage.objects.get(id=128)
page.title = "Why It Works"
page.intro = "Five strategic pillars make gender-free language not a matter of if, but when"

page.sections = [
    # Introduction
    ('headline', {
        'heading': '',
        'sub_heading': '',
        'intro': 'Gender-free language isn\'t a hopeful aspiration—it\'s an inevitable outcome. Here are the five strategic pillars that make it unstoppable.',
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
        'icon': {'icon_name': ''},
        'dark_background': False,
    }),
    
    # The 5 Strategic Pillars
    ('icon_bullets', {
        'heading': 'Five Strategic Pillars',
        'sub_heading': '',
        'intro': '',
        'icon_bullets': [
            {
                'icon': {'icon_name': 'HiArrowPath'},
                'heading': 'Reverse the Perspective',
                'description': 'Instead of language academies telling people how to speak, we make people the language academy. Our tools and influencers show why gender-free language benefits everyone. Motivation, not oppression. An organic design that makes gender-free language not a matter of if, but when.',
                'cta': {'text': 'Learn More', 'cta_page': None, 'cta_url': '/en/about/why-it-works/reverse/'}
            },
            {
                'icon': {'icon_name': 'HiSparkles'},
                'heading': 'Natural Evolution',
                'description': 'Language changes when people want it to change. We don\'t fight this—we harness it. Our tools make gender-free language easy, viral, and rewarding to adopt. History shows that imposed language changes fail, while organic innovations succeed when they serve real needs.',
                'cta': {'text': 'Learn More', 'cta_page': None, 'cta_url': '/en/about/why-it-works/evolution/'}
            },
            {
                'icon': {'icon_name': 'HiRocketLaunch'},
                'heading': 'Technology + Innovation',
                'description': 'Feminist language has been stuck in academic circles for decades. We bring innovation: AI tools, gamification, influencer networks, viral-ready content. We make it future-proof. Technology accelerates what would naturally take decades into years.',
                'cta': {'text': 'Learn More', 'cta_page': None, 'cta_url': '/en/about/why-it-works/technology/'}
            },
            {
                'icon': {'icon_name': 'HiLightBulb'},
                'heading': 'Self-Interest Drives Adoption',
                'description': 'People won\'t adopt gender-free language because they care about equality—they\'ll adopt it because it serves them. Our influencers show exactly this: how it improves not just language and communication, but life quality. Better connections. Less conflict. More opportunities.',
                'cta': {'text': 'Learn More', 'cta_page': None, 'cta_url': '/en/about/why-it-works/self-interest/'}
            },
            {
                'icon': {'icon_name': 'HiScale'},
                'heading': 'The Real Question',
                'description': 'We don\'t ask: "Do you want to change your language?" We ask: "Are women really equal?" That\'s the real question. And once people see the contradiction between stated values and linguistic reality, the rest follows naturally.',
                'cta': {'text': 'Learn More', 'cta_page': None, 'cta_url': '/en/about/why-it-works/equality/'}
            },
        ],
    }),
    
    # Why These Pillars Work Together
    ('highlight', {
        'heading': 'Why These Pillars Work Together',
        'sub_heading': 'A comprehensive strategy for inevitable change',
        'intro': 'Each pillar reinforces the others, creating a system that\'s stronger than the sum of its parts.\n\n**The synergy:**\n\n- **Reverse the Perspective** creates the foundation—people lead, institutions follow\n- **Natural Evolution** provides the mechanism—organic adoption, not forced change\n- **Technology + Innovation** accelerates the process—years instead of decades\n- **Self-Interest** ensures adoption—people choose what benefits them\n- **The Real Question** exposes the contradiction—equality requires equal language\n\nTogether, these pillars create unstoppable momentum. Gender-free language becomes not just possible, but inevitable.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Final CTA Section
    ('standalone_cta', {
        'heading': 'Join the Inevitable',
        'sub_heading': '',
        'intro': 'This isn\'t about hoping for change—it\'s about creating the conditions that make change unstoppable. Be part of the movement that makes gender-free language the future.',
        'cta': {'text': 'Join the Movement', 'cta_page': None, 'cta_url': '/en/about/join-us/'},
        'button_style': 'primary',
    }),
]

revision = page.save_revision()
revision.publish()
page.save()

print(f"✅ Successfully populated '{page.title}' (ID: {page.id})")
print(f"   URL: {page.url}")
print(f"   Sections: {len(page.sections)} blocks")