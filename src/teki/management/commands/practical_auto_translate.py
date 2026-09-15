# src/teki/management/commands/practical_auto_translate.py
# myapp/management/commands/practical_auto_translate.py

from django.core.management.base import BaseCommand
from django.utils import timezone
from django.db import transaction
from datetime import timedelta
from wagtail.models import Page, Locale
from wagtail_localize.models import TranslationSource, Translation
from main.pages.home import HomePage
import logging
import time

logger = logging.getLogger(__name__)

class MockTranslator:
    """Real Google Translate with fallback"""
    
    def __init__(self, use_google=True):
        self.use_google = use_google
        if use_google:
            try:
                from googletrans import Translator
                self.google_translator = Translator()
            except ImportError:
                self.use_google = False
    
    def translate(self, text, dest):
        if self.use_google and hasattr(self, 'google_translator'):
            try:
                result = self.google_translator.translate(text, dest=dest)
                return result
            except Exception:
                pass
        
        # Simple fallback if Google Translate fails
        class Result:
            def __init__(self, text):
                self.text = text
        
        return Result(f"[{dest.upper()}] {text}")  # Only for failures
    
class Command(BaseCommand):
    help = 'Practical auto-translation that handles real-world requirements'

    def add_arguments(self, parser):
        parser.add_argument('--days-back', type=int, default=1)
        parser.add_argument('--source-locale', type=str, default='en')
        parser.add_argument('--target-locales', nargs='+', default=['fr', 'he'])
        parser.add_argument('--dry-run', action='store_true')
        parser.add_argument('--use-mock', action='store_true',
                        help='Use mock translator instead of Google Translate')

    def handle(self, *args, **options):
        days_back = options['days_back']
        source_locale_code = options['source_locale']
        target_locale_codes = options['target_locales']
        dry_run = options['dry_run']
        
        # Use Google Translate by default, mock only if --use-mock flag is used
        use_google = not options['use_mock']
        translator = MockTranslator(use_google=use_google)
        
        if use_google:
            self.stdout.write("Using Google Translate")
        else:
            self.stdout.write("Using mock translator")
    
        try:
            source_locale = Locale.objects.get(language_code=source_locale_code)
        except Locale.DoesNotExist:
            self.stdout.write(self.style.ERROR(f"Source locale '{source_locale_code}' not found"))
            return

        threshold_date = timezone.now() - timedelta(days=days_back)
        
        # Find pages that need translation (all page types, not just HomePage)
        new_pages = Page.objects.filter(
            live=True,
            first_published_at__gte=threshold_date,
            locale=source_locale
        ).specific()

        self.stdout.write(f"Found {new_pages.count()} pages to translate")

        success_count = 0
        error_count = 0

        for page in new_pages:
            self.stdout.write(f"\nProcessing: {page.title} (ID: {page.id}) - {type(page).__name__}")
            
            try:
                result = self.process_page_translation(
                    page, 
                    target_locale_codes, 
                    translator, 
                    dry_run
                )
                if result:
                    success_count += 1
                    self.stdout.write(self.style.SUCCESS(f"  ✓ Successfully processed"))
                else:
                    self.stdout.write(f"  - No translations needed")
            except Exception as e:
                error_count += 1
                logger.error(f"Failed to process page {page.id}: {str(e)}")
                self.stdout.write(self.style.ERROR(f"  ✗ Error: {str(e)}"))

        self.stdout.write(f"\n=== SUMMARY ===")
        self.stdout.write(f"Successfully processed: {success_count}")
        self.stdout.write(f"Errors: {error_count}")

    def process_page_translation(self, source_page, target_locales, translator, dry_run):
        """Process translation for a single page"""
        
        translations_created = False

        for locale_code in target_locales:
            try:
                target_locale = Locale.objects.get(language_code=locale_code)
            except Locale.DoesNotExist:
                self.stdout.write(f"    Target locale '{locale_code}' not found, skipping")
                continue

            # Convert alias to translatable if needed
            if not dry_run:
                target_page = self.convert_alias_to_translatable(source_page, target_locale)
                if not target_page:
                    continue
            else:
                # For dry-run, just check if target page exists
                target_page = Page.objects.filter(
                    translation_key=source_page.translation_key,
                    locale=target_locale
                ).first()
                if not target_page:
                    self.stdout.write(f"    No target page found for {locale_code}")
                    continue
                if target_page.alias_of:
                    self.stdout.write(f"    Would convert alias to translatable page")

            # Get or create translation source
            try:
                source = TranslationSource.objects.get_for_instance(source_page)
            except Exception:
                if not dry_run:
                    source = TranslationSource.get_or_create_from_instance(source_page)[0]
                else:
                    self.stdout.write(f"    Would create translation source")
                    translations_created = True
                    continue

            # Get translation record
            translation = Translation.objects.filter(
                source=source,
                target_locale=target_locale
            ).first()

            if not translation:
                if not dry_run:
                    self.stdout.write(f"    Creating translation record for {locale_code}")
                    translation, created = Translation.objects.get_or_create(
                        source=source,
                        target_locale=target_locale,
                        defaults={'enabled': True}
                    )
                else:
                    self.stdout.write(f"    Would create translation record for {locale_code}")
                    translations_created = True
                    continue

            if not dry_run:
                with transaction.atomic():
                    success = self.translate_page_content(
                        source,
                        translation,
                        translator,
                        locale_code
                    )
                    if success:
                        translations_created = True
                        self.stdout.write(f"    ✓ Translated content to {locale_code}")
                        
                        # Publish the translated page
                        target_page.refresh_from_db()
                        if target_page.has_unpublished_changes:
                            revision = target_page.save_revision()
                            revision.publish()
                            self.stdout.write(f"    ✓ Published {locale_code} translation")
                    else:
                        self.stdout.write(f"    - No content translated for {locale_code}")
            else:
                self.stdout.write(f"    Would translate content to {locale_code}")
                translations_created = True

        return translations_created

    def translate_page_content(self, source, translation, translator, target_locale_code):
        """Translate page content using the PO file approach"""
        
        # Export PO file
        po_file = translation.export_po()
        if not po_file:
            return False

        self.stdout.write(f"      Processing {len(po_file)} PO entries")
        translated_count = 0

        for entry in po_file:
            if not entry.msgid or entry.msgstr:  # Skip empty or already translated
                continue

            # Handle different types of content
            translated_text = self.translate_entry(entry, translator, target_locale_code)
            
            if translated_text:
                entry.msgstr = translated_text
                translated_count += 1

        if translated_count > 0:
            self.stdout.write(f"      Translated {translated_count} entries")
            
            # Import the translated PO file
            try:
                warnings = translation.import_po(
                    po=po_file,
                    delete=False,
                    user=None,
                    translation_type="machine",
                    tool_name="Auto Translator"
                )
                
                if warnings:
                    for warning in warnings:
                        self.stdout.write(f"      Warning: {warning}")
                
                return True
            except Exception as e:
                logger.error(f"Failed to import PO: {str(e)}")
                return False
        
        return False

    def translate_entry(self, entry, translator, target_locale_code):
        """Translate a single PO entry with special handling for different content types"""
        
        text = entry.msgid.strip()
        if not text:
            return None

        # Get context path if available
        context_path = getattr(entry, 'msgctxt', '') or ''
        
        # Special handling for icon names - keep them unchanged
        if 'icon.icon_name' in context_path:
            self.stdout.write(f"        Icon name (unchanged): {text}")
            return text  # Return same value for icon names
        
        # Special handling for slugs - keep them unchanged
        if context_path == 'slug':
            self.stdout.write(f"        Slug (unchanged): {text}")
            return text
        
        # Special handling for internal page references
        if 'cta_page' in context_path or 'page_link' in context_path:
            # For now, keep page references unchanged
            # TODO: Implement page reference translation to target locale
            self.stdout.write(f"        Page reference (unchanged): {text}")
            return text
        
        # Special handling for URLs - keep unchanged
        if any(url_indicator in context_path.lower() for url_indicator in ['url', 'link', 'href']):
            self.stdout.write(f"        URL (unchanged): {text}")
            return text
        
        # Regular text translation
        try:
            # Add small delay to avoid rate limiting
            time.sleep(0.05)
            
            translated = translator.translate(text, dest=target_locale_code).text
            self.stdout.write(f"        Translated: '{text}' → '{translated}'")
            return translated
            
        except Exception as e:
            logger.warning(f"Failed to translate '{text}': {str(e)}")
            return None

    def find_page_in_target_locale(self, source_page_reference, target_locale):
        """Find the equivalent page in the target locale"""
        # This is for future implementation of page reference translation
        # For now, we keep page references unchanged
        try:
            if hasattr(source_page_reference, 'translation_key'):
                target_page = Page.objects.filter(
                    translation_key=source_page_reference.translation_key,
                    locale=target_locale
                ).first()
                return target_page
        except Exception:
            pass
        return None
    
    def convert_alias_to_translatable(self, source_page, target_locale):
        """Convert alias page to translatable page if needed"""
    
        # Find the target page (alias)
        target_page = Page.objects.filter(
            translation_key=source_page.translation_key,
            locale=target_locale
        ).first()
        
        if not target_page:
            self.stdout.write(f"      No target page found for {target_locale.language_code}")
            return None
        
        if not target_page.alias_of:
            self.stdout.write(f"      Target page already translatable")
            return target_page
        
        # Convert alias to translatable
        self.stdout.write(f"      Converting alias to translatable page...")
        
        try:
            # Create translation source
            translation_source = TranslationSource.get_or_create_from_instance(source_page)[0]
            
            # Create translation record
            translation, created = Translation.objects.get_or_create(
                source=translation_source,
                target_locale=target_locale,
                defaults={'enabled': True}
            )
            
            # Convert alias to real page
            translation.save_target()
            
            self.stdout.write(f"      ✓ Converted alias to translatable page")
            return target_page
            
        except Exception as e:
            self.stdout.write(f"      ✗ Failed to convert alias: {e}")
            return None


