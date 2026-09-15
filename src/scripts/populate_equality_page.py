# src/scripts/populate_equality_page.py
# scripts/populate_equality_page.py
from wagtail.models import Page
from main.pages.platform import PlatformPage

page = PlatformPage.objects.get(id=130)
page.title = "The Real Question"
page.intro = "We don't ask if you want to change your language. We ask: Are women really equal?"

page.sections = [
    # Introduction - The Reframe
    ('headline', {
        'heading': 'The Reframe',
        'sub_heading': 'Exposing the contradiction',
        'intro': 'We don\'t ask: "Do you want to change your language?"\n\nWe ask: "Are women really equal?"\n\nThat\'s the real question. And once people see the contradiction between stated values and linguistic reality, the rest follows naturally.\n\nIf women are equal, our language must reflect it. If our language doesn\'t reflect it, we don\'t truly believe it.\n\nThe choice is yours. But it\'s not about grammar—it\'s about honesty.',
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
        'icon': {'icon_name': ''},
        'dark_background': False,
    }),
    
    # Section 1: The Evidence - Inequality
    ('icon_bullets', {
        'heading': 'The Evidence: Inequality',
        'sub_heading': 'How language creates and perpetuates discrimination',
        'intro': 'Language isn\'t neutral. It shapes how we think about women\'s capabilities, value, and place in society.',
        'icon_bullets': [
            {
                'icon': {'icon_name': 'HiArrowsUpDown'},
                'heading': 'Order Defines Value',
                'description': 'We say winner/loser, strong/weak, man and woman—order signals hierarchy. When "man" consistently comes first, it encodes inequality as natural.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiArrowTrendingDown'},
                'heading': 'Exclusion = Regression',
                'description': 'A society that defends discriminatory words can\'t express equality—just as one that rejects the internet will always lag behind. Language limits progress.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiBeaker'},
                'heading': 'Girls & Science',
                'description': 'About 40% of girls detach from scientific tracks early when language frames science as male. "Scientist = he" creates a psychological barrier.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiArrowTrendingUp'},
                'heading': 'Default Male, Default Promotion',
                'description': 'When "man" is the default in language, men are seen as the default in roles—fueling promotion gaps (e.g., 2.5×). Language shapes career outcomes.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiExclamationTriangle'},
                'heading': 'Abusive Labels',
                'description': 'Terms like "whore", "easy-going", or "virgin" reduce women to sexuality, normalizing judgment and abuse. Language that dehumanizes enables violence.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiShieldExclamation'},
                'heading': 'Banality of Abuse',
                'description': 'Phrases like "boys will be boys" or "she asked for it" trivialize harassment and mask violence as culture. Language makes abuse invisible.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
        ],
    }),
    
    # Section 2: The Evidence - Clarity
    ('icon_bullets', {
        'heading': 'The Evidence: Clarity',
        'sub_heading': 'How biased language obscures meaning and creates confusion',
        'intro': 'Discriminatory language doesn\'t just harm women—it makes communication harder for everyone.',
        'icon_bullets': [
            {
                'icon': {'icon_name': 'HiEyeSlash'},
                'heading': 'Hidden Meaning',
                'description': 'Biased words imply rather than state facts, forcing people to read between the lines. Ambiguity where clarity should exist.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiQuestionMarkCircle'},
                'heading': 'Ambiguity in Inclusion',
                'description': 'Terms like "mankind" or "manpower" leave unclear whether women are included or excluded. Every use requires interpretation.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiArrowsRightLeft'},
                'heading': 'Double Standards',
                'description': 'Calling women both "fragile" and "seductive" creates double-binds where bias, not clarity, decides meaning. Logical coherence disappears.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiChatBubbleLeftEllipsis'},
                'heading': 'Obstructed Dialogue',
                'description': 'Discriminatory terms turn conversations into fights over meaning, increasing misunderstanding and conflict. More time debating words, less discussing ideas.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
        ],
    }),
    
    # Section 3: The Evidence - Safety
    ('icon_bullets', {
        'heading': 'The Evidence: Safety',
        'sub_heading': 'How language that normalizes abuse fuels wider violence',
        'intro': 'Violence against women doesn\'t stay contained. It spreads, affecting everyone.',
        'icon_bullets': [
            {
                'icon': {'icon_name': 'HiExclamationCircle'},
                'heading': 'Mass Violence Ignored',
                'description': 'Approximately 60,000 women are murdered by partners each year globally—language often renders this invisible with euphemism. "Domestic dispute" hides femicide.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiShieldExclamation'},
                'heading': 'Global Mutilation',
                'description': 'Hundreds of millions live with the trauma of mutilation; euphemisms hide the scale and urgency. Language minimizes atrocity.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiArrowPath'},
                'heading': 'Violence Breeds Violence',
                'description': 'Children exposed to domestic abuse are about twice as likely to reproduce violence later in life. The cycle perpetuates through generations.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiFire'},
                'heading': 'Community Unrest',
                'description': 'Where gender harassment is normalized, overall bullying and aggression increase—affecting everyone. Violence doesn\'t stay gendered.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiGlobeAlt'},
                'heading': 'Regional Crime',
                'description': 'Regions tolerating domestic abuse see higher general crime—violence doesn\'t stay confined to gender. Community-wide impact.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiBolt'},
                'heading': 'Escalation in Conflict',
                'description': 'When sexual violence is accepted as a tactic, overall brutality rises—men, children, and communities are harmed. Normalization spreads.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiExclamationTriangle'},
                'heading': 'Extremism Link',
                'description': 'Societies that deny women\'s equality struggle to de-radicalize; oppression sustains wider extremism. Gender inequality predicts instability.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
        ],
    }),
    
    # Section 4: The Contradiction
    ('highlight', {
        'heading': 'The Contradiction',
        'sub_heading': 'When words and values don\'t match',
        'intro': 'Almost everyone publicly claims that women are equal to men. Politicians say it. Companies say it. Individuals say it.\n\nYet the same people use language that:\n\n- Treats "man" as the default human\n- Makes women grammatically secondary or invisible\n- Reduces women to their relationship with men\n- Uses different standards to describe men and women\n- Encodes hierarchy in every sentence\n\n**The question becomes unavoidable:**\n\nDo you actually believe women are equal? Or do you just say you do?\n\nIf you truly believe it, your language should reflect it. If your language doesn\'t reflect it, you don\'t truly believe it—or you\'re content with the hypocrisy.\n\n**This isn\'t about political correctness. It\'s about honesty.**\n\nYou can:\n\n1. Continue using gendered language and admit women aren\'t really equal in your worldview\n2. Adopt gender-free language and align your words with your stated values\n\nBoth are honest. Only one is hypocritical.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 5: The Conclusion
    ('highlight', {
        'heading': 'The Conclusion',
        'sub_heading': 'Once you see it, you can\'t unsee it',
        'intro': 'The evidence is overwhelming. The contradiction is clear. The choice is yours.\n\n**What we\'ve shown:**\n\n- Language shapes how we think about women\'s value and capabilities\n- Biased language creates real-world inequality in careers, safety, and health\n- The same language makes communication confusing for everyone\n- Violence against women spreads to become violence against everyone\n- Almost everyone claims to support equality while using language that contradicts it\n\n**The question remains:**\n\nAre women really equal?\n\nIf yes, then gender-free language isn\'t a request—it\'s a logical necessity. You can\'t have equality in life without equality in language. The words we use either reflect our values or expose their absence.\n\nIf no, at least you\'re being honest.\n\n**Once you see the contradiction, the rest follows naturally.**\n\nThis is why gender-free language isn\'t a matter of if, but when. Because once enough people see what you now see, they can\'t unsee it.\n\nAnd they won\'t be able to justify the hypocrisy.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Final CTA Section
    ('standalone_cta', {
        'heading': 'Join Those Making Language Honest',
        'sub_heading': '',
        'intro': 'Align your words with your values. If you believe women are equal, speak like it. If you don\'t, at least be honest. But don\'t pretend the language we use doesn\'t matter—because it does.',
        'cta': {'text': 'Make the Choice', 'cta_page': None, 'cta_url': '/en/about/join-us/'},
        'button_style': 'primary',
    }),
]

revision = page.save_revision()
revision.publish()
page.save()

print(f"✅ Successfully populated '{page.title}' (ID: {page.id})")
print(f"   URL: {page.url}")
print(f"   Sections: {len(page.sections)} blocks")