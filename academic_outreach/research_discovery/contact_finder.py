"""
Contact finder for extracting email addresses from academic profiles
"""
import requests
import re
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import logging
from typing import List, Optional, Dict
from email_validator import validate_email, EmailNotValidError

from ..config.settings import SEARCH_CONFIG

logger = logging.getLogger(__name__)


class ContactFinder:
    """
    Find email addresses for researchers from various sources
    """
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
        # Common email patterns
        self.email_patterns = [
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            r'\b[A-Za-z0-9._%+-]+\s*\[at\]\s*[A-Za-z0-9.-]+\s*\[dot\]\s*[A-Z|a-z]{2,}\b',
            r'\b[A-Za-z0-9._%+-]+\s*@\s*[A-Za-z0-9.-]+\s*\.\s*[A-Z|a-z]{2,}\b',
        ]
        
    def find_contact_info(self, researcher_data: Dict) -> Dict:
        """
        Find contact information for a researcher
        
        Args:
            researcher_data: Dictionary containing researcher information
            
        Returns:
            Updated researcher data with contact information
        """
        name = researcher_data.get('name', '')
        institution = researcher_data.get('institution', '')
        google_scholar_url = researcher_data.get('google_scholar_url', '')
        
        # Try multiple sources for email
        email = None
        contact_sources = []
        
        # 1. Try Google Scholar profile
        if google_scholar_url:
            email = self._extract_email_from_scholar_profile(google_scholar_url)
            if email:
                contact_sources.append('google_scholar')
        
        # 2. Try university directory
        if not email and institution:
            email = self._find_email_in_university_directory(name, institution)
            if email:
                contact_sources.append('university_directory')
        
        # 3. Try general web search
        if not email:
            email = self._find_email_via_web_search(name, institution)
            if email:
                contact_sources.append('web_search')
        
        # 4. Try to construct email based on common patterns
        if not email and institution:
            email = self._construct_email_patterns(name, institution)
            if email:
                contact_sources.append('constructed')
        
        # Validate email
        if email:
            email = self._validate_email(email)
        
        # Update researcher data
        researcher_data['email'] = email or ''
        researcher_data['contact_sources'] = contact_sources
        researcher_data['email_confidence'] = self._calculate_email_confidence(contact_sources)
        
        return researcher_data
    
    def _extract_email_from_scholar_profile(self, scholar_url: str) -> Optional[str]:
        """
        Extract email from Google Scholar profile
        """
        try:
            response = self.session.get(scholar_url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Look for email in various places
            text_content = soup.get_text()
            emails = self._extract_emails_from_text(text_content)
            
            if emails:
                return emails[0]  # Return first valid email
                
            # Check for "Verified email" links
            verified_email = soup.find('div', {'id': 'gsc_prf_ivh'})
            if verified_email:
                email_text = verified_email.get_text()
                emails = self._extract_emails_from_text(email_text)
                if emails:
                    return emails[0]
            
            time.sleep(1)  # Rate limiting
            return None
            
        except Exception as e:
            logger.warning(f"Error extracting email from Scholar profile {scholar_url}: {e}")
            return None
    
    def _find_email_in_university_directory(self, name: str, institution: str) -> Optional[str]:
        """
        Search university directories for email
        """
        try:
            # Extract university domain
            domain = self._extract_university_domain(institution)
            if not domain:
                return None
            
            # Common university directory patterns
            search_urls = [
                f"https://{domain}/directory",
                f"https://{domain}/people",
                f"https://{domain}/faculty",
                f"https://directory.{domain}",
                f"https://people.{domain}",
            ]
            
            for search_url in search_urls:
                try:
                    # Search for the person
                    search_response = self.session.get(
                        search_url, 
                        params={'q': name, 'search': name},
                        timeout=10
                    )
                    
                    if search_response.status_code == 200:
                        soup = BeautifulSoup(search_response.content, 'html.parser')
                        emails = self._extract_emails_from_text(soup.get_text())
                        
                        # Filter emails that match the domain
                        domain_emails = [email for email in emails if domain in email.lower()]
                        if domain_emails:
                            return domain_emails[0]
                    
                    time.sleep(2)  # Rate limiting
                    
                except Exception as e:
                    logger.debug(f"Error searching {search_url}: {e}")
                    continue
            
            return None
            
        except Exception as e:
            logger.warning(f"Error finding email in university directory for {name}: {e}")
            return None
    
    def _find_email_via_web_search(self, name: str, institution: str) -> Optional[str]:
        """
        Use web search to find email (using DuckDuckGo to avoid Google rate limits)
        """
        try:
            # Construct search query
            query = f'"{name}" "{institution}" email contact'
            
            # Use DuckDuckGo search
            search_url = "https://duckduckgo.com/html/"
            search_params = {'q': query}
            
            response = self.session.get(search_url, params=search_params, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract text from search results
            text_content = soup.get_text()
            emails = self._extract_emails_from_text(text_content)
            
            # Filter relevant emails (should contain name or institution keywords)
            relevant_emails = []
            name_parts = name.lower().split()
            institution_parts = institution.lower().split()
            
            for email in emails:
                email_lower = email.lower()
                if any(part in email_lower for part in name_parts) or \
                   any(part in email_lower for part in institution_parts):
                    relevant_emails.append(email)
            
            time.sleep(3)  # Respectful delay
            
            return relevant_emails[0] if relevant_emails else None
            
        except Exception as e:
            logger.warning(f"Error in web search for {name}: {e}")
            return None
    
    def _construct_email_patterns(self, name: str, institution: str) -> Optional[str]:
        """
        Construct possible email patterns based on name and institution
        """
        try:
            domain = self._extract_university_domain(institution)
            if not domain:
                return None
            
            # Clean name
            name_parts = re.sub(r'[^\w\s]', '', name).split()
            if len(name_parts) < 2:
                return None
            
            first_name = name_parts[0].lower()
            last_name = name_parts[-1].lower()
            
            # Common email patterns
            patterns = [
                f"{first_name}.{last_name}@{domain}",
                f"{first_name[0]}.{last_name}@{domain}",
                f"{first_name}{last_name}@{domain}",
                f"{first_name[0]}{last_name}@{domain}",
                f"{last_name}@{domain}",
                f"{first_name}@{domain}",
            ]
            
            # Test patterns (very basic - in production, you might want to verify these)
            for pattern in patterns:
                if self._is_plausible_email(pattern):
                    return pattern
            
            return None
            
        except Exception as e:
            logger.warning(f"Error constructing email patterns for {name}: {e}")
            return None
    
    def _extract_university_domain(self, institution: str) -> Optional[str]:
        """
        Extract university domain from institution name
        """
        # Common university domain mappings
        domain_mappings = {
            'harvard': 'harvard.edu',
            'stanford': 'stanford.edu',
            'mit': 'mit.edu',
            'berkeley': 'berkeley.edu',
            'yale': 'yale.edu',
            'princeton': 'princeton.edu',
            'columbia': 'columbia.edu',
            'chicago': 'uchicago.edu',
            'penn': 'upenn.edu',
            'caltech': 'caltech.edu',
            'cornell': 'cornell.edu',
            'university of california': 'ucla.edu',
            'new york university': 'nyu.edu',
            'cambridge': 'cam.ac.uk',
            'oxford': 'ox.ac.uk',
            'sorbonne': 'sorbonne-universite.fr',
            'tel aviv': 'tau.ac.il',
            'hebrew university': 'huji.ac.il',
            'max planck': 'mpg.de',
        }
        
        institution_lower = institution.lower()
        
        for key, domain in domain_mappings.items():
            if key in institution_lower:
                return domain
        
        # Try to extract from common patterns
        if '.edu' in institution_lower:
            match = re.search(r'(\w+\.edu)', institution_lower)
            if match:
                return match.group(1)
        
        if '.ac.uk' in institution_lower:
            match = re.search(r'(\w+\.ac\.uk)', institution_lower)
            if match:
                return match.group(1)
        
        return None
    
    def _extract_emails_from_text(self, text: str) -> List[str]:
        """
        Extract email addresses from text using regex patterns
        """
        emails = []
        
        for pattern in self.email_patterns:
            matches = re.findall(pattern, text)
            emails.extend(matches)
        
        # Clean and validate emails
        cleaned_emails = []
        for email in emails:
            # Clean obfuscated emails
            email = re.sub(r'\s*\[at\]\s*', '@', email)
            email = re.sub(r'\s*\[dot\]\s*', '.', email)
            email = re.sub(r'\s+', '', email)
            
            if self._is_plausible_email(email):
                cleaned_emails.append(email.lower())
        
        # Remove duplicates
        return list(set(cleaned_emails))
    
    def _is_plausible_email(self, email: str) -> bool:
        """
        Check if email looks plausible (basic validation)
        """
        try:
            # Basic regex check
            if not re.match(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}$', email):
                return False
            
            # Check for common invalid patterns
            if email.count('@') != 1:
                return False
            
            if email.startswith('@') or email.endswith('@'):
                return False
            
            # Check domain part
            domain = email.split('@')[1]
            if '.' not in domain:
                return False
            
            # Exclude common non-email patterns
            exclude_patterns = [
                'example.com',
                'test.com',
                'email.com',
                'mail.com',
                'contact.com'
            ]
            
            if any(pattern in email.lower() for pattern in exclude_patterns):
                return False
            
            return True
            
        except Exception:
            return False
    
    def _validate_email(self, email: str) -> Optional[str]:
        """
        Validate email using email-validator library
        """
        try:
            # Use email-validator for thorough validation
            valid = validate_email(email)
            return valid.email
        except EmailNotValidError:
            logger.debug(f"Invalid email: {email}")
            return None
        except Exception as e:
            logger.warning(f"Error validating email {email}: {e}")
            return email  # Return original if validation fails
    
    def _calculate_email_confidence(self, sources: List[str]) -> float:
        """
        Calculate confidence score for email based on sources
        """
        confidence_scores = {
            'google_scholar': 0.9,
            'university_directory': 0.8,
            'web_search': 0.6,
            'constructed': 0.3,
        }
        
        if not sources:
            return 0.0
        
        # Use highest confidence source
        max_confidence = max(confidence_scores.get(source, 0.0) for source in sources)
        return max_confidence
    
    def batch_find_contacts(self, researchers: List[Dict]) -> List[Dict]:
        """
        Find contacts for a batch of researchers
        """
        updated_researchers = []
        
        for i, researcher in enumerate(researchers):
            try:
                updated_researcher = self.find_contact_info(researcher)
                updated_researchers.append(updated_researcher)
                
                # Progress logging
                if (i + 1) % 10 == 0:
                    logger.info(f"Processed {i + 1}/{len(researchers)} researchers")
                
                # Rate limiting
                time.sleep(1)
                
            except Exception as e:
                logger.error(f"Error processing researcher {researcher.get('name', 'Unknown')}: {e}")
                updated_researchers.append(researcher)  # Add without email
        
        return updated_researchers
