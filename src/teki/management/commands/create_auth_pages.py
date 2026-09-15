# src/teki/management/commands/create_auth_pages.py
# commands/create_auth_pages.py
import importlib
from django.core.management.base import BaseCommand
from django.core.management import call_command
from wagtail.models import Page, Site
from django.apps import apps

def get_snake_from_pascal_case(pascal_string: str) -> str:
    import re
    snake_string = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", pascal_string).lower()
    return snake_string

class Command(BaseCommand):
    help = "Create all predefined auth pages using the new_page command, run migrations, and create Wagtail page instances."
    
    def handle(self, *args, **options):
        # List of page names as requested
        name_placeholders = [
            "Login",
            "Register",
            "Profile",
            "PasswordReset",
            "PasswordResetConfirm",
            "VerificationSent",
            "EmailVerification"
        ]
        
        # Step 1: Create all auth page files using new_page command
        self.stdout.write(self.style.SUCCESS("=== Step 1: Creating auth page files ==="))
        for name in name_placeholders:
            self.stdout.write(self.style.NOTICE(f"Creating page: {name}"))
            call_command("new_page", name=name)
        
        # Step 2: Run migrations to create the database tables
        self.stdout.write(self.style.SUCCESS("=== Step 2: Running migrations ==="))
        call_command("makemigrations")
        call_command("migrate")
        
        # Step 3: Create Directory page
        self.stdout.write(self.style.SUCCESS("=== Step 3: Creating Directory page ==="))
        try:
            call_command("new_page", name="Directory")
            self.stdout.write(self.style.SUCCESS("Directory page created"))
        except Exception as e:
            if "already exist" in str(e).lower() or "already exists" in str(e).lower():
                self.stdout.write(self.style.NOTICE("Directory page already exists"))
            else:
                self.stdout.write(self.style.ERROR(f"Error creating Directory page: {e}"))
        
        # Step 4: Update Directory serializer (MOVED OUTSIDE the try/except)
        self.stdout.write(self.style.SUCCESS("=== Step 4: Updating Directory serializer ==="))
        self.update_directory_serializer()

        # Step 5: Locate parent page (ADD THIS HERE - same level as other steps)
        self.stdout.write(self.style.SUCCESS("=== Step 5: Locating parent page ==="))
        parent_page = self.get_parent_page()
        if parent_page:
            self.stdout.write(self.style.SUCCESS(f"Found parent page: '{parent_page.title}' (ID: {parent_page.id})"))
        else:
            self.stdout.write(self.style.ERROR("Could not locate parent page. Cannot proceed with page creation."))
            return
        
        # Step 6: Create Directory page instance (Auth parent)
        self.stdout.write(self.style.SUCCESS("=== Step 6: Creating Auth Directory page instance ==="))
        self.create_auth_directory_page(parent_page)

        # Step 7: Create auth page instances under Auth directory
        self.stdout.write(self.style.SUCCESS("=== Step 7: Creating auth page instances ==="))
        self.create_auth_page_instances()


    def update_directory_serializer(self):
        """Replace the generated serializer with custom content"""
        serializer_path = "main/pages/directory_serializer.py"
        
        new_content = '''from .base_serializer import BasePageSerializer
from . import HomePage
from wagtail.models import Page
from rest_framework import serializers
from wagtail.rich_text import expand_db_html

class ChildPageSerializer(serializers.ModelSerializer):
    """ Serializer for child pages """
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']

class DirectoryPageSerializer(BasePageSerializer):
    children = serializers.SerializerMethodField()

    class Meta:
        model = HomePage
        fields = BasePageSerializer.Meta.fields + [
            'children',
        ]

    def get_children(self, obj):
        """ Returns the child pages of the directorypage """
        children = obj.get_children().live().in_menu()  # Get only live pages that are in the menu
        return ChildPageSerializer(children, many=True).data
'''
        
        try:
            with open(serializer_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            self.stdout.write(self.style.SUCCESS(f"Updated serializer: {serializer_path}"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error updating serializer: {e}"))


    def get_parent_page(self):
        """Locate the parent page (homepage/root page) where new pages will be added as children"""
        try:
            # Method 1: Try to get the homepage (usually at depth=2)
            parent_page = Page.objects.filter(depth=2).first()
            if parent_page:
                self.stdout.write(self.style.NOTICE(f"Using homepage as parent: {parent_page.title}"))
                return parent_page
            
            # Method 2: Try to get the default site's root page
            default_site = Site.objects.filter(is_default_site=True).first()
            if default_site and default_site.root_page:
                parent_page = default_site.root_page
                self.stdout.write(self.style.NOTICE(f"Using default site root as parent: {parent_page.title}"))
                return parent_page
            
            # Method 3: Get any page that can have children
            parent_page = Page.objects.exclude(depth=1).first()  # Exclude the very root page
            if parent_page:
                self.stdout.write(self.style.NOTICE(f"Using available page as parent: {parent_page.title}"))
                return parent_page
                
            return None
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error locating parent page: {e}"))
            return None
        
    def create_auth_directory_page(self, parent_page):
        """Create a Directory page instance to serve as parent for auth pages"""
        try:
            # Get the DirectoryPage model
            DirectoryPage = apps.get_model('main', 'DirectoryPage')
            
            # Check if Auth directory page already exists
            if DirectoryPage.objects.filter(slug='auth').exists():
                self.stdout.write(self.style.NOTICE("Auth Directory page already exists, skipping creation"))
                return
            
            # Create the Directory page instance
            auth_directory = DirectoryPage(
                title="Auth",
                slug="auth"
            )
            
            # Add it as a child of the parent page (root/homepage)
            parent_page.add_child(instance=auth_directory)
            
            # Publish the page
            auth_directory.save_revision().publish()
            
            self.stdout.write(self.style.SUCCESS(f"Created Auth Directory page: '{auth_directory.title}' (slug: {auth_directory.slug})"))
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error creating Auth Directory page: {e}"))

        
    def create_auth_page_instances(self):
        """Create auth page instances under the Auth directory page"""
        try:
            # Get the Auth directory page as parent
            DirectoryPage = apps.get_model('main', 'DirectoryPage')
            auth_parent = DirectoryPage.objects.get(slug='auth')
            
            # List of page names and their details
            auth_pages = [
                {"name": "Login", "title": "Login", "slug": "login"},
                {"name": "Register", "title": "Register", "slug": "register"},
                {"name": "Profile", "title": "Profile", "slug": "profile"},
                {"name": "PasswordReset", "title": "Password Reset", "slug": "password-reset"},
                {"name": "PasswordResetConfirm", "title": "Password Reset Confirm", "slug": "password-reset-confirm"},
                {"name": "VerificationSent", "title": "Verification Sent", "slug": "verification-sent"},
                {"name": "EmailVerification", "title": "Email Verification", "slug": "email-verification"}
            ]
            
            for page_info in auth_pages:
                try:
                    # Get the page model (e.g., LoginPage, RegisterPage, etc.)
                    page_model_name = f"{page_info['name']}Page"
                    PageModel = apps.get_model('main', page_model_name)
                    
                    # Check if page already exists
                    if PageModel.objects.filter(slug=page_info['slug']).exists():
                        self.stdout.write(self.style.NOTICE(f"{page_info['title']} page already exists, skipping..."))
                        continue
                    
                    # Create the page instance
                    page_instance = PageModel(
                        title=page_info['title'],
                        slug=page_info['slug']
                    )
                    
                    # Add as child of Auth directory page
                    auth_parent.add_child(instance=page_instance)
                    
                    # Publish the page
                    page_instance.save_revision().publish()
                    
                    self.stdout.write(self.style.SUCCESS(f"Created {page_info['title']} page (slug: {page_info['slug']})"))
                    
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f"Error creating {page_info['title']} page: {e}"))
                    
        except DirectoryPage.DoesNotExist:
            self.stdout.write(self.style.ERROR("Auth Directory page not found. Cannot create auth pages."))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error in create_auth_page_instances: {e}"))