# Utility command to test on a single page
class TestSinglePageTranslationCommand(BaseCommand):
    help = 'Test translation on a single page'

def add_arguments(self, parser):
    parser.add_argument('--days-back', type=int, default=1)
    parser.add_argument('--source-locale', type=str, default='en')
    parser.add_argument('--target-locales', nargs='+', default=['fr', 'he'])
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--use-mock', action='store_true',
                    help='Use mock translator instead of Google Translate')

def handle(self, *args, **options):
    days_back = options['days_back']
    source_locale_code = options['source_locale']
    target_locale_codes = options['target_locales']
    dry_run = options['dry_run']
    
    # Initialize translator properly
    use_google = not options['use_mock']
    translator = MockTranslator(use_google=use_google)
    
    if use_google:
        self.stdout.write("Using Google Translate")
    else:
        self.stdout.write("Using mock translator")
    
    # Remove the misplaced code about page_id and TestSinglePageTranslationCommand
    # That belongs in a different command
    
    try:
        source_locale = Locale.objects.get(language_code=source_locale_code)
    except Locale.DoesNotExist:
        self.stdout.write(self.style.ERROR(f"Source locale '{source_locale_code}' not found"))
        return
    
# Quick status check command
class CheckTranslationStatusCommand(BaseCommand):
    help = 'Check translation status across locales'

    def handle(self, *args, **options):
        locales = Locale.objects.all()
        
        self.stdout.write("=== TRANSLATION STATUS ===")
        for locale in locales:
            page_count = Page.objects.filter(locale=locale, live=True).count()
            alias_count = Page.objects.filter(locale=locale, alias_of__isnull=False).count()
            translated_count = page_count - alias_count
            
            self.stdout.write(f"\n{locale.language_code.upper()}:")
            self.stdout.write(f"  Total pages: {page_count}")
            self.stdout.write(f"  Alias pages: {alias_count}")
            self.stdout.write(f"  Translated pages: {translated_count}")
            
            if page_count > 0:
                percentage = (translated_count / page_count) * 100
                self.stdout.write(f"  Translation rate: {percentage:.1f}%")