# src/scripts/populate_evolution_page.py
# scripts/populate_evolution_page.py
from wagtail.models import Page
from main.pages.platform import PlatformPage

# Note: Need to find the correct page ID for evolution
# From your structure it should exist under why-it-works but ID wasn't shown
# Using a finder approach first
from wagtail.models import Locale

en_locale = Locale.objects.get(language_code='en')
try:
    page = PlatformPage.objects.get(locale=en_locale, slug='evolution')
    print(f"Found evolution page with ID: {page.id}")
except PlatformPage.DoesNotExist:
    print("ERROR: Evolution page not found. Please check the page slug and try again.")
    exit()

page.title = "Natural Evolution"
page.intro = "Language changes when people want it to change. We harness this, not fight it."

page.sections = [
    # Introduction
    ('headline', {
        'heading': '',
        'sub_heading': '',
        'intro': 'History proves it. Imposed language changes fail. Organic innovations succeed when they serve real needs.\n\nWe don\'t fight natural evolution—we harness it. Our tools make gender-free language easy, viral, and rewarding to adopt.',
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
        'icon': {'icon_name': ''},
        'dark_background': False,
    }),
    
    # Section 1: How Language Actually Evolves
    ('highlight', {
        'heading': 'How Language Actually Evolves',
        'sub_heading': 'The pattern that repeats throughout history',
        'intro': 'Language doesn\'t change because authorities decree it. It changes when enough people find new ways of speaking more useful than old ways.\n\n**The natural pattern:**\n\n1. **A need emerges** - People encounter situations their current language doesn\'t handle well\n2. **Individuals experiment** - Creative users try new words, phrases, or structures\n3. **Useful innovations spread** - If something works better, people adopt it\n4. **Critical mass forms** - Enough people use the innovation that it becomes normal\n5. **Institutions codify** - Dictionaries, grammar books, and schools document what\'s already happening\n\nNotice: Institutions come last, not first. They document change, they don\'t create it.\n\n**The key insight:** Language evolves to serve its users. When an innovation makes communication easier, clearer, or more effective, people adopt it voluntarily. No mandate needed.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 2: Historical Proof - Language Enabled Social Change
    ('highlight', {
        'heading': 'Historical Proof',
        'sub_heading': 'Language change enabled social progress',
        'intro': 'Every major social advance required language to evolve first. You can\'t think about concepts you don\'t have words for.\n\n**Examples of language enabling change:**\n\n**"Domestic violence" (1958)** - Before this term existed, society treated violence against women in the home as a private matter. Creating the term made the problem visible and actionable. Law enforcement and support services followed the language.\n\n**Removing "hysteria" from medical diagnosis (2016)** - For over a century, women\'s medical complaints were dismissed as "hysteria"—a condition attributed to their "unstable female nature." Removing this term from medical literature saved lives by forcing doctors to take women\'s symptoms seriously.\n\n**"Men control themselves" (1980s)** - Shifting from "women tempt men beyond control" to "men are responsible for their actions" fundamentally changed how society viewed sexual assault. The language shift preceded legal reforms.\n\n**Women\'s legal equality (early 1900s)** - The concept "women are equal under law" had to exist in language before it could exist in practice. Once the words were there, voting rights and equal protection followed.\n\n**"Equal de facto, not just on paper"** - Creating this distinction—between formal equality and real equality—forced society to address workplace discrimination, pay gaps, and systemic barriers.\n\n**"Equal parenting obligations"** - Replacing "mothers care for children" with "parents share responsibility" enabled paternity leave, shared custody, and dual-career families.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 3: Language Creates What's Thinkable
    ('highlight', {
        'heading': 'Language Creates What\'s Thinkable',
        'sub_heading': 'Without words, concepts don\'t exist',
        'intro': 'This goes beyond social issues. Language defines the boundaries of human thought and action.\n\n**Technology:** If every computer, mobile phone, and laptop is just called a "book," technology cannot advance. We need specific words to think about specific innovations. "Smartphone" as a concept enabled smartphone development.\n\n**Medicine:** In a society where every illness is just "a cold," no one can develop treatments for cancer, Alzheimer\'s, or diabetes. Naming diseases precisely is the first step to curing them.\n\n**Environment:** Without the concepts "pollution," "ecology," and "climate change," no environmental action would be possible. The language created the ability to think about and address these challenges.\n\n**Labor rights:** When working 90 hours a week was called "freedom of contract," workers had no recourse. Calling it "exploitation" and "slavery" enabled labor protections. The U.S. Supreme Court\'s shift on this issue started with a shift in language.\n\n**Civil rights:** The transformation from acceptable slurs to recognized hate speech didn\'t start with laws—it started with language. Changing what words mean changed what behavior society would tolerate.\n\n**The pattern:** Language doesn\'t just describe reality—it creates the categories through which we understand and act on reality.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 4: Why Organic Change Succeeds
    ('highlight', {
        'heading': 'Why Organic Change Succeeds',
        'sub_heading': 'And why mandated change fails',
        'intro': 'The difference between lasting change and temporary compliance comes down to one thing: does it serve users\' needs?\n\n**Organic change succeeds because:**\n\n- **It solves real problems** - People adopt innovations that make their lives easier\n- **It respects context** - Solutions emerge that fit specific linguistic and cultural situations\n- **It builds on itself** - Each successful innovation makes the next one easier\n- **It creates advocates** - Users who benefit become enthusiastic promoters\n- **It\'s irreversible** - Once people experience the benefits, they don\'t want to go back\n\n**Mandated change fails because:**\n\n- **It solves experts\' problems, not users\'** - The "solution" may not address real communication needs\n- **It ignores context** - One-size-fits-all approaches don\'t work for diverse communities\n- **It creates resentment** - Being told what to do triggers resistance\n- **It requires enforcement** - Without constant pressure, people revert to what works\n- **It\'s temporary** - The moment enforcement stops, the change disappears\n\n**Our strategy:** Create the conditions for organic change. Provide tools. Show benefits. Let users experiment. Amplify what works. Let nature take its course.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 5: The Smartphone Camera Model
    ('highlight', {
        'heading': 'The Smartphone Camera Model',
        'sub_heading': 'How user need drives innovation',
        'intro': 'Nobody mandated that phones should have high-quality cameras. No government required selfie technology. No academy prescribed it.\n\nHere\'s what happened:\n\n1. People wanted to document their lives\n2. They started using phones as cameras (even though early quality was terrible)\n3. Phone companies noticed and improved camera technology\n4. Better cameras made phones more valuable\n5. This created a feedback loop of improvement\n6. Now phone cameras rival professional equipment\n\n**The result:** A technology revolution driven entirely by user need, not institutional mandate.\n\n**Our approach is identical:**\n\n1. People want clearer, less conflictual communication\n2. We provide tools that make gender-free language easy\n3. Early adopters show others the benefits\n4. More users create more innovations\n5. This creates a feedback loop of improvement\n6. Eventually, gender-free language becomes the standard\n\n**The parallel is exact:** User need + good tools + natural spread = inevitable adoption.\n\nWe don\'t fight nature. We harness it.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Final CTA Section
    ('standalone_cta', {
        'heading': 'Join the Natural Evolution',
        'sub_heading': '',
        'intro': 'Language is evolving right now. The question isn\'t whether it will change—it\'s whether you\'ll be part of shaping that change. Join the organic movement that\'s making gender-free language the future.',
        'cta': {'text': 'Be Part of the Evolution', 'cta_page': None, 'cta_url': '/en/about/join-us/'},
        'button_style': 'primary',
    }),
]

revision = page.save_revision()
revision.publish()
page.save()

print(f"✅ Successfully populated '{page.title}' (ID: {page.id})")
print(f"   URL: {page.url}")
print(f"   Sections: {len(page.sections)} blocks")