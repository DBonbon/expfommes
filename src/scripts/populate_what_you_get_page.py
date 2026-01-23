# scripts/populate_what_you_get_page.py
from wagtail.models import Page
from main.pages.platform import PlatformPage

page = PlatformPage.objects.get(id=126)
page.title = "What You Get"
page.intro = "Everything you need to create gender-equal content and build your influence"

page.sections = [
    # Section 1: What You Gain (IconBullets)
    ('icon_bullets', {
        'heading': 'What You Gain',
        'sub_heading': '',
        'intro': 'Fommes gives you the complete infrastructure to make an impact. Not just tools—a platform that amplifies your voice, connects you with a global community, and positions you at the forefront of cultural change.',
        'icon_bullets': [
            {
                'icon': {'icon_name': 'HiMegaphone'},
                'heading': 'Visibility & Reach',
                'description': 'Publish content that reaches audiences across platforms and languages. Built-in distribution tools help you expand beyond your existing network.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiTrophy'},
                'heading': 'Impact & Recognition',
                'description': 'Join a pole of competence where scholars, activists, creators, and citizens collaborate. Become visible and relevant by engaging the cause that matters.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiUserGroup'},
                'heading': 'Community & Collaboration',
                'description': 'Connect with peers who share your vision. Work together on projects, share resources, and build collective momentum for change.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiCurrencyDollar'},
                'heading': 'Monetization Opportunities',
                'description': 'Keep creative control and commercial rights. Whether through content, apps, or innovations—the revenue is yours.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiBeaker'},
                'heading': 'Innovation Support',
                'description': 'Access APIs, hosting infrastructure, and development support. Build games, apps, and interactive experiences without the typical costs and barriers.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiWrenchScrewdriver'},
                'heading': 'Professional Tools',
                'description': 'High-end publishing, collaboration, and media tools that rival (and often exceed) expensive commercial platforms. Free, future-proof, and designed for serious creators.',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
        ],
    }),
    
    # Section 2: Publication Tools
    ('highlight', {
        'heading': 'Publication Tools',
        'sub_heading': 'Professional publishing for creators who demand quality and control',
        'intro': 'Create any content format you can imagine—blogs, academic articles, podcasts, multimedia stories, interactive experiments. Our elegant CMS gives you the structure and flexibility to publish exactly what you envision, without needing a developer.\n\nIntuitive content organization, customizable page types, advanced image management, and world-class translation support. Like Medium or Substack, but more powerful and completely free.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': 'Explore Publication Tools', 'cta_page': None, 'cta_url': '/en/about/what-you-get/publication/'},
    }),
    
    # Section 3: Enterprise Collaboration
    ('highlight', {
        'heading': 'Enterprise Collaboration',
        'sub_heading': 'Structured collaboration for teams and organizations at scale',
        'intro': 'Run businesses, academic departments, or community organizations from one secure platform. Multi-tenant architecture with granular permissions, approval workflows, and real-time collaboration tools.\n\nReplace your internal wiki, intranet, and scattered collaboration systems with a unified infrastructure that enables teams to work at scale while fostering community and shared competence.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': 'Explore Collaboration Tools', 'cta_page': None, 'cta_url': '/en/about/what-you-get/enterprise/'},
    }),
    
    # Section 4: Interactive Media
    ('highlight', {
        'heading': 'Interactive Media Ecosystem',
        'sub_heading': 'Reach new audiences through engaging experiences beyond text',
        'intro': 'Share apps, games, quizzes, and interactive media that make gender-free language accessible and fun. Stream our existing tools (Fictionary, quantum tutorials, image generation) or build your own with our APIs and development support.\n\nYou keep creative control. You keep the royalties. We provide the platform and infrastructure—you provide the innovation.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': 'Explore Interactive Media', 'cta_page': None, 'cta_url': '/en/about/what-you-get/interactive/'},
    }),
    
    # Final CTA Section
    ('standalone_cta', {
        'heading': 'Ready to Get Started?',
        'sub_heading': '',
        'intro': 'Join creators, scholars, and activists who are building the future of gender-equal language. All tools are ready. All support is in place. The moment is now.',
        'cta': {'text': 'Start Creating Today', 'cta_page': None, 'cta_url': '/en/about/join-us/'},
        'button_style': 'primary',
    }),
]

revision = page.save_revision()
revision.publish()
page.save()

print(f"✅ Successfully populated '{page.title}' (ID: {page.id})")
print(f"   URL: {page.url}")
print(f"   Sections: {len(page.sections)} blocks")