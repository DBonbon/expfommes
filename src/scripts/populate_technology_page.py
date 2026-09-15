# src/scripts/populate_technology_page.py
# scripts/populate_technology_page.py
from wagtail.models import Page
from main.pages.platform import PlatformPage

page = PlatformPage.objects.get(id=124)
page.title = "Technology + Innovation"
page.intro = "Feminist language was stuck in academic circles for decades. We bring it to the future."

page.sections = [
    # Introduction
    ('headline', {
        'heading': '',
        'sub_heading': '',
        'intro': 'For decades, gender-free language existed only in academic papers and activist circles. Complex. Inaccessible. Stagnant.\n\nWe inject technology and innovation into this neglected niche. AI tools, gamification, influencer networks, viral-ready content. We make it future-proof.\n\nTechnology accelerates what would take decades into years.',
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
        'icon': {'icon_name': ''},
        'dark_background': False,
    }),
    
    # Section 1: The Old Niche
    ('highlight', {
        'heading': 'The Old Niche',
        'sub_heading': 'Why feminist language stayed marginal',
        'intro': 'Gender-free language has existed in academic and activist circles since the 1970s. So why didn\'t it spread?\n\n**The problems:**\n\n**Academic isolation** - Feminist linguistics remained confined to university departments. Complex theoretical frameworks. Jargon-heavy papers. Inaccessible to ordinary language users.\n\n**No practical tools** - Scholars could analyze gendered language, but offered no easy way for people to actually use gender-free alternatives in daily life.\n\n**Limited reach** - Academic journals and activist pamphlets reached hundreds or thousands. Not the millions needed for critical mass.\n\n**Slow iteration** - Academic publishing cycles take years. By the time a paper on language innovation appeared, the language had already evolved.\n\n**Defensive posture** - Much energy spent defending the concept against critics, little spent making it attractive to potential adopters.\n\n**The result:** Decades of important work that never escaped the ivory tower. Brilliant insights that never reached the people who could use them.\n\nNot because the ideas were wrong. Because the delivery mechanism was inadequate.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 2: Technology as Accelerator
    ('highlight', {
        'heading': 'Technology as Accelerator',
        'sub_heading': 'Modern tools for rapid adoption',
        'intro': 'We bring feminist language into the digital age with tools designed for viral spread and mass adoption.\n\n**AI-powered assistance:**\n\n- Real-time suggestions as you write\n- Context-aware alternatives to gendered terms\n- Learning systems that adapt to your style\n- Translation tools that maintain gender-neutrality across languages\n\n**Gamification:**\n\n- Make learning gender-free language fun, not tedious\n- Reward experimentation and innovation\n- Create friendly competition that drives engagement\n- Turn language exploration into an enjoyable experience\n\n**Influencer networks:**\n\n- Connect content creators with tools and audiences\n- Amplify successful innovations across communities\n- Create role models for gender-free communication\n- Build credibility through authentic demonstration\n\n**Viral-ready content:**\n\n- Interactive media that spreads organically\n- Shareable formats optimized for social platforms\n- Emotional resonance that motivates sharing\n- Low barrier to entry for both creators and consumers\n\n**The transformation:** From academic papers read by hundreds to viral content reaching millions. From theoretical frameworks to practical tools anyone can use. From slow academic cycles to rapid iteration and feedback.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 3: Future-Proof Infrastructure
    ('highlight', {
        'heading': 'Future-Proof Infrastructure',
        'sub_heading': 'Built to last decades, not years',
        'intro': 'Technology accelerates adoption—but only if the infrastructure is solid. We build on foundations that will last.\n\n**Why our technology is future-proof:**\n\n**Enterprise-grade foundation** - Built with Wagtail and Django, used by NASA, Google, and major institutions worldwide. Not a startup experiment—proven technology with decades of development.\n\n**Open standards** - No proprietary formats or vendor lock-in. Your content works everywhere, forever. Export it, move it, own it completely.\n\n**Community-supported** - Active global developer community means continuous improvement, security patches, and long-term viability. Not dependent on one company\'s survival.\n\n**Scalable architecture** - Handles 10 users or 10 million without breaking. Infrastructure that grows with adoption, not a prototype that collapses under success.\n\n**Modern web standards** - Built on technologies that will remain relevant for decades. When the web evolves, our platform evolves with it.\n\n**API-first design** - Integrate with any tool, any platform, any future innovation. Extensible by design, not locked into today\'s assumptions.\n\n**The guarantee:** Your work today remains accessible tomorrow. The platform supporting gender-free language won\'t disappear when a startup runs out of funding or a trend fades.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 4: Why Tech Makes It Inevitable
    ('highlight', {
        'heading': 'Why Tech Makes It Inevitable',
        'sub_heading': 'Acceleration changes everything',
        'intro': 'Technology doesn\'t just make gender-free language easier—it makes it unstoppable.\n\n**The acceleration effect:**\n\n**Reach multiplies** - Academic papers reached hundreds. Viral content reaches millions. One successful innovation can spread globally in days, not decades.\n\n**Feedback speeds up** - Academic publishing: years between idea and response. Digital platforms: instant feedback, rapid iteration, continuous improvement.\n\n**Barriers disappear** - Learning gender-free language required university courses or activist groups. Now: access from any device, anywhere, anytime, for free.\n\n**Quality improves** - With millions of users experimenting, the best solutions emerge quickly. Darwinian selection at internet speed.\n\n**Network effects compound** - Each new user makes the platform more valuable for everyone. More content, more innovations, more momentum.\n\n**The comparison:**\n\n- **Without technology:** Academic movement, slow spread, limited reach, decades to critical mass\n- **With technology:** Viral movement, rapid spread, global reach, years to critical mass\n\nTechnology doesn\'t change whether gender-free language will succeed. It changes when. From "maybe in your grandchildren\'s lifetime" to "definitely in yours."',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 5: Innovation at Scale
    ('highlight', {
        'heading': 'Innovation at Scale',
        'sub_heading': 'When millions experiment, breakthroughs emerge',
        'intro': 'Technology enables something impossible in the academic era: mass experimentation.\n\n**The power of scale:**\n\nWhen 100 academics experiment with gender-free language, you get 100 approaches—mostly similar, reflecting academic training and constraints.\n\nWhen 100,000 users experiment, you get innovations academics never imagined. Different languages, different cultures, different contexts, different needs.\n\nWhen 10 million users experiment, the best solutions become obvious. What works spreads. What doesn\'t, disappears. Natural selection at massive scale.\n\n**Examples of emergence:**\n\n- A gamer develops shorthand that spreads through gaming communities\n- A translator finds elegant solutions for gender-neutral pronouns\n- A poet creates beautiful alternatives that inspire others\n- A teacher develops techniques that work with children\n- A business discovers approaches that sound professional\n\nNo central authority could design this diversity. But given the tools and the freedom, users will.\n\n**Our role:** Provide the platform. Enable the experimentation. Amplify what works. Get out of the way and let innovation happen.\n\nThis is how technology transforms a niche academic concept into a global linguistic revolution.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Final CTA Section
    ('standalone_cta', {
        'heading': 'Be Part of the Innovation',
        'sub_heading': '',
        'intro': 'We\'ve built the infrastructure. We\'ve created the tools. Now we need innovators, experimenters, and early adopters to make gender-free language unstoppable. Join us.',
        'cta': {'text': 'Start Innovating', 'cta_page': None, 'cta_url': '/en/about/join-us/'},
        'button_style': 'primary',
    }),
]

revision = page.save_revision()
revision.publish()
page.save()

print(f"✅ Successfully populated '{page.title}' (ID: {page.id})")
print(f"   URL: {page.url}")
print(f"   Sections: {len(page.sections)} blocks")