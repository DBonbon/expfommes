# src/customuser/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.conf import settings
from django.core.mail import send_mail
from django.template.loader import render_to_string
import logging

logger = logging.getLogger(__name__)

User = get_user_model()

@receiver(post_save, sender=User)
def user_registration_handler(sender, instance, created, **kwargs):
    """
    Signal handler for user registration.
    Triggers when a new user is created via RegisterView.
    """
    if created:
        logger.info(f"New user registered: {instance.username}")
        
        # 1. Add user to members group
        add_user_to_members_group(instance)
        
        # 2. Create MemberPage for the user
        create_author_page_for_user(instance)
        
        # 3. Send welcome/onboarding email
        send_onboarding_email(instance)


def add_user_to_members_group(user):
    """Add new user to the 'members' group, creating it if it doesn't exist."""
    try:
        from django.contrib.auth.models import Permission
        
        # Get or create the members group
        members_group, created = Group.objects.get_or_create(name='Members')
        
        if created:
            logger.info("Created 'members' group")
            
            # Add basic Wagtail admin permissions to the new group
            setup_members_group_permissions(members_group)
        
        # Add user to the group
        user.groups.add(members_group)
        logger.info(f"Added user {user.username} to 'members' group")
        
    except Exception as e:
        logger.error(f"Error adding user {user.username} to members group: {e}")


def setup_members_group_permissions(members_group):
    """Set up basic Wagtail admin permissions for the members group.
    
    Key strategy: Give view and add permissions to the group, but NOT change_page.
    Wagtail's ownership system will automatically allow users to edit pages they own.
    """
    try:
        from django.contrib.auth.models import Permission
        from django.contrib.contenttypes.models import ContentType
        
        # Basic permissions needed for Wagtail admin access
        # NOTE: We deliberately exclude 'change_page' to rely on ownership-based editing
        permission_codenames = [
            'access_admin',  # Can access Wagtail admin
            'view_page',     # Can view pages (necessary to see admin interface)
            'add_page',      # Can add pages (ownership grants editing rights automatically)
            'publish_page',  # Can publish pages they own
        ]
        
        # Try to find and add each permission
        for codename in permission_codenames:
            try:
                permission = Permission.objects.get(codename=codename)
                members_group.permissions.add(permission)
                logger.info(f"Added {codename} permission to members group")
            except Permission.DoesNotExist:
                logger.warning(f"Permission {codename} not found - may need to run migrations")
        
        # Also add permissions for specific models if they exist
        try:
            # Add permission to work with images (if users will upload images)
            image_ct = ContentType.objects.get(app_label='wagtailimages', model='image')
            image_permissions = Permission.objects.filter(content_type=image_ct)
            for perm in image_permissions:
                members_group.permissions.add(perm)
                
            # Add permission to work with documents
            doc_ct = ContentType.objects.get(app_label='wagtaildocs', model='document')
            doc_permissions = Permission.objects.filter(content_type=doc_ct)
            for perm in doc_permissions:
                members_group.permissions.add(perm)
                
        except ContentType.DoesNotExist:
            logger.warning("Some Wagtail content types not found")
        
        logger.info("Set up ownership-based permissions for members group")
        
    except Exception as e:
        logger.error(f"Error setting up members group permissions: {e}")


def create_author_page_for_user(user):
    """Create an MemberPage under MembersIndexPage for the new user.
    
    With ownership-based permissions, the user who creates the page automatically
    gets editing rights for it, while group permissions handle admin access.
    """
    try:
        # Import here to avoid circular imports
        from main.pages.home import HomePage
        from main.pages.members_index import MembersIndexPage
        from main.pages.member import MemberPage
        
        # Find the homepage
        try:
            homepage = HomePage.objects.live().first()
            if not homepage:
                logger.error("No HomePage found - cannot create MemberPage")
                return
        except Exception as e:
            logger.error(f"Error finding HomePage: {e}")
            return
        
        # Find MembersIndexPage under homepage
        try:
            authors_page = MembersIndexPage.objects.live().child_of(homepage).first()
            if not authors_page:
                logger.error("No MembersIndexPage found under HomePage - cannot create MemberPage")
                return
        except Exception as e:
            logger.error(f"Error finding MembersIndexPage: {e}")
            return
        
        # Check if user already has an MemberPage
        existing_author_page = MemberPage.objects.filter(user=user).first()
        if existing_author_page:
            logger.info(f"User {user.username} already has an MemberPage")
            from customuser.member_permissions import grant_own_page_permissions
            grant_own_page_permissions(user)
            return
        
        # Create new MemberPage
        author_page = MemberPage(
            title=user.username,  # Use username as page title
            slug=f"author-{user.username.lower()}",  # Create URL-friendly slug
            user=user,  # Link to the user
            owner=user,  # IMPORTANT: Set the owner to the user for ownership-based permissions
            # Set show_in_menus to False by default for new author pages
            show_in_menus=False,
        )
        
        # Add as child of MembersIndexPage
        authors_page.add_child(instance=author_page)
        
        # Publish the page
        author_page.save_revision().publish()
        
        logger.info(f"Created MemberPage '{author_page.title}' for user {user.username} with ownership")

        from customuser.member_permissions import grant_own_page_permissions
        grant_own_page_permissions(user)
        
    except Exception as e:
        logger.error(f"Error creating MemberPage for user {user.username}: {e}")


