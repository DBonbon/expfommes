"""
Main researcher discovery script
"""
import sys
import os
import logging
from datetime import datetime
import django

# Add the project root to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'teki.settings.base')
django.setup()

from academic_outreach.config.settings import SEARCH_CONFIG, LOGGING_CONFIG
from academic_outreach.research_discovery.scholar_scraper import GoogleScholarScraper, ScholarlyAPISearcher
from academic_outreach.research_discovery.contact_finder import ContactFinder
from academic_outreach.database.models import Researcher, ResearchPaper, SearchLog
from academic_outreach.personalization.paper_analyzer import PaperAnalyzer

# Set up logging
logging.basicConfig(
    level=getattr(logging, LOGGING_CONFIG['level']),
    format=LOGGING_CONFIG['format'],
    filename=LOGGING_CONFIG['file_path'] if LOGGING_CONFIG.get('file_path') else None
)
logger = logging.getLogger(__name__)


class ResearcherDiscoveryEngine:
    """
    Main engine for discovering and processing researchers
    """
    
    def __init__(self):
        self.scholar_scraper = GoogleScholarScraper()
        self.scholarly_searcher = ScholarlyAPISearcher()
        self.contact_finder = ContactFinder()
        self.paper_analyzer = PaperAnalyzer()
        
    def discover_researchers(self, 
                           languages: list = None, 
                           max_per_language: int = 50,
                           include_contact_search: bool = True) -> dict:
        """
        Discover researchers across specified languages
        
        Args:
            languages: List of languages to search (default: all configured)
            max_per_language: Maximum researchers per language
            include_contact_search: Whether to search for contact information
            
        Returns:
            Dictionary with discovery statistics
        """
        if languages is None:
            languages = list(SEARCH_CONFIG['languages'].keys())
        
        stats = {
            'total_discovered': 0,
            'by_language': {},
            'with_emails': 0,
            'processing_time': 0,
            'errors': []
        }
        
        start_time = datetime.now()
        
        logger.info(f"Starting researcher discovery for languages: {languages}")
        
        for language in languages:
            try:
                language_stats = self._discover_language_researchers(
                    language, max_per_language, include_contact_search
                )
                stats['by_language'][language] = language_stats
                stats['total_discovered'] += language_stats['new_researchers']
                stats['with_emails'] += language_stats['with_emails']
                
            except Exception as e:
                error_msg = f"Error processing language '{language}': {e}"
                logger.error(error_msg)
                stats['errors'].append(error_msg)
        
        stats['processing_time'] = (datetime.now() - start_time).total_seconds()
        
        logger.info(f"Discovery completed. Total: {stats['total_discovered']} researchers, "
                   f"{stats['with_emails']} with emails")
        
        return stats
    
    def _discover_language_researchers(self, 
                                     language: str, 
                                     max_results: int,
                                     include_contact_search: bool) -> dict:
        """
        Discover researchers for a specific language
        """
        language_config = SEARCH_CONFIG['languages'][language]
        keywords = language_config['keywords']
        
        stats = {
            'language': language,
            'searches_performed': 0,
            'raw_results': 0,
            'new_researchers': 0,
            'with_emails': 0,
            'papers_added': 0
        }
        
        logger.info(f"Starting discovery for {language} with keywords: {keywords}")
        
        # Use Google Scholar scraper as primary method
        try:
            researchers_data = self.scholar_scraper.search_researchers(
                keywords, language, max_results
            )
            stats['raw_results'] = len(researchers_data)
            stats['searches_performed'] += 1
            
        except Exception as e:
            logger.warning(f"Google Scholar search failed for {language}: {e}")
            researchers_data = []
        
        # Fallback to scholarly API if available and needed
        if len(researchers_data) < max_results // 2 and self.scholarly_searcher.available:
            try:
                additional_data = self.scholarly_searcher.search_researchers(
                    keywords, language, max_results - len(researchers_data)
                )
                researchers_data.extend(additional_data)
                stats['searches_performed'] += 1
                
            except Exception as e:
                logger.warning(f"Scholarly API search failed for {language}: {e}")
        
        # Process discovered researchers
        for researcher_data in researchers_data:
            try:
                researcher, created = self._process_researcher_data(researcher_data, language)
                
                if created:
                    stats['new_researchers'] += 1
                    
                    # Search for contact information if requested
                    if include_contact_search and not researcher.email:
                        updated_data = self.contact_finder.find_contact_info(researcher_data)
                        if updated_data.get('email'):
                            researcher.email = updated_data['email']
                            researcher.save()
                    
                    if researcher.email:
                        stats['with_emails'] += 1
                    
                    # Process papers
                    papers_data = researcher_data.get('papers', [])
                    for paper_data in papers_data:
                        paper, paper_created = self._process_paper_data(paper_data, researcher)
                        if paper_created:
                            stats['papers_added'] += 1
                            
                            # Analyze paper
                            try:
                                self.paper_analyzer.analyze_paper(paper)
                            except Exception as e:
                                logger.warning(f"Paper analysis failed: {e}")
                
            except Exception as e:
                logger.error(f"Error processing researcher: {e}")
                continue
        
        logger.info(f"Language {language} complete: {stats['new_researchers']} new researchers, "
                   f"{stats['with_emails']} with emails")
        
        return stats
    
    def _process_researcher_data(self, data: dict, language: str) -> tuple:
        """
        Process and save researcher data to database
        
        Returns:
            Tuple of (researcher, created)
        """
        # Check if researcher already exists
        email = data.get('email', '')
        name = data.get('name', '')
        
        if email:
            researcher, created = Researcher.objects.get_or_create(
                email=email,
                defaults={
                    'name': name,
                    'institution': data.get('institution', ''),
                    'language': language,
                    'google_scholar_url': data.get('google_scholar_url', ''),
                    'research_keywords': data.get('research_keywords', []),
                    'citation_count': data.get('citation_count', 0),
                    'h_index': data.get('h_index', 0),
                    'relevance_score': data.get('relevance_score', 0.0),
                    'expertise_area': self._determine_expertise_area(data.get('research_keywords', []))
                }
            )
        else:
            # Try to find by name and institution
            researcher, created = Researcher.objects.get_or_create(
                name=name,
                institution=data.get('institution', ''),
                defaults={
                    'email': '',
                    'language': language,
                    'google_scholar_url': data.get('google_scholar_url', ''),
                    'research_keywords': data.get('research_keywords', []),
                    'citation_count': data.get('citation_count', 0),
                    'h_index': data.get('h_index', 0),
                    'relevance_score': data.get('relevance_score', 0.0),
                    'expertise_area': self._determine_expertise_area(data.get('research_keywords', []))
                }
            )
        
        return researcher, created
    
    def _process_paper_data(self, data: dict, researcher: Researcher) -> tuple:
        """
        Process and save paper data
        
        Returns:
            Tuple of (paper, created)
        """
        title = data.get('title', '')
        
        if not title:
            return None, False
        
        paper, created = ResearchPaper.objects.get_or_create(
            researcher=researcher,
            title=title,
            defaults={
                'abstract': data.get('abstract', ''),
                'publication_year': data.get('publication_year') or 2020,
                'journal': data.get('journal', ''),
                'doi': data.get('doi', ''),
                'url': data.get('url', ''),
                'citation_count': data.get('citation_count', 0),
                'coauthors': data.get('coauthors', []),
                'relevance_keywords': data.get('relevance_keywords', [])
            }
        )
        
        return paper, created
    
    def _determine_expertise_area(self, keywords: list) -> str:
        """
        Determine expertise area based on research keywords
        """
        keyword_text = ' '.join(keywords).lower()
        
        # Map keywords to expertise areas
        if any(term in keyword_text for term in ['sociolinguist', 'social', 'variation', 'attitude']):
            return 'sociolinguistics'
        elif any(term in keyword_text for term in ['policy', 'planning', 'regulation']):
            return 'language_policy'
        elif any(term in keyword_text for term in ['computational', 'corpus', 'nlp', 'machine']):
            return 'computational_linguistics'
        elif any(term in keyword_text for term in ['teaching', 'pedagogy', 'education', 'learning']):
            return 'pedagogy_education'
        elif any(term in keyword_text for term in ['gender', 'feminist', 'women', 'queer']):
            return 'gender_studies'
        elif any(term in keyword_text for term in ['psycho', 'cognitive', 'mental']):
            return 'psycholinguistics'
        elif any(term in keyword_text for term in ['anthropo', 'cultural', 'ethnographic']):
            return 'anthropological_linguistics'
        elif any(term in keyword_text for term in ['applied', 'practical', 'implementation']):
            return 'applied_linguistics'
        else:
            return 'linguistics'
    
    def update_existing_researchers(self, max_researchers: int = 100):
        """
        Update information for existing researchers without emails
        """
        researchers_without_emails = Researcher.objects.filter(
            email__isnull=True
        ).exclude(
            email__exact=''
        )[:max_researchers]
        
        logger.info(f"Updating {len(researchers_without_emails)} researchers without emails")
        
        updated_count = 0
        for researcher in researchers_without_emails:
            try:
                # Create researcher data dictionary
                researcher_data = {
                    'name': researcher.name,
                    'institution': researcher.institution,
                    'google_scholar_url': researcher.google_scholar_url,
                    'research_keywords': researcher.research_keywords
                }
                
                # Try to find contact information
                updated_data = self.contact_finder.find_contact_info(researcher_data)
                
                if updated_data.get('email'):
                    researcher.email = updated_data['email']
                    researcher.save()
                    updated_count += 1
                    logger.info(f"Found email for {researcher.name}")
                
            except Exception as e:
                logger.error(f"Error updating researcher {researcher.name}: {e}")
        
        logger.info(f"Updated {updated_count} researchers with email addresses")
        return updated_count


