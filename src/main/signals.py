# src/main/signals.py
import logging
import requests
from django.conf import settings
from wagtail.signals import page_published, page_unpublished

logger = logging.getLogger(__name__)


def get_page_path(page):
    """Extract the relative path from a Wagtail page."""
    try:
        # full_url returns something like https://www.fommes.org/en/about/
        # We need just /en/about/
        url = page.full_url
        if not url:
            return None
        # Strip the domain, keep the path
        from urllib.parse import urlparse
        parsed = urlparse(url)
        return parsed.path
    except Exception as e:
        logger.error(f"Error extracting path from page {page}: {e}")
        return None


def revalidate_page(sender, instance, **kwargs):
    """
    Called when a page is published or unpublished.
    Sends a POST request to Next.js revalidation endpoint.
    """
    nextjs_url = getattr(settings, 'NEXTJS_REVALIDATE_URL', None)
    secret = getattr(settings, 'NEXTJS_REVALIDATE_SECRET', None)

    if not nextjs_url or not secret:
        logger.warning(
            "Revalidation skipped: NEXTJS_REVALIDATE_URL or "
            "NEXTJS_REVALIDATE_SECRET not configured."
        )
        return

    path = get_page_path(instance)
    if not path:
        logger.warning(f"Could not determine path for page {instance}, skipping revalidation.")
        return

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


# Connect signals
page_published.connect(revalidate_page)
page_unpublished.connect(revalidate_page)