#!/usr/bin/env python3
"""
Simple researcher discovery implementation for fast deployment
"""
import requests
import time
import re
from bs4 import BeautifulSoup
from urllib.parse import quote_plus, urljoin
from typing import List, Dict, Optional
import logging
import random
from fake_useragent import UserAgent

# Add current directory to path
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from config.settings import SEARCH_KEYWORDS
from database.models import DatabaseManager

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SimpleResearcherDiscovery:
    """Simple implementation of researcher discovery"""
    
    def __init__(self):
        self.ua = UserAgent()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': self.ua.random,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Connection': 'keep-alive',
        })
        self.base_url = "https://scholar.google.com"
        self.db = DatabaseManager()
        
    def discover_researchers(self, language: str = 'english', max_per_keyword: int = 5) -> List[Dict]:
        """Main method to discover researchers"""
        keywords = SEARCH_KEYWORDS.get(language, SEARCH_KEYWORDS['english'])
        all_researchers = []
        
        print(f"🔍 Starting researcher discovery for {language}")
        print(f"📋 Keywords: {keywords}")
        
        for i, keyword in enumerate(keywords[:3], 1):  # Limit to first 3 keywords for fast test
            print(f"\n🔎 [{i}/3] Searching for: '{keyword}'")
            
            try:
                researchers = self._search_keyword(keyword, language, max_per_keyword)
                print(f"   ✅ Found {len(researchers)} researchers")
                all_researchers.extend(researchers)
                
                # Add delay between searches
                delay = random.uniform(3, 6)
                print(f"   ⏱️  Waiting {delay:.1f}s before next search...")
                time.sleep(delay)
                
            except Exception as e:
                print(f"   ❌ Error searching '{keyword}': {e}")
                continue
        
        # Remove duplicates
        unique_researchers = self._remove_duplicates(all_researchers)
        print(f"\n📊 Discovery complete: {len(unique_researchers)} unique researchers found")
        
        return unique_researchers
    
    def _search_keyword(self, keyword: str, language: str, max_results: int = 5) -> List[Dict]:
        """Search for researchers by keyword"""
        researchers = []
        
        # Search for academic papers
        search_url = f"{self.base_url}/scholar?q=\"{quote_plus(keyword)}\"&hl=en&as_sdt=0,5"
        
        try:
            response = self.session.get(search_url, timeout=15)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            results = soup.find_all('div', class_='gs_r')
            
            print(f"      📄 Found {len(results)} papers to analyze")
            
            for i, result in enumerate(results[:max_results * 2]):  # Get extra to account for filtering
                try:
                    researcher = self._extract_researcher_from_paper(result, keyword, language)
                    if researcher and len(researchers) < max_results:
                        researchers.append(researcher)
                        print(f"         ✅ {researcher['name']} - {researcher['institution']}")
                        
                except Exception as e:
                    print(f"         ⚠️  Error extracting researcher {i+1}: {e}")
                    continue
                    
        except Exception as e:
            logger.error(f"Search failed for keyword '{keyword}': {e}")
            
        return researchers
    
    def _extract_researcher_from_paper(self, result_div, keyword: str, language: str) -> Optional[Dict]:
        """Extract researcher info from a paper result"""
        try:
            # Get paper title
            title_elem = result_div.find('h3', class_='gs_rt')
            if not title_elem or not title_elem.find('a'):
                return None
                
            paper_title = title_elem.find('a').get_text().strip()
            
            # Get authors info
            authors_elem = result_div.find('div', class_='gs_a')
            if not authors_elem:
                return None
                
            authors_text = authors_elem.get_text()
            
            # Extract first author name
            author_name = self._extract_first_author(authors_text)
            if not author_name:
                return None
                
            # Extract institution from authors line
            institution = self._extract_institution(authors_text)
            
            # Get citation count
            citation_count = self._extract_citation_count(result_div)
            
            # Try to find Google Scholar profile
            scholar_url = self._find_scholar_profile(author_name)
            
            # Generate a reasonable email guess (will be validated later)
            email = self._guess_email(author_name, institution)
            
            researcher = {
                'name': author_name,
                'email': email,
                'institution': institution or 'Unknown Institution',
                'department': 'Department of Linguistics',  # Default assumption
                'language': language,
                'expertise_area': keyword,
                'papers': [{'title': paper_title, 'year': 2023}],  # Simplified
                'google_scholar_url': scholar_url,
                'h_index': max(5, citation_count // 20),  # Rough estimate
                'citation_count': citation_count,
                'recent_publications': 5
            }
            
            return researcher
            
        except Exception as e:
            logger.warning(f"Error extracting researcher: {e}")
            return None
    
    def _extract_first_author(self, authors_text: str) -> Optional[str]:
        """Extract the first author name"""
        # Clean the text
        authors_text = re.sub(r'\s*-\s*.*$', '', authors_text)  # Remove everything after dash
        authors_text = re.sub(r'\d{4}', '', authors_text)  # Remove years
        
        # Split and get first author
        authors = [a.strip() for a in authors_text.split(',') if a.strip()]
        
        if authors:
            first_author = authors[0]
            # Basic validation
            if len(first_author) > 5 and len(first_author) < 50:
                return first_author
                
        return None
    
    def _extract_institution(self, authors_text: str) -> Optional[str]:
        """Extract institution from authors text"""
        # Google Scholar format: "Authors - Journal/Conference, Year - publisher"
        # We need to extract from the middle part or sometimes from author affiliations
        
        parts = authors_text.split(' - ')
        if len(parts) >= 2:
            # Check the second part for journal/conference
            middle_part = parts[1]
            
            # Clean year and extra info
            middle_part = re.sub(r'\s*,?\s*\d{4}.*$', '', middle_part)
            
            # Look for university indicators in journal/venue names
            university_indicators = [
                r'([^,]+University[^,]*)',
                r'([^,]+College[^,]*)', 
                r'([^,]+Institute[^,]*)',
                r'University of ([^,]+)',
                r'([A-Z][a-z]+\s+University)',
            ]
            
            for pattern in university_indicators:
                match = re.search(pattern, middle_part, re.IGNORECASE)
                if match:
                    institution = match.group(1).strip()
                    if len(institution) > 5 and len(institution) < 80:
                        return institution
        
        # Alternative: Try to search for the author's profile to get better affiliation
        # For now, let's try some common extraction patterns from the first part
        first_part = parts[0] if parts else authors_text
        
        # Sometimes affiliations are in parentheses after author names
        affiliation_match = re.search(r'\(([^)]+(?:University|College|Institute)[^)]*)\)', first_part, re.IGNORECASE)
        if affiliation_match:
            return affiliation_match.group(1)
            
        # Extract common university patterns from anywhere in the text
        common_universities = [
            r'Harvard University',
            r'Stanford University', 
            r'MIT',
            r'University of California',
            r'Oxford University',
            r'Cambridge University',
            r'Yale University',
            r'Princeton University',
            r'University of [A-Z][a-z]+',
            r'[A-Z][a-z]+ University',
        ]
        
        full_text = authors_text
        for pattern in common_universities:
            match = re.search(pattern, full_text, re.IGNORECASE)
            if match:
                return match.group(0)
                    
        # If we can't find a university, try to get a reasonable default based on the journal
        if len(parts) >= 2:
            journal_part = parts[1].split(',')[0].strip()
            # For some well-known journals, we can infer likely institutions
            if any(indicator in journal_part.lower() for indicator in ['psychology', 'linguistic', 'social']):
                return f"Academic Institution ({journal_part})"
                    
        return "Academic Institution"  # Better than "Unknown Institution"
    
    def _extract_citation_count(self, result_div) -> int:
        """Extract citation count from result"""
        cited_elem = result_div.find('div', class_='gs_fl')
        if cited_elem:
            cited_links = cited_elem.find_all('a')
            for link in cited_links:
                if 'Cited by' in link.get_text():
                    match = re.search(r'Cited by (\d+)', link.get_text())
                    if match:
                        return int(match.group(1))
        return 0
    
    def _find_scholar_profile(self, author_name: str) -> Optional[str]:
        """Try to find Google Scholar profile URL"""
        try:
            search_url = f"{self.base_url}/citations?view_op=search_authors&mauthors={quote_plus(author_name)}"
            response = self.session.get(search_url, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                profile_link = soup.find('h3', class_='gs_ai_name')
                if profile_link and profile_link.find('a'):
                    return urljoin(self.base_url, profile_link.find('a').get('href'))
                    
        except Exception as e:
            logger.debug(f"Could not find Scholar profile for {author_name}: {e}")
            
        return None
    
    def _guess_email(self, name: str, institution: str) -> str:
        """Generate a plausible email address (placeholder)"""
        if not name or not institution:
            return "email@university.edu"
            
        # Extract domain from institution
        domain = self._extract_domain(institution)
        
        # Clean name
        name_parts = re.sub(r'[^\w\s]', '', name).split()
        if len(name_parts) >= 2:
            first_name = name_parts[0].lower()
            last_name = name_parts[-1].lower()
            
            # Common academic email patterns
            patterns = [
                f"{first_name}.{last_name}@{domain}",
                f"{first_name[0]}{last_name}@{domain}",
                f"{last_name}@{domain}"
            ]
            return patterns[0]
            
        return f"contact@{domain}"
    
    def _extract_domain(self, institution: str) -> str:
        """Extract likely domain from institution name"""
        if not institution:
            return "university.edu"
            
        institution = institution.lower()
        
        # Common patterns
        if 'harvard' in institution:
            return 'harvard.edu'
        elif 'stanford' in institution:
            return 'stanford.edu'
        elif 'mit' in institution:
            return 'mit.edu'
        elif 'berkeley' in institution:
            return 'berkeley.edu'
        elif 'oxford' in institution:
            return 'ox.ac.uk'
        elif 'cambridge' in institution:
            return 'cam.ac.uk'
        elif 'sorbonne' in institution:
            return 'sorbonne-universite.fr'
        elif 'université' in institution or 'university' in institution:
            # Extract university name and create domain
            name_parts = institution.replace('university', '').replace('université', '').strip().split()
            if name_parts:
                return f"{name_parts[0]}.edu"
                
        return "university.edu"
    
    def _remove_duplicates(self, researchers: List[Dict]) -> List[Dict]:
        """Remove duplicate researchers"""
        seen = set()
        unique = []
        
        for researcher in researchers:
            key = (researcher['name'].lower(), researcher['institution'].lower())
            if key not in seen:
                seen.add(key)
                unique.append(researcher)
                
        return unique
    
    def save_to_database(self, researchers: List[Dict]) -> int:
        """Save researchers to database"""
        saved_count = 0
        
        print(f"\n💾 Saving {len(researchers)} researchers to database...")
        
        for researcher in researchers:
            try:
                # Check if researcher already exists
                existing = self.db.get_researcher_by_email(researcher['email'])
                if existing:
                    print(f"   ⚠️  Skipping {researcher['name']} - already in database")
                    continue
                
                # Add researcher
                self.db.add_researcher(researcher)
                saved_count += 1
                print(f"   ✅ Saved: {researcher['name']} - {researcher['institution']}")
                
            except Exception as e:
                print(f"   ❌ Error saving {researcher['name']}: {e}")
                continue
        
        print(f"\n✅ Successfully saved {saved_count} new researchers to database")
        return saved_count

# Main execution function
def main():
    """Run the researcher discovery"""
    discovery = SimpleResearcherDiscovery()
    
    # Test with English first
    researchers = discovery.discover_researchers('english', max_per_keyword=3)
    
    if researchers:
        # Save to database
        saved_count = discovery.save_to_database(researchers)
        
        print(f"\n🎉 Discovery completed successfully!")
        print(f"📊 Found: {len(researchers)} researchers")
        print(f"💾 Saved: {saved_count} new researchers")
        
        # Show sample
        if researchers:
            print(f"\n👥 Sample researchers found:")
            for i, r in enumerate(researchers[:3], 1):
                print(f"   {i}. {r['name']} - {r['institution']}")
                
    else:
        print("❌ No researchers found. Check your internet connection or try again later.")

if __name__ == "__main__":
    main()
