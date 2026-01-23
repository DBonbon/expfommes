# scripts/populate_enterprise_page.py
from wagtail.models import Page
from main.pages.platform import PlatformPage

page = PlatformPage.objects.get(id=136)
page.title = "Enterprise Collaboration"
page.intro = "Structured collaboration for teams and organizations at scale"

page.sections = [
    # Introduction
    ('headline', {
        'heading': '',
        'sub_heading': '',
        'intro': 'Transform how your organization creates and manages gender-equal content. Our enterprise collaboration infrastructure replaces scattered systems with one unified platform—eliminating the complexity of managing wikis, intranets, and multiple collaboration tools.\n\nFrom academic departments to startups to grassroots organizations, we provide secure, scalable infrastructure that enables teams to work together while maintaining clear ownership, permissions, and workflows.\n\nReplace your internal wiki, intranet, and collaboration tools. Work at scale without the chaos.',
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
        'icon': {'icon_name': ''},
        'dark_background': False,
    }),
    
    # Section 1: Team Collaboration
    ('highlight', {
        'heading': 'Team Collaboration',
        'sub_heading': 'Work together seamlessly, without conflicts',
        'intro': 'Real collaboration means everyone can contribute without stepping on each other\'s toes. Our platform makes teamwork intuitive and conflict-free.\n\n**Collaboration features:**\n\n- **Inline comments** - Discuss changes directly in the content editor. No more scattered email threads or separate chat apps.\n- **Real-time editing alerts** - See who\'s working on what, right now. Get notified if someone else opens the same page you\'re editing.\n- **Concurrent editing protection** - The system prevents conflicts automatically, so changes don\'t get lost or overwritten.\n- **Content attribution** - Every page, every edit, every contribution is automatically credited to its creator.\n\nYour team works together, not against each other.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 2: Permissions & Workflow Management
    ('highlight', {
        'heading': 'Permissions & Workflow Management',
        'sub_heading': 'Complete control over who can do what',
        'intro': 'Not everyone needs access to everything. Our granular permission system lets you define exactly who can view, edit, publish, or delete content—at any level of your organization.\n\n**Permission features:**\n\n- **Granular role-based permissions** - Assign precise capabilities: Add, Edit, Publish, Bulk Delete, Lock—at any point in your content tree\n- **Cascading permissions** - Set permissions once at the top level and automatically apply them to all child pages as needed\n- **Drafts & approval workflows** - Content changes can be drafted, submitted for moderation, and published only once approved—ideal for structured editorial flows\n- **Scheduled publishing** - Plan content releases in advance with automatic publishing at specified times\n- **Version tracking** - Every change is logged. Roll back to any previous version if needed.\n- **Lock workflows** - Prevent changes to finalized content until explicitly unlocked\n\nYou decide who controls what. No surprises, no accidents.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 3: Multi-Tenant Architecture
    ('highlight', {
        'heading': 'Multi-Tenant Architecture',
        'sub_heading': 'One platform, infinite organizations',
        'intro': 'Run multiple departments, teams, or projects from one platform—each with its own space, permissions, and workflows. Perfect for universities, research networks, NGOs, and organizations with complex structures.\n\n**Architecture benefits:**\n\n- **Separate spaces** - Each team, department, or project gets its own area with complete autonomy\n- **Shared infrastructure** - Everyone benefits from the same secure, scalable platform without duplication\n- **Cross-team collaboration** - Teams can work independently or collaborate when needed\n- **Centralized management** - Administrators can oversee the entire organization from one dashboard\n\nOne platform that scales from a small team to a global organization.',
        'image': None,
        'image_on_right': False,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Section 4: Replace Scattered Systems
    ('highlight', {
        'heading': 'Replace Scattered Systems',
        'sub_heading': 'One platform instead of five subscriptions',
        'intro': 'Stop paying for and managing multiple tools that don\'t talk to each other. Fommes replaces your internal wiki, intranet, content management system, collaboration platform, and publication tool—all in one place.\n\n**What you can replace:**\n\n- **Internal wiki** (Confluence, Notion) - Centralized knowledge management with better organization\n- **Intranet** (SharePoint) - Team communication and resource sharing without the complexity\n- **Content management** (WordPress, Drupal) - Publish externally while managing internally\n- **Collaboration tools** (Google Docs, Slack threads) - Work together without scattered conversations\n- **Publication platforms** (Medium, Substack) - Professional publishing with organizational control\n\n**Cost savings:** Eliminate 3-5 subscriptions. Reduce training time. Increase productivity.\n\n**Security & compliance:** Enterprise-grade security with complete data ownership. Host on your infrastructure if needed.',
        'image': None,
        'image_on_right': True,
        'cta': {'text': '', 'cta_page': None, 'cta_url': ''},
    }),
    
    # Feature List Section
    ('icon_bullets', {
        'heading': 'Built for Organizations',
        'sub_heading': '',
        'intro': '',
        'icon_bullets': [
            {
                'icon': {'icon_name': 'HiLockClosed'},
                'heading': 'Secure Access Control',
                'description': 'Role-based authentication with SSO support for enterprise security',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiDocumentMagnifyingGlass'},
                'heading': 'Audit Trails',
                'description': 'Complete logs of who did what and when—essential for compliance and accountability',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiArrowPath'},
                'heading': 'Backup & Recovery',
                'description': 'Automatic backups with one-click restoration ensure your work is never lost',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiCodeBracket'},
                'heading': 'API Access',
                'description': 'Integrate with your existing tools and workflows via comprehensive APIs',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiPaintBrush'},
                'heading': 'Custom Branding',
                'description': 'Match your organization\'s identity with customizable themes and branding',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
            {
                'icon': {'icon_name': 'HiServerStack'},
                'heading': 'Scalable Infrastructure',
                'description': 'From 10 users to 10,000—performance stays consistent as you grow',
                'cta': {'text': '', 'cta_page': None, 'cta_url': ''}
            },
        ],
    }),
    
    # Final CTA Section
    ('standalone_cta', {
        'heading': 'Transform Your Organization',
        'sub_heading': '',
        'intro': 'Replace scattered systems with unified infrastructure. Give your team the tools they need to collaborate effectively and publish professionally—without the complexity or cost of enterprise software.',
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