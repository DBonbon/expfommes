# src/scripts/populate_publication_page.py
# scripts/populate_publication_page.py
from wagtail.models import Page
from main.pages.platform import PlatformPage

page = PlatformPage.objects.get(id=134)
page.title = "Publication Tools"
page.intro = "Professional publishing for creators who demand quality and control"

page.sections = [
    # Introduction
    ('headline', {
        'heading': '',
        'sub_heading': '',
        'intro': 'Create content the way you envision it—without compromise, without technical barriers, without limits. Our publication platform gives you the power of enterprise-grade tools with the simplicity of a modern blog. Whether you\'re writing academic papers, creative stories, multimedia journalism, or interactive experiments, you have complete creative control.\n\nLike Medium or Substack, but more flexible. Like WordPress, but more elegant. And completely free.',
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
        'icon': {'icon_name': ''},
        'dark_background': False,
    }),
    
    # Section 1: Creative Control
    ('highlight', {
        'heading': 'Creative Control',
        'sub_heading': 'Structure content your way, without needing a developer',
        'intro': 'You decide how your content looks, flows, and functions. Our intuitive editor lets you structure pages exactly as you need them—no coding required, no template restrictions.\n\n**Key features:**\n\n- **Customizable page types** - Create any content format: essays, galleries, podcasts, academic articles, multimedia stories\n- **Flexible content organization** - Structure your site with categories, tags, and custom navigation that makes sense for your audience\n- **Advanced image management** - Upload, crop, optimize, and organize visuals with professional-grade tools\n- **No developer needed** - Publish complex, beautiful content entirely on your own',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 2: Content Versatility
    ('highlight', {
        'heading': 'Content Versatility',
        'sub_heading': 'Any format, any medium, any style',
        'intro': 'Stream any content type you can imagine. Our platform isn\'t just a blog—it\'s a complete content ecosystem that adapts to your creative vision.\n\n**What you can publish:**\n\n- **Written content** - Stories, essays, academic articles, research papers\n- **Audio & video** - Podcasts, video essays, multimedia presentations\n- **Interactive content** - Surveys, quizzes, games, experiments\n- **Rich media** - Galleries, slideshows, embedded content from any source\n- **Mixed formats** - Combine text, images, audio, video, and interactive elements seamlessly\n\nFrom a simple blog post to a complex multimedia investigation—you have the tools.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 3: Global Reach
    ('highlight', {
        'heading': 'Global Reach',
        'sub_heading': 'One publication, infinite distribution',
        'intro': 'Your content shouldn\'t be trapped in one place. We help you reach audiences wherever they are.\n\n**Distribution features:**\n\n- **Multi-platform sharing** - Distribute to social media, peer review platforms, and partner sites with built-in integrations\n- **World-class translation** - Publish in multiple languages with professional-grade localization tools\n- **Smart referencing** - Powerful filtering and search tools that help readers find exactly what they need\n- **SEO optimization** - Content structured for maximum discoverability\n\nCreate once. Reach everywhere.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 4: Future-Proof Infrastructure
    ('highlight', {
        'heading': 'Future-Proof Infrastructure',
        'sub_heading': 'Built on technology trusted by NASA and Google',
        'intro': 'Your content deserves a platform that will last. We use Wagtail—an enterprise-grade CMS trusted by major organizations worldwide—combined with modern web standards that ensure your work remains accessible for decades.\n\n**Why it matters:**\n\n- **Secure & scalable** - Handle traffic from 10 readers or 10 million without breaking\n- **Community-supported** - Active development community means constant improvements and long-term viability\n- **No vendor lock-in** - Your content is yours. Export it anytime, use it anywhere\n- **Regular updates** - Security patches, feature additions, and performance improvements happen automatically\n\nYou focus on creating. We handle the infrastructure.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Feature List Section
    ('icon_bullets', {
        'heading': 'Everything You Need',
        'sub_heading': '',
        'intro': '',
        'icon_bullets': [
            {
                'icon': {'icon_name': 'HiPencilSquare'},
                'heading': 'Rich Text Editor',
                'description': 'Intuitive formatting with everything you need to create beautiful content',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiClockRotateLeft'},
                'heading': 'Version Control',
                'description': 'Track changes, restore previous versions, never lose your work',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiCalendarDays'},
                'heading': 'Draft & Scheduling',
                'description': 'Publish now or schedule for later—complete control over timing',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiIdentification'},
                'heading': 'Content Ownership',
                'description': 'Every piece automatically attributed to its creator',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiPhoto'},
                'heading': 'Advanced Image Tools',
                'description': 'Crop, resize, optimize automatically—professional-grade image handling',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiVideoCamera'},
                'heading': 'Video & Audio Embedding',
                'description': 'Support for all major platforms—YouTube, Vimeo, Spotify, and more',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiFolder'},
                'heading': 'File Management',
                'description': 'Organize documents, downloads, resources with ease',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiDevicePhoneMobile'},
                'heading': 'Responsive Delivery',
                'description': 'Images optimized for every device automatically',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiEnvelope'},
                'heading': 'Email Integration',
                'description': 'Build and manage your subscriber list directly from the platform',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiChartBar'},
                'heading': 'Analytics',
                'description': 'Understand who reads what and when with detailed insights',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiChatBubbleLeftRight'},
                'heading': 'Comments & Engagement',
                'description': 'Foster community discussion and connect with your readers',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiRss'},
                'heading': 'RSS Feeds',
                'description': 'Let readers follow via their preferred tools and aggregators',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
        ],
    }),
    
    # Final CTA Section
    ('standalone_cta', {
        'heading': 'Start Publishing Today',
        'sub_heading': '',
        'intro': 'Join creators who are publishing professional-quality content without the technical barriers or costs. All tools are ready. Your voice deserves this platform.',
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