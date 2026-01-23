"""
Paper analyzer for extracting themes and relevance scoring
"""
import re
import logging
from typing import Dict, List, Optional, Tuple
import nltk
from collections import Counter
import json

from ..config.settings import SEARCH_CONFIG, PERSONALIZATION_CONFIG
from ..database.models import ResearchPaper, Researcher

logger = logging.getLogger(__name__)

# Download required NLTK data
try:
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    nltk.download('wordnet', quiet=True)
except:
    logger.warning("Could not download NLTK data")


class PaperAnalyzer:
    """
    Analyze research papers for themes and relevance to Fommes
    """
    
    def __init__(self):
        # Initialize NLTK components
        try:
            from nltk.corpus import stopwords
            from nltk.tokenize import word_tokenize
            from nltk.stem import WordNetLemmatizer
            
            self.stop_words = set(stopwords.words('english'))
            self.lemmatizer = WordNetLemmatizer()
            self.tokenize = word_tokenize
            self.nltk_available = True
        except ImportError:
            logger.warning("NLTK not available, using basic text processing")
            self.nltk_available = False
            self.stop_words = set(['the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'])
        
        # Define theme keywords for different aspects of inclusive language research
        self.theme_keywords = {
            'pronoun_innovation': [
                'pronoun', 'pronouns', 'they/them', 'xe/xir', 'ze/zir', 'pronoun system',
                'gender-neutral pronouns', 'third person singular', 'pronoun usage',
                'neopronouns', 'epicene', 'singular they'
            ],
            'grammatical_gender': [
                'grammatical gender', 'gender marking', 'gender agreement', 'gender system',
                'masculine', 'feminine', 'neuter', 'gender inflection', 'gender morphology',
                'gender neutralization', 'genderless', 'gender-free'
            ],
            'language_policy': [
                'language policy', 'language planning', 'linguistic regulation', 'official language',
                'government guidelines', 'institutional language', 'policy implementation',
                'language reform', 'standardization', 'language ideology'
            ],
            'inclusive_writing': [
                'inclusive writing', 'inclusive language', 'gender-inclusive', 'non-sexist language',
                'bias-free language', 'inclusive communication', 'writing guidelines',
                'style guide', 'inclusive text', 'gender-neutral writing'
            ],
            'sociolinguistic_variation': [
                'sociolinguistic', 'language variation', 'social meaning', 'language attitude',
                'perception', 'acceptability', 'usage patterns', 'linguistic innovation',
                'language change', 'social identity'
            ],
            'cross_linguistic': [
                'cross-linguistic', 'typological', 'language comparison', 'multilingual',
                'interlingual', 'comparative linguistics', 'language universals',
                'cross-cultural', 'translation', 'language contact'
            ],
            'computational_approaches': [
                'computational linguistics', 'natural language processing', 'corpus linguistics',
                'machine learning', 'automatic detection', 'algorithmic bias',
                'language technology', 'NLP', 'corpus analysis'
            ],
            'pedagogy_education': [
                'language teaching', 'language learning', 'pedagogy', 'curriculum',
                'educational materials', 'classroom', 'instruction', 'learning outcomes',
                'teaching methods', 'language education'
            ],
            'workplace_professional': [
                'workplace language', 'professional communication', 'business writing',
                'organizational communication', 'institutional discourse',
                'corporate guidelines', 'professional development'
            ],
            'media_representation': [
                'media language', 'journalism', 'news reporting', 'broadcast',
                'media representation', 'press guidelines', 'editorial policy',
                'media bias', 'linguistic representation'
            ]
        }
        
        # Fommes-specific connection phrases
        self.fommes_connections = {
            'pronoun_innovation': "perfectly aligns with Fommes' focus on pronoun system innovation and practical implementation",
            'grammatical_gender': "directly contributes to our understanding of how gender systems can be made more inclusive",
            'language_policy': "provides crucial insights for policy makers working with Fommes guidelines",
            'inclusive_writing': "offers practical applications that our user community actively implements",
            'sociolinguistic_variation': "enhances our understanding of how inclusive language is perceived and adopted",
            'cross_linguistic': "enriches our multilingual approach to inclusive language research",
            'computational_approaches': "supports our technology-driven solutions for inclusive language tools",
            'pedagogy_education': "directly impacts how we can teach and promote inclusive language practices",
            'workplace_professional': "addresses real-world applications that many Fommes users face daily",
            'media_representation': "influences how inclusive language is portrayed and normalized in society"
        }
    
    def analyze_paper(self, paper: ResearchPaper) -> Dict:
        """
        Analyze a single research paper for themes and relevance
        
        Args:
            paper: ResearchPaper model instance
            
        Returns:
            Dictionary with analysis results
        """
        analysis = {
            'paper_id': paper.id,
            'title': paper.title,
            'themes': [],
            'relevance_score': 0.0,
            'key_terms': [],
            'fommes_connections': [],
            'abstract_summary': '',
            'citation_potential': 0.0
        }
        
        try:
            # Combine title and abstract for analysis
            text_content = f"{paper.title} {paper.abstract}"
            
            # Extract themes
            themes = self._extract_themes(text_content)
            analysis['themes'] = themes
            
            # Calculate relevance score
            relevance_score = self._calculate_relevance_score(text_content, themes, paper)
            analysis['relevance_score'] = relevance_score
            
            # Extract key terms
            key_terms = self._extract_key_terms(text_content)
            analysis['key_terms'] = key_terms
            
            # Generate Fommes connections
            connections = self._generate_fommes_connections(themes)
            analysis['fommes_connections'] = connections
            
            # Create abstract summary
            summary = self._create_abstract_summary(paper.abstract)
            analysis['abstract_summary'] = summary
            
            # Assess citation potential
            citation_potential = self._assess_citation_potential(paper)
            analysis['citation_potential'] = citation_potential
            
            # Update paper model with analysis
            paper.relevance_score = relevance_score
            paper.relevance_keywords = key_terms
            paper.fommes_connection_notes = '; '.join(connections)
            paper.save()
            
            logger.info(f"Analyzed paper: {paper.title[:50]}... - Relevance: {relevance_score:.2f}")
            
        except Exception as e:
            logger.error(f"Error analyzing paper {paper.id}: {e}")
        
        return analysis
    
    def _extract_themes(self, text: str) -> List[Tuple[str, float]]:
        """
        Extract themes from text based on keyword matching
        """
        text_lower = text.lower()
        themes_with_scores = []
        
        for theme, keywords in self.theme_keywords.items():
            # Count keyword matches
            matches = 0
            matched_keywords = []
            
            for keyword in keywords:
                # Use word boundaries to avoid partial matches
                if re.search(r'\b' + re.escape(keyword.lower()) + r'\b', text_lower):
                    matches += 1
                    matched_keywords.append(keyword)
            
            if matches > 0:
                # Calculate theme strength (normalized by number of keywords)
                theme_strength = min(1.0, matches / len(keywords) * 2)  # * 2 to boost scores
                themes_with_scores.append((theme, theme_strength, matched_keywords))
        
        # Sort by strength
        themes_with_scores.sort(key=lambda x: x[1], reverse=True)
        
        return themes_with_scores
    
    def _calculate_relevance_score(self, text: str, themes: List[Tuple], paper: ResearchPaper) -> float:
        """
        Calculate overall relevance score to Fommes
        """
        score = 0.0
        
        # Theme-based scoring (60% of score)
        theme_score = 0.0
        for theme, strength, _ in themes:
            # Weight different themes by importance to Fommes
            theme_weights = {
                'pronoun_innovation': 1.0,
                'inclusive_writing': 0.9,
                'grammatical_gender': 0.8,
                'language_policy': 0.8,
                'sociolinguistic_variation': 0.7,
                'cross_linguistic': 0.6,
                'pedagogy_education': 0.6,
                'computational_approaches': 0.5,
                'workplace_professional': 0.5,
                'media_representation': 0.4
            }
            
            weight = theme_weights.get(theme, 0.3)
            theme_score += strength * weight
        
        score += min(0.6, theme_score * 0.6)
        
        # Citation impact (20% of score)
        if paper.citation_count:
            citation_score = min(0.2, paper.citation_count / 100 * 0.2)
            score += citation_score
        
        # Recency bonus (10% of score)
        if paper.publication_year:
            current_year = 2025
            years_old = current_year - paper.publication_year
            if years_old <= 5:
                recency_score = (5 - years_old) / 5 * 0.1
                score += recency_score
        
        # Language-specific bonus (10% of score)
        researcher = paper.researcher
        if researcher and researcher.language in ['english', 'french', 'german', 'spanish', 'hebrew']:
            score += 0.1
        
        return min(1.0, score)
    
    def _extract_key_terms(self, text: str) -> List[str]:
        """
        Extract key terms from text
        """
        if self.nltk_available:
            return self._extract_key_terms_nltk(text)
        else:
            return self._extract_key_terms_basic(text)
    
    def _extract_key_terms_nltk(self, text: str) -> List[str]:
        """
        Extract key terms using NLTK
        """
        try:
            # Tokenize and clean
            tokens = self.tokenize(text.lower())
            tokens = [token for token in tokens if token.isalnum() and len(token) > 2]
            tokens = [token for token in tokens if token not in self.stop_words]
            
            # Lemmatize
            tokens = [self.lemmatizer.lemmatize(token) for token in tokens]
            
            # Count frequency
            term_freq = Counter(tokens)
            
            # Get most common terms
            key_terms = [term for term, freq in term_freq.most_common(10) if freq > 1]
            
            return key_terms
            
        except Exception as e:
            logger.warning(f"Error in NLTK key term extraction: {e}")
            return self._extract_key_terms_basic(text)
    
    def _extract_key_terms_basic(self, text: str) -> List[str]:
        """
        Basic key term extraction without NLTK
        """
        # Simple word frequency counting
        words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
        words = [word for word in words if word not in self.stop_words]
        
        word_freq = Counter(words)
        key_terms = [word for word, freq in word_freq.most_common(10) if freq > 1]
        
        return key_terms
    
    def _generate_fommes_connections(self, themes: List[Tuple]) -> List[str]:
        """
        Generate specific connections to Fommes mission
        """
        connections = []
        
        for theme, strength, matched_keywords in themes:
            if strength > 0.3:  # Only include significant themes
                base_connection = self.fommes_connections.get(theme, 
                    f"contributes to our understanding of {theme.replace('_', ' ')}")
                
                # Customize based on specific keywords found
                if matched_keywords:
                    specific_keywords = ', '.join(matched_keywords[:3])
                    connection = f"Your work on {specific_keywords} {base_connection}"
                else:
                    connection = f"Your research {base_connection}"
                
                connections.append(connection)
        
        return connections[:3]  # Return top 3 connections
    
    def _create_abstract_summary(self, abstract: str) -> str:
        """
        Create a brief summary of the abstract
        """
        if not abstract or len(abstract) < 100:
            return abstract
        
        # Simple sentence extraction (first 2 sentences)
        sentences = re.split(r'[.!?]+', abstract)
        summary_sentences = [s.strip() for s in sentences[:2] if s.strip()]
        
        summary = '. '.join(summary_sentences)
        if len(summary) > 200:
            summary = summary[:200] + "..."
        
        return summary
    
    def _assess_citation_potential(self, paper: ResearchPaper) -> float:
        """
        Assess potential for citations if published on Fommes
        """
        potential = 0.0
        
        # Base on current citations
        if paper.citation_count:
            if paper.citation_count > 50:
                potential += 0.4
            elif paper.citation_count > 20:
                potential += 0.3
            elif paper.citation_count > 5:
                potential += 0.2
            else:
                potential += 0.1
        
        # Recency factor
        if paper.publication_year:
            current_year = 2025
            years_old = current_year - paper.publication_year
            if years_old <= 3:
                potential += 0.3
            elif years_old <= 5:
                potential += 0.2
            elif years_old <= 10:
                potential += 0.1
        
        # Journal factor (basic heuristic)
        if paper.journal:
            journal_lower = paper.journal.lower()
            if any(term in journal_lower for term in ['linguistics', 'language', 'sociolinguistics']):
                potential += 0.2
            if any(term in journal_lower for term in ['journal', 'review', 'studies']):
                potential += 0.1
        
        return min(1.0, potential)
    
    def analyze_researcher_papers(self, researcher: Researcher) -> Dict:
        """
        Analyze all papers for a researcher
        """
        papers = researcher.papers.all()
        
        if not papers:
            return {
                'researcher_id': researcher.id,
                'total_papers': 0,
                'average_relevance': 0.0,
                'top_themes': [],
                'best_papers': [],
                'overall_assessment': 'No papers found for analysis'
            }
        
        analyses = []
        for paper in papers:
            analysis = self.analyze_paper(paper)
            analyses.append(analysis)
        
        # Aggregate results
        total_papers = len(analyses)
        average_relevance = sum(a['relevance_score'] for a in analyses) / total_papers
        
        # Collect all themes
        all_themes = {}
        for analysis in analyses:
            for theme, strength, _ in analysis['themes']:
                if theme in all_themes:
                    all_themes[theme] = max(all_themes[theme], strength)
                else:
                    all_themes[theme] = strength
        
        # Sort themes by strength
        top_themes = sorted(all_themes.items(), key=lambda x: x[1], reverse=True)[:5]
        
        # Get best papers
        best_papers = sorted(analyses, key=lambda x: x['relevance_score'], reverse=True)[:3]
        
        # Overall assessment
        if average_relevance > 0.7:
            assessment = "Excellent fit for Fommes community - high relevance research"
        elif average_relevance > 0.5:
            assessment = "Good fit for Fommes community - relevant research with potential"
        elif average_relevance > 0.3:
            assessment = "Moderate fit - some relevant work that could contribute"
        else:
            assessment = "Limited direct relevance, but may have valuable perspectives"
        
        return {
            'researcher_id': researcher.id,
            'total_papers': total_papers,
            'average_relevance': average_relevance,
            'top_themes': top_themes,
            'best_papers': best_papers,
            'overall_assessment': assessment
        }
