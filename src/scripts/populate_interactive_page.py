# src/scripts/populate_interactive_page.py
# populate_interactive_page.py
from wagtail.models import Page
from main.pages.platform import PlatformPage

page = PlatformPage.objects.get(id=138)
page.title = "Interactive Media Ecosystem"
page.intro = "Reach new audiences through engaging experiences beyond text"

page.sections = [
    ('headline', {
        'heading': '',
        'sub_heading': '',
        'intro': 'Writing reaches minds. But interactive experiences reach hearts, spark curiosity, and make complex ideas accessible and fun. Our interactive media ecosystem helps you engage audiences who might never read a 2,000-word essay—but will absolutely play a game, take a quiz, or explore an app.\n\nThis is how cultural change happens in the digital age. Not just through arguments, but through experiences. Not just through persuasion, but through participation.\n\nBeyond text: meet people in the tools and media they actually use.',
        'cta': {},
        'icon': {},
        'dark_background': False,
    }),
    ('highlight', {
        'heading': 'Why Interactive Media',
        'sub_heading': 'Engagement that goes deeper than reading',
        'intro': 'Gender-free language can feel abstract. Interactive media makes it concrete, relatable, and memorable.\n\n**Why it works:**\n\n- **Lower barriers** - People engage with games and apps who would never read academic papers\n- **Emotional connection** - Interactive experiences create feelings, not just thoughts\n- **Viral potential** - People share experiences they enjoy—your message spreads organically\n- **Diverse audiences** - Reach beyond the already-convinced to people discovering these ideas for the first time\n- **Memorable impact** - Playing a game or using an app creates lasting impressions that reading alone cannot\n\nYou\'re not just informing people. You\'re giving them experiences that change how they think.',
        'image': None,
        'image_on_right': False,
        'cta': {},
    }),
    ('highlight', {
        'heading': 'What You Can Build',
        'sub_heading': 'From quizzes to full applications',
        'intro': 'Our platform supports any interactive experience you can imagine—from simple quizzes to complex applications.\n\n**Interactive formats:**\n\n- **Games & quizzes** - Make learning fun and competitive. Test knowledge, spark debate, create challenges.\n- **Podcasts & videos** - Stream audio and video content with professional-quality delivery and embedding.\n- **Interactive experiments** - Let users explore concepts hands-on. Visualizations, simulations, demonstrations.\n- **Custom applications** - Build your own tools in Python. From simple utilities to complex platforms.\n- **Multimedia experiences** - Combine text, images, audio, video, and interactivity in one seamless experience.\n\nIf you can write it in Python, Fommes can stream it.',
        'image': None,
        'image_on_right': True,
        'cta': {},
    }),
    ('highlight', {
        'heading': 'How It Works',
        'sub_heading': 'We provide infrastructure, you provide innovation',
        'intro': 'Building interactive media shouldn\'t require a full development team and expensive infrastructure. We handle the technical complexity so you can focus on creativity.\n\n**What we provide:**\n\n- **APIs for developers** - Comprehensive APIs that let you build custom applications and integrate with our platform\n- **Hosting infrastructure** - We host your apps, handle scaling, manage updates—cutting your dev costs dramatically\n- **Distribution platform** - Instant access to our user base. No marketing budget needed to find your first audience.\n- **Technical support** - Development documentation, example code, and community support to help you build\n\n**What you keep:**\n\n- **Creative control** - Your vision, your rules. We never dictate what you can or cannot create.\n- **Intellectual property** - You own everything you build. Full rights, forever.\n- **Revenue** - Monetize your apps however you choose. The royalties are yours.\n- **Commercial freedom** - Use your work however you want—on Fommes or anywhere else.\n\nYou focus on innovation. We handle everything else.',
        'image': None,
        'image_on_right': False,
        'cta': {},
    }),
    ('highlight', {
        'heading': 'Examples & Inspiration',
        'sub_heading': 'What\'s already possible (and what you\'ll create next)',
        'intro': 'See what creators have already built on our platform—and imagine what you\'ll create.\n\n**Existing applications:**\n\n- **Fictionary** - A gender-free dictionary where users explore and experiment with inclusive language alternatives. Search, compare, discuss.\n- **Interactive quizzes** - Test knowledge about gender bias in language. Results shareable across social media.\n- **2D lip-sync animations** - Animated characters that speak gender-free language, making abstract concepts visual and engaging.\n- **Image Text-Clouds** - Transform words into striking visual art. Show language patterns and biases through beautiful, shareable graphics.\n- **Quantum tutorials** - Interactive learning experiences that teach complex concepts through hands-on experimentation.\n\n**What you could build:**\n\n- Language games that teach while entertaining\n- AI-powered writing assistants for gender-free expression\n- Collaborative storytelling platforms\n- Data visualizations showing language bias patterns\n- Translation tools with gender-neutral outputs\n- Voice synthesis for gender-free audio content\n- Virtual reality experiences exploring language and identity\n\nThe only limit is imagination.',
        'image': None,
        'image_on_right': True,
        'cta': {},
    }),
    ('icon_bullets', {
        'heading': 'Built for Creators',
        'sub_heading': '',
        'intro': '',
        'iconBullets': [
            {'icon': {'iconName': 'python', 'library': 'fa6'}, 'heading': 'Python Support', 'description': 'Write your apps in Python with full access to popular libraries and frameworks'},
            {'icon': {'iconName': 'currency-dollar', 'library': 'hi2'}, 'heading': 'Zero Infrastructure Cost', 'description': 'No server costs, no hosting fees, no surprise bills—we cover the infrastructure'},
            {'icon': {'iconName': 'rocket-launch', 'library': 'hi2'}, 'heading': 'Instant Distribution', 'description': 'Publish your app and immediately reach our global community of users'},
            {'icon': {'iconName': 'book-open', 'library': 'hi2'}, 'heading': 'Developer Documentation', 'description': 'Comprehensive guides, API references, and example code to get you started quickly'},
            {'icon': {'iconName': 'user-group', 'library': 'hi2'}, 'heading': 'Community Support', 'description': 'Connect with other developers, share solutions, collaborate on projects'},
            {'icon': {'iconName': 'code-bracket-square', 'library': 'hi2'}, 'heading': 'Version Control', 'description': 'Iterate safely with version tracking and rollback capabilities'},
            {'icon': {'iconName': 'chart-bar', 'library': 'hi2'}, 'heading': 'Analytics & Feedback', 'description': 'Understand how users engage with your apps through detailed usage analytics'},
            {'icon': {'iconName': 'globe-alt', 'library': 'hi2'}, 'heading': 'Open Standards', 'description': 'Build on open technologies—your work isn\'t locked into proprietary systems'},
        ],
    }),
    ('standalone_cta', {
        'heading': 'Start Building',
        'sub_heading': '',
        'intro': 'Join creators who are reaching audiences through innovative, engaging experiences. The platform is ready. The APIs are documented. The community is waiting to see what you\'ll build.',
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