def send_onboarding_email(user):
    """Send welcome/onboarding email to new user with admin URL and instructions."""
    try:
        # Prepare email context
        context = {
            'user': user,
            'admin_url': f"{getattr(settings, 'FRONTEND_URL', 'http://localhost:3000')}/admin/",
            'site_url': getattr(settings, 'FRONTEND_URL', 'http://localhost:3000'),
            'support_email': getattr(settings, 'DEFAULT_FROM_EMAIL', 'contact@fommes.org'),
        }
        
        # Create email content
        subject = "Welcome to Fommes! Your Author Account is Ready"
        
        # Simple HTML template for now (can be moved to template file later)
        html_content = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <h2 style="color: #2c3e50;">Welcome to Fommes, {user.first_name or user.username}!</h2>
                
                <p>Thank you for joining our community of writers and researchers. Your author account has been successfully created!</p>
                
                <h3>Getting Started:</h3>
                <ol>
                    <li><strong>Access Your Dashboard:</strong> Visit <a href="{context['admin_url']}">{context['admin_url']}</a></li>
                    <li><strong>Login:</strong> Use your username: <strong>{user.username}</strong></li>
                    <li><strong>Start Publishing:</strong> Create and publish your articles to share with the world</li>
                </ol>
                
                <h3>Your Author Page:</h3>
                <p>We've created a dedicated author page for you where all your published content will be displayed. You have full editing rights for all content you create.</p>
                
                <h3>What You Can Do:</h3>
                <ul>
                    <li>Write and publish articles</li>
                    <li>Manage your author profile</li>
                    <li>Connect with other researchers and writers</li>
                    <li>Share your expertise with our global community</li>
                </ul>
                
                <h3>Need Help?</h3>
                <p>If you have any questions or need assistance, please don't hesitate to contact us at <a href="mailto:{context['support_email']}">{context['support_email']}</a></p>
                
                <p>Welcome aboard!</p>
                <p><strong>The Fommes Team</strong></p>
                
                <hr style="margin-top: 30px; border: none; border-top: 1px solid #eee;">
                <p style="font-size: 12px; color: #666;">
                    Visit us at <a href="{context['site_url']}">{context['site_url']}</a>
                </p>
            </div>
        </body>
        </html>
        """
        
        # Plain text version
        text_content = f"""
Welcome to Fommes, {user.first_name or user.username}!

Thank you for joining our community of writers and researchers. Your author account has been successfully created!

Getting Started:
1. Access Your Dashboard: {context['admin_url']}
2. Login: Use your username: {user.username}
3. Start Publishing: Create and publish your articles to share with the world

Your Author Page:
We've created a dedicated author page for you where all your published content will be displayed. You have full editing rights for all content you create.

What You Can Do:
- Write and publish articles
- Manage your author profile
- Connect with other researchers and writers
- Share your expertise with our global community

Need Help?
If you have any questions or need assistance, please contact us at {context['support_email']}

Welcome aboard!
The Fommes Team

Visit us at {context['site_url']}
        """
        
        # Send email
        send_mail(
            subject=subject,
            message=text_content,
            from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'contact@fommes.org'),
            recipient_list=[user.email],
            html_message=html_content,
            fail_silently=False
        )
        
        logger.info(f"Sent onboarding email to {user.email}")
        
    except Exception as e:
        logger.error(f"Error sending onboarding email to user {user.username}: {e}")