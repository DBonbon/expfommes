"""
Research discovery engine for finding academics working on inclusive language
"""
import requests
from bs4 import BeautifulSoup
import time
import re
import json
from typing import List, Dict, Optional, Any
import logging
from urllib.parse import urljoin, urlparse
from fake_useragent import UserAgent
import pandas as pd

from config.settings import SEARCH_KEYWORDS, DELAY_BETWEEN_REQUESTS
from database.models import db

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ResearcherDiscovery:
    """Main class for discovering researchers"""
    
    def __init__(self):
        self.ua = UserAgent()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': self.ua.random
        })
        
    def search_google_scholar(self, keywords: List[str], language: str, max_results: int = 50) -> List[Dict[str, Any]]:
        """Search Google Scholar for researchers"""
        researchers = []
        
        for keyword in keywords:
            try:
                logger.info(f"Searching Google Scholar for: {keyword} ({language})")
                
                # Construct search URL
                search_url = f"https://scholar.google.com/scholar?q=\"{keyword}\"&hl=en&as_sdt=0,5"
                
                response = self.session.get(search_url)
                if response.status_code != 200:
                    logger.warning(f"Failed to search for {keyword}: {response.status_code}")
                    continue
                
                soup = BeautifulSoup(response.content, 'html.parser')
                results = soup.find_all('div', class_='gs_r')
                
                for result in results[:max_results//len(keywords)]:
                    researcher_data = self._extract_researcher_from_scholar_result(result, keyword, language)
                    if researcher_data:
                        researchers.append(researcher_data)
                
                # Rate limiting
                time.sleep(DELAY_BETWEEN_REQUESTS)
                
            except Exception as e:
                logger.error(f"Error searching for {keyword}: {e}")
                continue
        
        return researchers

    def _extract_researcher_from_scholar_result(self, result, keyword: str, language: str) -> Optional[Dict[str, Any]]:
        """Extract researcher information from Google Scholar result"""
        try:
            # Extract title and link
            title_elem = result.find('h3', class_='gs_rt')
            if not title_elem:
                return None
            
            title = title_elem.get_text(strip=True)
            link_elem = title_elem.find('a')
            paper_url = link_elem['href'] if link_elem else None
            
            # Extract authors
            authors_elem = result.find('div', class_='gs_a')
            authors_text = authors_elem.get_text(strip=True) if authors_elem else ""
            
            # Extract first author name
            author_name = self._extract_first_author(authors_text)
            if not author_name:
                return None
            
            # Extract institution
            institution = self._extract_institution(authors_text)
            
            # Extract publication year
            year = self._extract_year(authors_text)
            
            # Extract citation count
            citation_elem = result.find('div', class_='gs_fl')
            citation_count = self._extract_citation_count(citation_elem)
            
            # Try to find researcher profile
            profile_url = self._find_researcher_profile(author_name, institution)
            
            # Try to extract email
            email = self._find_researcher_email(author_name, institution)
            
            researcher_data = {
                'name': author_name,
                'email': email,
                'institution': institution,
                'language': language,
                'expertise_area': keyword,
                'papers': [{'title': title, 'url': paper_url, 'year': year}],
                'google_scholar_url': profile_url,
                'citation_count': citation_count,
                'source_urls': [paper_url] if paper_url else [],
                'data_quality_score': self._calculate_quality_score(author_name, email, institution, citation_count)
            }
            
            return researcher_data
            
        except Exception as e:
            logger.error(f"Error extracting researcher data: {e}")
            return None

    def _extract_first_author(self, authors_text: str) -> Optional[str]:
        """Extract the first author name from authors text"""
        try:
            # Common patterns for author names
            # "Name1, Name2 - Institution - Year"
            # "Name1 - Institution"
            
            # Split by common separators
            parts = re.split(r'[-–—,]', authors_text)
            if parts:
                first_part = parts[0].strip()
                
                # Clean up the name (remove et al, dates, etc.)
                name = re.sub(r'\bet al\.?|\d{4}|\.\.\.|…', '', first_part).strip()
                
                # Check if it looks like a name (has at least first and last name)
                if len(name.split()) >= 2 and not any(char.isdigit() for char in name):
                    return name
                    
        except Exception as e:
            logger.error(f"Error extracting author name: {e}")
        
        return None

    def _extract_institution(self, authors_text: str) -> Optional[str]:
        """Extract institution from authors text"""
        try:
            # Look for university, college, institute patterns
            institution_patterns = [
                r'University of [^-,]+',
                r'[^-,]+ University',
                r'[^-,]+ College',
                r'[^-,]+ Institute',
                r'[^-,]+ Academia',
                r'[^-,]+ School',
            ]
            
            for pattern in institution_patterns:
                match = re.search(pattern, authors_text, re.IGNORECASE)
                if match:
                    return match.group().strip()
            
            # Fallback: look for text between dashes that might be institution
            parts = re.split(r'[-–—]', authors_text)
            if len(parts) >= 2:
                potential_institution = parts[1].strip()
                if len(potential_institution) > 5 and not potential_institution.isdigit():
                    return potential_institution
                    
        except Exception as e:
            logger.error(f"Error extracting institution: {e}")
        
        return None

    def _extract_year(self, authors_text: str) -> Optional[int]:
        """Extract publication year"""
        try:
            year_match = re.search(r'\b(19|20)\d{2}\b', authors_text)
            if year_match:
                return int(year_match.group())
        except Exception as e:
            logger.error(f"Error extracting year: {e}")
        
        return None

    def _extract_citation_count(self, citation_elem) -> int:
        """Extract citation count from citation element"""
        try:
            if citation_elem:
                cite_text = citation_elem.get_text()
                cite_match = re.search(r'Cited by (\d+)', cite_text)
                if cite_match:
                    return int(cite_match.group(1))
        except Exception as e:
            logger.error(f"Error extracting citation count: {e}")
        
        return 0

    def _find_researcher_profile(self, name: str, institution: str) -> Optional[str]:
        """Try to find researcher's Google Scholar profile"""
        try:
            # Search for the researcher's profile
            search_query = f"{name} {institution if institution else ''}"
            profile_search_url = f"https://scholar.google.com/citations?mauthors={search_query}"
            
            response = self.session.get(profile_search_url)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                profile_links = soup.find_all('a', href=re.compile(r'/citations\?user='))
                
                if profile_links:
                    return f"https://scholar.google.com{profile_links[0]['href']}"
            
            time.sleep(DELAY_BETWEEN_REQUESTS)
            
        except Exception as e:
            logger.error(f"Error finding researcher profile: {e}")
        
        return None

    def _find_researcher_email(self, name: str, institution: str) -> Optional[str]:
        """Try to find researcher's email address"""
        try:
            if not institution:
                return None
            
            # Try common university directory patterns
            domain = self._extract_domain_from_institution(institution)
            if domain:
                # Search for faculty page
                search_queries = [
                    f"site:{domain} \"{name}\" email",
                    f"site:{domain} \"{name}\" contact",
                    f"site:{domain} \"{name}\" faculty"
                ]
                
                for query in search_queries:
                    email = self._search_for_email(query, name)
                    if email:
                        return email
                    
                    time.sleep(DELAY_BETWEEN_REQUESTS)
            
        except Exception as e:
            logger.error(f"Error finding researcher email: {e}")
        
        return None

    def _extract_domain_from_institution(self, institution: str) -> Optional[str]:
        """Extract domain from institution name"""
        try:
            # Common university domain patterns
            institution_lower = institution.lower()
            
            if 'university' in institution_lower:
                words = institution_lower.split()
                if 'of' in words:
                    # "University of X" -> x.edu
                    idx = words.index('of')
                    if idx + 1 < len(words):
                        return f"{words[idx + 1]}.edu"
                else:
                    # "X University" -> x.edu
                    for word in words:
                        if word not in ['university', 'the', 'of', 'at']:
                            return f"{word}.edu"
            
        except Exception as e:
            logger.error(f"Error extracting domain: {e}")
        
        return None

    def _search_for_email(self, query: str, name: str) -> Optional[str]:
        """Search for email address using search query"""
        try:
            # This would need to be implemented with a proper search API
            # For now, return None as we can't do Google search directly
            return None
            
        except Exception as e:
            logger.error(f"Error searching for email: {e}")
        
        return None

    def _calculate_quality_score(self, name: str, email: str, institution: str, citation_count: int) -> float:
        """Calculate data quality score (0-1)"""
        score = 0.0
        
        # Name quality (0.3)
        if name and len(name.split()) >= 2:
            score += 0.3
        
        # Email availability (0.4)
        if email and '@' in email:
            score += 0.4
        
        # Institution availability (0.2)
        if institution and len(institution) > 5:
            score += 0.2
        
        # Citation count (0.1)
        if citation_count > 0:
            score += min(0.1, citation_count / 1000)  # Max 0.1 for 1000+ citations
        
        return min(1.0, score)

    def search_by_language(self, language: str, max_results: int = 50) -> List[Dict[str, Any]]:
        """Search for researchers by language"""
        if language not in SEARCH_KEYWORDS:
            logger.error(f"Language {language} not supported")
            return []
        
        keywords = SEARCH_KEYWORDS[language]
        researchers = self.search_google_scholar(keywords, language, max_results)
        
        # Store in database
        for researcher in researchers:
            try:
                db.add_researcher(researcher)
            except Exception as e:
                logger.error(f"Error storing researcher: {e}")
        
        return researchers

    def discover_all_languages(self, max_per_language: int = 50) -> Dict[str, List[Dict[str, Any]]]:
        """Discover researchers for all supported languages"""
        all_researchers = {}
        
        for language in SEARCH_KEYWORDS.keys():
            logger.info(f"Starting discovery for {language}")
            researchers = self.search_by_language(language, max_per_language)
            all_researchers[language] = researchers
            
            logger.info(f"Found {len(researchers)} researchers for {language}")
            
            # Longer delay between languages
            time.sleep(DELAY_BETWEEN_REQUESTS * 2)
        
        return all_researchers

# Convenience functions
def discover_researchers(language: str = None, max_results: int = 50) -> List[Dict[str, Any]]:
    """Main function to discover researchers"""
    discovery = ResearcherDiscovery()
    
    if language:
        return discovery.search_by_language(language, max_results)
    else:
        all_results = discovery.discover_all_languages(max_results)
        # Flatten results
        researchers = []
        for lang_researchers in all_results.values():
            researchers.extend(lang_researchers)
        return researchers

if __name__ == "__main__":
    # Test the discovery system
    print("Testing researcher discovery...")
    
    # Test with English first
    researchers = discover_researchers("english", 10)
    print(f"Found {len(researchers)} English researchers")
    
    # Print first researcher for verification
    if researchers:
        print(f"Sample researcher: {researchers[0]}")
    
    print("Discovery test completed!")
