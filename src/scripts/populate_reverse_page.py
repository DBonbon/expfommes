# src/scripts/populate_reverse_page.py
# scripts/populate_reverse_page.py
from wagtail.models import Page
from main.pages.platform import PlatformPage

page = PlatformPage.objects.get(id=122)
page.title = "Reverse the Perspective"
page.intro = "Make people the language academy, not institutions"

page.sections = [
    # Introduction
    ('headline', {
        'heading': '',
        'sub_heading': '',
        'intro': 'The old way failed. Our way works because it respects how people actually adopt change.\n\nInstead of language academies telling people how to speak, we make people the language academy. Instead of forcing change, our influencers show why gender-free language benefits everyone. Motivation, not oppression.',
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
        'icon': {'icon_name': ''},
        'dark_background': False,
    }),
    
    # Section 1: The Old Way (What Doesn't Work)
    ('highlight', {
        'heading': 'The Old Way',
        'sub_heading': 'Top-down mandates that people resist',
        'intro': 'For decades, the approach to gender-free language has been the same: experts and institutions tell people how they should speak.\n\n**The traditional approach:**\n\n- Language academies create new rules and grammar\n- Universities mandate usage in academic papers\n- Governments require it in official documents\n- Activists shame people for using gendered language\n- Media campaigns push moral arguments\n\n**The result:** People resist. They feel lectured. They see it as political correctness imposed from above. The harder institutions push, the more people push back.\n\n**Why it fails:** This approach treats language users as subjects to be corrected, not agents with their own needs and preferences. It fights human nature instead of working with it.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 2: Our Way (What Works)
    ('highlight', {
        'heading': 'Our Way',
        'sub_heading': 'Bottom-up choice that people embrace',
        'intro': 'We flip the entire dynamic. Instead of telling people what to do, we give them tools to experiment and discover what works for them.\n\n**Our approach:**\n\n- We provide excellent tools that make gender-free language easy\n- Influencers showcase the benefits through their own experience\n- People choose to adopt because it improves their communication\n- Communities create their own solutions that fit their contexts\n- Early adopters inspire others through example, not pressure\n- Institutions respond to grassroots adoption, not lead it\n\n**The result:** People feel empowered. They discover benefits firsthand. They become advocates because the change genuinely improves their lives.\n\n**Why it works:** This approach respects autonomy. It recognizes that language belongs to its users, not to experts or institutions. It works with human nature—people embrace what benefits them and resist what\'s imposed on them.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 3: The Power of Autonomy
    ('highlight', {
        'heading': 'The Power of Autonomy',
        'sub_heading': 'Why people-led change is sustainable',
        'intro': 'When people create their own solutions, those solutions stick.\n\n**Key insights:**\n\n- **Ownership matters** - People support what they help create. When communities develop their own approaches to gender-free language, they have investment in making it work.\n\n- **Context matters** - What works in academic English might not work in colloquial Spanish. When users lead, solutions reflect actual linguistic and cultural contexts.\n\n- **Motivation matters** - Imposed changes create resentment. Chosen changes create enthusiasm. The difference between compliance and commitment.\n\n- **Sustainability matters** - Top-down changes disappear when institutions stop enforcing them. Bottom-up changes persist because people genuinely prefer them.\n\n**The evidence:** Every lasting language change in history happened this way. Slang becomes mainstream. New words enter dictionaries. Grammar evolves. Always from users up, never from institutions down.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 4: You Decide How to Speak
    ('highlight', {
        'heading': 'You Decide How to Speak',
        'sub_heading': 'We provide motivation, you invent the change',
        'intro': 'We\'re not here to prescribe solutions or tell you the "correct" way to speak. That\'s not our role, and it wouldn\'t work even if we tried.\n\n**Our role:**\n\n- Show you the problems that biased language creates in your daily life\n- Provide tools that make experimentation easy and fun\n- Connect you with others who are exploring solutions\n- Amplify the innovations that work\n\n**Your role:**\n\n- Experiment with what feels natural to you\n- Adapt approaches to your context and community\n- Share what works and learn from others\n- Choose what improves your communication\n\n**The result:** When people understand how gender-free language serves their interests, they become open to change. They look for solutions. They create innovations. And because they chose it themselves, they stick with it.\n\nLanguage belongs to its users. We just make it easier for users to innovate.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Final CTA Section
    ('standalone_cta', {
        'heading': 'Be Part of the Solution',
        'sub_heading': '',
        'intro': 'Join a community where you\'re not told how to speak, but given tools to discover what works best. Your voice matters. Your innovations matter. Your choices create the future of language.',
        'cta': {'text': 'Join the Community', 'cta_page': None, 'cta_url': '/en/about/join-us/'},
        'button_style': 'primary',
    }),
]

revision = page.save_revision()
revision.publish()
page.save()

print(f"✅ Successfully populated '{page.title}' (ID: {page.id})")
print(f"   URL: {page.url}")
print(f"   Sections: {len(page.sections)} blocks")