def main():
    """
    Main function for command-line execution
    """
    import argparse
    
    parser = argparse.ArgumentParser(description='Discover academic researchers for Fommes outreach')
    parser.add_argument('--languages', nargs='+', default=None,
                       help='Languages to search (english, french, german, spanish, hebrew)')
    parser.add_argument('--max-per-language', type=int, default=50,
                       help='Maximum researchers per language')
    parser.add_argument('--no-contact-search', action='store_true',
                       help='Skip contact information search')
    parser.add_argument('--update-existing', action='store_true',
                       help='Update existing researchers without emails')
    parser.add_argument('--test-mode', action='store_true',
                       help='Run in test mode with limited results')
    
    args = parser.parse_args()
    
    # Initialize discovery engine
    discovery_engine = ResearcherDiscoveryEngine()
    
    if args.update_existing:
        # Update existing researchers
        discovery_engine.update_existing_researchers()
    else:
        # Discover new researchers
        max_per_language = 10 if args.test_mode else args.max_per_language
        include_contact = not args.no_contact_search
        
        stats = discovery_engine.discover_researchers(
            languages=args.languages,
            max_per_language=max_per_language,
            include_contact_search=include_contact
        )
        
        # Print results
        print("\n=== RESEARCHER DISCOVERY RESULTS ===")
        print(f"Total researchers discovered: {stats['total_discovered']}")
        print(f"With email addresses: {stats['with_emails']}")
        print(f"Processing time: {stats['processing_time']:.1f} seconds")
        
        print("\n=== BY LANGUAGE ===")
        for language, lang_stats in stats['by_language'].items():
            print(f"{language.title()}: {lang_stats['new_researchers']} researchers, "
                  f"{lang_stats['with_emails']} with emails")
        
        if stats['errors']:
            print("\n=== ERRORS ===")
            for error in stats['errors']:
                print(f"- {error}")
        
        print("\n=== NEXT STEPS ===")
        print("1. Review discovered researchers in Django admin")
        print("2. Run contact finder for researchers without emails")
        print("3. Generate personalization data")
        print("4. Create and launch email campaigns")


if __name__ == "__main__":
    main()
