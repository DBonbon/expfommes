"""
Google Scholar scraper for finding researchers
"""
import requests
import time
import random
from bs4 import BeautifulSoup
from urllib.parse import quote_plus, urljoin
import re
from typing import List, Dict, Optional
import logging
from fake_useragent import UserAgent

from ..config.settings import SEARCH_CONFIG, API_KEYS
from ..database.models import Researcher, ResearchPaper, SearchLog

logger = logging.getLogger(__name__)


class GoogleScholarScraper:
    """
    Scraper for Google Scholar to find researchers and their publications
    """
    
    def __init__(self):
        self.session = requests.Session()
        self.ua = UserAgent()
        self.base_url = "https://scholar.google.com"
        self.session.headers.update({
            'User-Agent': self.ua.random,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
        })
        
    def search_researchers(self, keywords: List[str], language: str, max_results: int = 50) -> List[Dict]:
        """
        Search for researchers based on keywords and language
        
        Args:
            keywords: List of search keywords
            language: Target language (english, french, etc.)
            max_results: Maximum number of results to return
            
        Returns:
            List of researcher dictionaries
        """
        researchers = []
        
        for keyword in keywords:
            try:
                results = self._search_by_keyword(keyword, language, max_results // len(keywords))
                researchers.extend(results)
                
                # Delay between searches to avoid rate limiting
                time.sleep(random.uniform(2, 5))
                
            except Exception as e:
                logger.error(f"Error searching for keyword '{keyword}': {e}")
                continue
                
        # Remove duplicates based on email or scholar URL
        unique_researchers = self._deduplicate_researchers(researchers)
        
        # Log the search
        self._log_search(keywords, language, len(unique_researchers))
        
        return unique_researchers
    
    def _search_by_keyword(self, keyword: str, language: str, max_results: int) -> List[Dict]:
        """
        Search Google Scholar for a specific keyword
        """
        researchers = []
        start = 0
        
        while len(researchers) < max_results:
            # Construct search URL
            search_url = self._build_search_url(keyword, start)
            
            try:
                response = self.session.get(search_url, timeout=10)
                response.raise_for_status()
                
                soup = BeautifulSoup(response.content, 'html.parser')
                page_researchers = self._parse_search_results(soup, keyword, language)
                
                if not page_researchers:
                    break  # No more results
                    
                researchers.extend(page_researchers)
                start += 10
                
                # Delay between page requests
                time.sleep(random.uniform(1, 3))
                
            except requests.RequestException as e:
                logger.error(f"Request failed for keyword '{keyword}': {e}")
                break
                
        return researchers[:max_results]
    
    def _build_search_url(self, keyword: str, start: int = 0) -> str:
        """
        Build Google Scholar search URL
        """
        # Search specifically for author profiles
        query = f'"{keyword}" author:linguistics OR author:sociolinguistics'
        encoded_query = quote_plus(query)
        
        return f"{self.base_url}/scholar?q={encoded_query}&hl=en&start={start}&as_sdt=0,5"
    
    def _parse_search_results(self, soup: BeautifulSoup, keyword: str, language: str) -> List[Dict]:
        """
        Parse Google Scholar search results page
        """
        researchers = []
        
        # Find all search result divs
        results = soup.find_all('div', class_='gs_r gs_or gs_scl')
        
        for result in results:
            try:
                researcher_data = self._extract_researcher_from_result(result, keyword, language)
                if researcher_data:
                    researchers.append(researcher_data)
            except Exception as e:
                logger.warning(f"Error extracting researcher data: {e}")
                continue
                
        return researchers
    
    def _extract_researcher_from_result(self, result_div, keyword: str, language: str) -> Optional[Dict]:
        """
        Extract researcher information from a single search result
        """
        # Extract title and URL
        title_elem = result_div.find('h3', class_='gs_rt')
        if not title_elem:
            return None
            
        title_link = title_elem.find('a')
        if not title_link:
            return None
            
        paper_title = title_link.get_text().strip()
        paper_url = urljoin(self.base_url, title_link.get('href', ''))
        
        # Extract authors
        authors_elem = result_div.find('div', class_='gs_a')
        if not authors_elem:
            return None
            
        authors_text = authors_elem.get_text()
        authors = self._parse_authors(authors_text)
        
        # Extract abstract/snippet
        snippet_elem = result_div.find('div', class_='gs_rs')
        abstract = snippet_elem.get_text().strip() if snippet_elem else ""
        
        # Extract publication year
        year_match = re.search(r'\b(19|20)\d{2}\b', authors_text)
        publication_year = int(year_match.group()) if year_match else None
        
        # Extract citation count
        cited_elem = result_div.find('div', class_='gs_fl')
        citation_count = 0
        if cited_elem:
            cited_link = cited_elem.find('a', string=re.compile(r'Cited by \d+'))
            if cited_link:
                citation_match = re.search(r'Cited by (\d+)', cited_link.get_text())
                if citation_match:
                    citation_count = int(citation_match.group(1))
        
        # For each author, try to find their profile
        researcher_profiles = []
        for author in authors[:3]:  # Limit to first 3 authors
            profile = self._find_author_profile(author, keyword, language)
            if profile:
                # Add paper information to the profile
                profile['papers'] = [{
                    'title': paper_title,
                    'abstract': abstract,
                    'url': paper_url,
                    'publication_year': publication_year,
                    'citation_count': citation_count,
                    'relevance_keywords': [keyword]
                }]
                researcher_profiles.append(profile)
                
        return researcher_profiles[0] if researcher_profiles else None
    
    def _parse_authors(self, authors_text: str) -> List[str]:
        """
        Parse author names from the authors text
        """
        # Remove common patterns
        authors_text = re.sub(r'\s*-\s*.*$', '', authors_text)  # Remove everything after dash
        authors_text = re.sub(r'\d{4}', '', authors_text)  # Remove years
        authors_text = re.sub(r'\s*,\s*\d+', '', authors_text)  # Remove page numbers
        
        # Split by commas and clean
        authors = [author.strip() for author in authors_text.split(',')]
        authors = [author for author in authors if len(author) > 3 and not author.isdigit()]
        
        return authors[:5]  # Return max 5 authors
    
    def _find_author_profile(self, author_name: str, keyword: str, language: str) -> Optional[Dict]:
        """
        Find Google Scholar profile for an author
        """
        try:
            # Search for author profile
            profile_query = f'author:"{author_name}"'
            search_url = f"{self.base_url}/citations?view_op=search_authors&mauthors={quote_plus(profile_query)}"
            
            response = self.session.get(search_url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find first author profile
            profile_div = soup.find('div', class_='gsc_1usr')
            if not profile_div:
                return None
                
            # Extract profile information
            name_elem = profile_div.find('h3', class_='gs_ai_name')
            if not name_elem or not name_elem.find('a'):
                return None
                
            name = name_elem.find('a').get_text().strip()
            profile_url = urljoin(self.base_url, name_elem.find('a').get('href'))
            
            # Extract affiliation
            affiliation_elem = profile_div.find('div', class_='gs_ai_aff')
            institution = affiliation_elem.get_text().strip() if affiliation_elem else ""
            
            # Extract research interests
            interests_elem = profile_div.find('div', class_='gs_ai_int')
            research_keywords = []
            if interests_elem:
                research_keywords = [
                    link.get_text().strip() 
                    for link in interests_elem.find_all('a')
                ]
            
            # Extract metrics
            metrics_elem = profile_div.find('div', class_='gs_ai_cby')
            citation_count = 0
            h_index = 0
            if metrics_elem:
                citation_match = re.search(r'Cited by (\d+)', metrics_elem.get_text())
                if citation_match:
                    citation_count = int(citation_match.group(1))
                    
                h_index_match = re.search(r'h-index (\d+)', metrics_elem.get_text())
                if h_index_match:
                    h_index = int(h_index_match.group(1))
            
            # Calculate relevance score
            relevance_score = self._calculate_relevance_score(
                name, institution, research_keywords, keyword, language
            )
            
            return {
                'name': name,
                'institution': institution,
                'google_scholar_url': profile_url,
                'research_keywords': research_keywords,
                'citation_count': citation_count,
                'h_index': h_index,
                'language': language,
                'relevance_score': relevance_score,
                'papers': []  # Will be populated separately
            }
            
        except Exception as e:
            logger.warning(f"Error finding profile for author '{author_name}': {e}")
            return None
    
    def _calculate_relevance_score(self, name: str, institution: str, keywords: List[str], 
                                 search_keyword: str, language: str) -> float:
        """
        Calculate relevance score for a researcher
        """
        score = 0.0
        
        # Keyword matching
        search_terms = SEARCH_CONFIG['languages'][language]['keywords']
        academic_domains = SEARCH_CONFIG['languages'][language]['academic_domains']
        
        keyword_text = ' '.join(keywords).lower()
        
        # Check for direct keyword matches
        for term in search_terms:
            if term.lower() in keyword_text:
                score += 0.3
                
        # Check for academic domain matches
        for domain in academic_domains:
            if domain.lower() in keyword_text:
                score += 0.2
                
        # Institution bonus for top universities
        top_institutions = ['harvard', 'stanford', 'mit', 'berkeley', 'yale', 'princeton']
        if any(univ in institution.lower() for univ in top_institutions):
            score += 0.1
            
        # Normalize score to 0-1 range
        return min(1.0, score)
    
    def _deduplicate_researchers(self, researchers: List[Dict]) -> List[Dict]:
        """
        Remove duplicate researchers based on name and institution
        """
        seen = set()
        unique_researchers = []
        
        for researcher in researchers:
            key = (researcher['name'].lower(), researcher['institution'].lower())
            if key not in seen:
                seen.add(key)
                unique_researchers.append(researcher)
                
        return unique_researchers
    
    def _log_search(self, keywords: List[str], language: str, results_count: int):
        """
        Log search results
        """
        search_log = SearchLog.objects.create(
            search_query=' OR '.join(keywords),
            language=language,
            search_engine='google_scholar',
            results_found=results_count,
            search_parameters={
                'keywords': keywords,
                'max_results': SEARCH_CONFIG['max_results_per_search']
            }
        )
        logger.info(f"Search logged: {search_log}")


class ScholarlyAPISearcher:
    """
    Alternative searcher using the scholarly library (when available)
    """
    
    def __init__(self):
        try:
            from scholarly import scholarly
            self.scholarly = scholarly
            self.available = True
        except ImportError:
            logger.warning("scholarly library not available")
            self.available = False
    
    def search_researchers(self, keywords: List[str], language: str, max_results: int = 50) -> List[Dict]:
        """
        Search using scholarly library
        """
        if not self.available:
            return []
            
        researchers = []
        
        for keyword in keywords:
            try:
                # Search for publications
                search_query = self.scholarly.search_pubs(keyword)
                
                count = 0
                for pub in search_query:
                    if count >= max_results // len(keywords):
                        break
                        
                    # Extract author information
                    if 'author' in pub['bib']:
                        for author in pub['bib']['author'][:2]:  # Max 2 authors per paper
                            researcher_data = self._extract_researcher_from_scholarly(
                                author, pub, keyword, language
                            )
                            if researcher_data:
                                researchers.append(researcher_data)
                    
                    count += 1
                    
            except Exception as e:
                logger.error(f"Error in scholarly search for '{keyword}': {e}")
                
        return self._deduplicate_researchers(researchers)
    
    def _extract_researcher_from_scholarly(self, author: str, publication: Dict, 
                                         keyword: str, language: str) -> Optional[Dict]:
        """
        Extract researcher data from scholarly publication
        """
        try:
            # Search for author profile
            author_search = self.scholarly.search_author(author)
            author_profile = next(author_search, None)
            
            if not author_profile:
                return None
                
            # Fill author details
            filled_author = self.scholarly.fill(author_profile)
            
            return {
                'name': filled_author.get('name', author),
                'institution': filled_author.get('affiliation', ''),
                'google_scholar_url': filled_author.get('url_picture', ''),
                'research_keywords': filled_author.get('interests', []),
                'citation_count': filled_author.get('citedby', 0),
                'h_index': filled_author.get('hindex', 0),
                'language': language,
                'relevance_score': self._calculate_relevance_score(filled_author, keyword, language),
                'papers': [{
                    'title': publication['bib'].get('title', ''),
                    'abstract': publication['bib'].get('abstract', ''),
                    'publication_year': publication['bib'].get('pub_year'),
                    'journal': publication['bib'].get('venue', ''),
                    'url': publication.get('pub_url', ''),
                    'citation_count': publication.get('num_citations', 0),
                    'relevance_keywords': [keyword]
                }]
            }
            
        except Exception as e:
            logger.warning(f"Error extracting researcher from scholarly: {e}")
            return None
    
    def _calculate_relevance_score(self, author_profile: Dict, keyword: str, language: str) -> float:
        """
        Calculate relevance score for scholarly author
        """
        score = 0.0
        
        interests = author_profile.get('interests', [])
        search_terms = SEARCH_CONFIG['languages'][language]['keywords']
        
        interests_text = ' '.join(interests).lower()
        
        for term in search_terms:
            if term.lower() in interests_text:
                score += 0.4
                
        # Citation bonus
        citations = author_profile.get('citedby', 0)
        if citations > 100:
            score += 0.2
        elif citations > 50:
            score += 0.1
            
        return min(1.0, score)
    
    def _deduplicate_researchers(self, researchers: List[Dict]) -> List[Dict]:
        """
        Remove duplicates
        """
        seen = set()
        unique = []
        
        for researcher in researchers:
            key = researcher['name'].lower()
            if key not in seen:
                seen.add(key)
                unique.append(researcher)
                
        return unique
