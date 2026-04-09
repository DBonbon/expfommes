# src/main/signals.py
import logging
import requests
from django.conf import settings
from wagtail.signals import page_published, page_unpublished
logger = logging.getLogger(__name__)

def get_page_path(page):
    """Extract the relative path from a Wagtail page."""
    try:
        url = page.full_url
        if not url:
            return None
        from urllib.parse import urlparse
        parsed = urlparse(url)
        return parsed.path
    except Exception as e:
        logger.error(f"Error extracting path from page {page}: {e}")
        return None

def is_nav_relevant_change(instance):
    """
    Returns True if the change affects navigation:
    - title changed
    - slug changed
    - show_in_menus changed
    - page was added or removed
    """
    try:
        old = instance.__class__.objects.get(pk=instance.pk)
        return (
            old.title != instance.title or
            old.slug != instance.slug or
            old.show_in_menus != instance.show_in_menus
        )
    except instance.__class__.DoesNotExist:
        # New page — always nav relevant
        return True

def revalidate_path(nextjs_url, secret, path):
    """Send revalidation request for a single path."""
    try:
        response = requests.post(
            nextjs_url,
            json={'path': path},
            headers={
                'Content-Type': 'application/json',
                'x-revalidate-secret': secret,
            },
            timeout=10,
        )
        if response.status_code == 200:
            logger.info(f"✅ Revalidated: {path}")
        else:
            logger.error(
                f"❌ Revalidation failed for {path}: "
                f"{response.status_code} {response.text}"
            )
    except requests.exceptions.Timeout:
        logger.error(f"❌ Revalidation timeout for {path}")
    except requests.exceptions.RequestException as e:
        logger.error(f"❌ Revalidation request failed for {path}: {e}")

def revalidate_page(sender, instance, **kwargs):
    """
    Called when a page is published or unpublished.
    - Always revalidates the specific page path
    - Also revalidates /en/ and /fr/ (nav source) if nav-relevant change
    """
    nextjs_url = getattr(settings, 'NEXTJS_REVALIDATE_URL', None)
    secret = getattr(settings, 'NEXTJS_REVALIDATE_SECRET', None)

    if not nextjs_url or not secret:
        logger.warning(
            "Revalidation skipped: NEXTJS_REVALIDATE_URL or "
            "NEXTJS_REVALIDATE_SECRET not configured."
        )
        return

    # Always revalidate the specific page
    path = get_page_path(instance)
    if path:
        revalidate_path(nextjs_url, secret, path)
    else:
        logger.warning(f"Could not determine path for page {instance}, skipping.")

    # If nav-relevant change — also revalidate all locale home pages
    # so nav cache is busted on next visit
    if is_nav_relevant_change(instance):
        logger.info(f"Nav-relevant change detected for {instance}, revalidating nav roots.")
        from wagtail.models import Locale
        for locale in Locale.objects.all():
            nav_path = f"/{locale.language_code}/"
            revalidate_path(nextjs_url, secret, nav_path)

# Connect signals
page_published.connect(revalidate_page)
page_unpublished.connect(revalidate_page)