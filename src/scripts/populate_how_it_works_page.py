# src/scripts/populate_how_it_works_page.py
# scripts/populate_how_it_works_page.py
from wagtail.models import Page
from main.pages.platform import PlatformPage

page = PlatformPage.objects.get(id=120)
page.title = "How It Works"
page.intro = "Language changes when people want it to change. Here's how we create that want."

page.sections = [
    # Introduction - The Philosophy
    ('headline', {
        'heading': 'The Philosophy',
        'sub_heading': 'Organic innovation vs. imposed change',
        'intro': 'Language changes when people want it to change. History shows that imposed language changes fail, while organic innovations succeed when they serve real needs.\n\nJust as people\'s need to document their lives pushed phone companies to develop high-quality cameras and selfie technology (innovations nobody mandated), language changes when enough users experiment with better ways to communicate. The breakthrough comes when critical mass is reached—when enough people engage simultaneously that successful innovations spread naturally.\n\nWe don\'t fight this—we harness it.',
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
        'icon': {'icon_name': ''},
        'dark_background': False,
    }),
    
    # The 4-Stage Path
    ('icon_bullets', {
        'heading': 'The 4-Stage Path',
        'sub_heading': 'From tools to mass adoption',
        'intro': 'Here\'s how gender-free language moves from niche to mainstream.',
        'icon_bullets': [
            {
                'icon': {'icon_name': 'HiWrenchScrewdriver'},
                'heading': 'Stage 1: Tools + Communities (Year 1-2)',
                'description': '**Target:** Early adopters, progressive communities\n\n**Strategy:** Build excellent tools, create viral content\n\n**What happens:** We develop AI-powered, gamified tools that make gender-free language easy and rewarding. Early adopters and content creators begin using and showcasing these tools. Quality over quantity—we focus on creating tools people genuinely want to use.\n\n**Metric:** Tool adoption, content quality, community engagement',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiArrowTrendingUp'},
                'heading': 'Stage 2: Viral Spread (Year 2-3)',
                'description': '**Target:** Social media users, content creators\n\n**Strategy:** Influencers showcase benefits, content goes viral\n\n**What happens:** Content spreads through social networks, reaching millions organically. Influencers demonstrate how gender-free language improves communication and reduces conflict. The message isn\'t "change because it\'s right" but "change because it works better."\n\n**Metric:** Exponential reach, social media engagement, media coverage',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiBuildingLibrary'},
                'heading': 'Stage 3: Political & Educational Adoption (Year 3-5)',
                'description': '**Target:** Institutions, schools, media, policy makers\n\n**Strategy:** Critical mass forces institutional response\n\n**What happens:** When enough people use gender-free language, institutions can no longer ignore it. Schools integrate it into curricula. Media outlets adopt it in style guides. Politicians use it to connect with younger audiences. This isn\'t imposed from above—it\'s a response to grassroots adoption.\n\n**Metric:** Policy changes, curriculum integration, institutional adoption',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiCheckCircle'},
                'heading': 'Stage 4: Mainstream Adoption (Year 5+)',
                'description': '**Target:** General population\n\n**Strategy:** It\'s now the default, old system feels outdated\n\n**What happens:** Gender-free language is normalized. Using gendered language starts to feel as outdated as calling a computer operator instead of sending an email. New generations grow up with gender-free language as the standard. The change is complete and irreversible.\n\n**Metric:** Ubiquity, generational shift, cultural normalization',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
        ],
    }),
    
    # Why This Path Works
    ('highlight', {
        'heading': 'Why This Path Works',
        'sub_heading': 'People embrace innovations that improve their lives',
        'intro': 'This isn\'t wishful thinking—it\'s how language has always evolved.\n\n**Historical precedent:** Every successful language change happened this way. Slang becomes mainstream. Technical jargon enters common speech. New words emerge to describe new realities. Nobody mandated these changes—people adopted them because they were useful.\n\n**Key insight:** People resist imposed change but embrace innovations that improve their lives. When communities create their own solutions, those solutions reflect actual needs and cultural contexts, making them sustainable.\n\n**Our role:** We don\'t tell people how to speak. We motivate critical mass experimentation by helping people understand both the problems they face and the potential for better communication. Once enough people are engaged, the solutions emerge organically and spread through natural adoption patterns.\n\n**The breakthrough:** When critical mass experiments, sustainable change follows.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # What Makes This Different
    ('highlight', {
        'heading': 'What Makes This Different',
        'sub_heading': 'Bottom-up adoption, not top-down mandates',
        'intro': 'Traditional approaches have failed for decades. Here\'s why ours works:\n\n**Traditional approach:**\n- Language academies dictate rules\n- Governments mandate usage\n- People resist and ignore\n- Change fails\n\n**Our approach:**\n- Tools make gender-free language easy\n- Influencers show personal benefits\n- People choose to adopt\n- Critical mass creates momentum\n- Institutions follow (not lead)\n- Change succeeds\n\n**The difference:** We work with human nature, not against it. We make adoption beneficial, not obligatory. We create desire for change, not resentment of it.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Final CTA Section
    ('standalone_cta', {
        'heading': 'Be Part of the Movement',
        'sub_heading': '',
        'intro': 'We\'re at Stage 1—building tools and communities. This is when your contribution matters most. Join us and help create the critical mass that makes gender-free language inevitable.',
        'cta': {'text': 'Join Now', 'cta_page': None, 'cta_url': '/en/about/join-us/'},
        'button_style': 'primary',
    }),
]

revision = page.save_revision()
revision.publish()
page.save()

print(f"✅ Successfully populated '{page.title}' (ID: {page.id})")
print(f"   URL: {page.url}")
print(f"   Sections: {len(page.sections)} blocks")