# src/scripts/populate_self_interest_page.py
# scripts/populate_self_interest_page.py
from wagtail.models import Page
from main.pages.platform import PlatformPage

page = PlatformPage.objects.get(id=132)
page.title = "Self-Interest Drives Adoption"
page.intro = "People adopt what benefits them, not what's morally right"

page.sections = [
    # Introduction
    ('headline', {
        'heading': '',
        'sub_heading': '',
        'intro': 'People don\'t adopt gender-free language because they care about equality—they adopt it because it serves them.\n\nOur influencers show exactly this: how it improves not just language and communication, but life quality. Better connections. Less conflict. More opportunities.\n\nThis isn\'t cynicism. It\'s realism about how change actually happens.',
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
        'icon': {'icon_name': ''},
        'dark_background': False,
    }),
    
    # Section 1: Violence Reduction = Your Safety
    ('highlight', {
        'heading': 'Violence Reduction = Your Safety',
        'sub_heading': 'How gender-free language makes everyone safer',
        'intro': 'Biased language doesn\'t just reflect discrimination—it perpetuates violence. And violence against women doesn\'t stay contained. It spreads.\n\n**The chain of violence:**\n\n**Step 1: Language normalizes discrimination**\nWhen language treats women as secondary, inferior, or objects, it makes discrimination feel natural and acceptable.\n\n**Step 2: Discrimination enables violence**\nSocieties that linguistically devalue women experience higher rates of violence against women. The language creates permission.\n\n**Step 3: Violence against women breeds all violence**\nViolence against women is the most common form of violence globally. Children exposed to it are twice as likely to reproduce violence later in life—against anyone.\n\n**Step 4: Everyone suffers**\nCommunities with normalized gender-based violence see higher rates of all violence: domestic abuse, child abuse, general crime, political instability.\n\n**The evidence:**\n\n- Approximately 60,000 women are murdered by partners each year globally\n- Hundreds of millions live with trauma from violence and mutilation\n- Children exposed to domestic violence are 2x more likely to become violent themselves\n- Regions that tolerate domestic abuse see higher general crime rates\n- Where gender harassment is normalized, overall bullying and aggression increase\n- Societies that accept violence against women struggle with broader extremism\n\n**Your benefit from gender-free language:**\n\nReducing violence against women reduces ALL violence. More peace. More stability. More certainty. Safer communities for everyone—regardless of gender.\n\nThis isn\'t about moral duty. It\'s about living in a less violent world.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 2: Communication Clarity = Your Quality of Life
    ('highlight', {
        'heading': 'Communication Clarity = Your Quality of Life',
        'sub_heading': 'How biased language makes communication harder for everyone',
        'intro': 'Discriminatory language doesn\'t just harm its targets—it makes communication confusing, inefficient, and conflict-prone for everyone.\n\n**The problem with biased language:**\n\n**Hidden meanings** - Biased words imply rather than state facts. People must "read between the lines" instead of understanding directly. Exhausting and error-prone.\n\n**Ambiguity** - Terms like "mankind" or "manpower" leave unclear whether women are included or excluded. Every use requires interpretation and guessing.\n\n**Double standards** - Calling women both "fragile" and "seductive" creates contradictions where bias, not clarity, decides meaning. Logical coherence disappears.\n\n**Obstructed dialogue** - Discriminatory terms turn conversations into fights over meaning rather than exchanges of ideas. More time debating words, less time discussing substance.\n\n**Cognitive load** - Constantly navigating bias, interpreting ambiguity, and resolving contradictions drains mental energy that could go toward actual communication.\n\n**Examples of communication breakdown:**\n\n- Job posting says "looking for a strong leader" - Does this exclude women? Must women prove they\'re "strong enough"? Men and women interpret differently.\n- Meeting notes say "mankind\'s progress" - Are women\'s contributions included? Unclear, leading to confusion and resentment.\n- Medical study uses "man" generically - Do results apply to women? Ambiguity that literally costs lives.\n\n**Your benefit from gender-free language:**\n\n- **Simpler** - Say what you mean directly, no hidden implications\n- **Clearer** - Remove ambiguity, reduce misunderstanding\n- **More eloquent** - Precise language is beautiful language\n- **Less conflict** - Fewer arguments about what words mean\n- **Better understanding** - Focus on ideas, not decoding bias\n\nGender-free language isn\'t sacrifice. It\'s upgrade.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 3: Professional Advantages
    ('highlight', {
        'heading': 'Professional Advantages',
        'sub_heading': 'Being ahead of the curve pays off',
        'intro': 'Language is changing. Being early to gender-free language gives you professional advantages.\n\n**Career benefits:**\n\n**Future-proof skills** - Master the language that will dominate in 10-20 years. When everyone else is scrambling to adapt, you\'re already fluent.\n\n**Broader audience** - Gender-free language doesn\'t exclude anyone. Your writing, speaking, and content reach more people.\n\n**Professional credibility** - In progressive fields (tech, education, media, arts), gender-free language signals awareness and sophistication.\n\n**Reduced conflict** - Avoid the complaints, corrections, and controversies that come with outdated language choices.\n\n**Innovation advantage** - Early adopters of new communication methods always gain recognition and opportunities.\n\n**Global applicability** - Gender-free approaches often translate better across languages and cultures than gender-specific terms.\n\n**Examples:**\n\n- Job applicants who use gender-neutral language in cover letters stand out to forward-thinking employers\n- Researchers using inclusive language get broader citation and readership\n- Content creators with gender-free approaches face fewer platform restrictions and audience complaints\n- Businesses adopting inclusive language attract wider customer bases\n\n**The pattern:** Early adoption of communication innovations always benefits careers. This is no different.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 4: Social Capital
    ('highlight', {
        'heading': 'Social Capital',
        'sub_heading': 'Positioning yourself on the right side of history',
        'intro': 'Gender-free language is becoming the norm in progressive communities. Early adoption builds social capital.\n\n**Social benefits:**\n\n**Credibility with younger generations** - People under 30 increasingly expect gender-neutral language. Using it shows you understand their world.\n\n**Access to progressive spaces** - Many communities, organizations, and networks now expect or require inclusive language. Using it opens doors.\n\n**Reduced social friction** - Avoid the awkwardness, corrections, and reputation damage that come with outdated language.\n\n**Influence and respect** - Early adopters of social innovations gain recognition as forward-thinking and aware.\n\n**Connection across differences** - Gender-free language helps bridge divides, creating common ground with diverse groups.\n\n**The trajectory is clear:** Just as explicitly racist language became socially unacceptable, explicitly gendered language is following the same path. The question isn\'t whether this will happen, but when.\n\nThose who adapt early avoid the stigma that will eventually attach to those who resist. Those who wait until forced to change lose the benefits of being ahead of the curve.\n\n**This is self-interest:** Being on the right side of history when it\'s still easy to get there, not when you\'re forced.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 5: It's About You, Not Them
    ('highlight', {
        'heading': 'It\'s About You, Not Them',
        'sub_heading': 'Adopt gender-free language for selfish reasons',
        'intro': 'We\'re not asking you to sacrifice for others. We\'re showing you how gender-free language improves YOUR life.\n\n**The honest pitch:**\n\nYou don\'t need to care about feminism. You don\'t need to believe in equality. You don\'t need to want to help anyone.\n\nGender-free language still benefits you:\n\n- **Safer community** - Less violence affects you directly\n- **Clearer communication** - You waste less time on misunderstandings\n- **Better career** - You\'re ahead of the curve professionally\n- **More connections** - You can engage with more diverse groups\n- **Less conflict** - You avoid arguments about language\n- **Future-proof** - You won\'t need to relearn later\n\n**The beauty of this approach:**\n\nWhen millions adopt gender-free language for selfish reasons, equality benefits as a side effect. We don\'t need everyone to be activists. We just need everyone to recognize their own interests.\n\n**The result:**\n\nA world with less violence, clearer communication, and more opportunities. Not because people sacrificed for ideals, but because they pursued their own benefit.\n\nThis is how real change happens. Not through guilt or pressure, but through aligned interests.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Final CTA Section
    ('standalone_cta', {
        'heading': 'Serve Your Self-Interest',
        'sub_heading': '',
        'intro': 'Join those who recognize that gender-free language isn\'t sacrifice—it\'s investment in a better life. Safer. Clearer. More connected. More successful. The benefits start immediately.',
        'cta': {'text': 'Get Started', 'cta_page': None, 'cta_url': '/en/about/join-us/'},
        'button_style': 'primary',
    }),
]

revision = page.save_revision()
revision.publish()
page.save()

print(f"✅ Successfully populated '{page.title}' (ID: {page.id})")
print(f"   URL: {page.url}")
print(f"   Sections: {len(page.sections)} blocks")