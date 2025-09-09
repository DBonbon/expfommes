"""
Generate personalized research notes and compliments for outreach emails
"""
import random
import logging
from typing import Dict, List, Optional
import json

from ..database.models import Researcher, ResearchPaper
from .paper_analyzer import PaperAnalyzer

logger = logging.getLogger(__name__)


class PersonalizationEngine:
    """
    Generate personalized content for academic outreach emails
    """
    
    def __init__(self):
        self.paper_analyzer = PaperAnalyzer()
        
        # Templates for research compliments
        self.compliment_templates = {
            'pronoun_innovation': [
                "Your innovative work on pronoun systems",
                "Your groundbreaking research on pronoun evolution",
                "Your insightful analysis of pronoun innovation",
                "Your pioneering work on gender-neutral pronouns"
            ],
            'grammatical_gender': [
                "Your comprehensive analysis of grammatical gender",
                "Your nuanced approach to gender marking systems",
                "Your scholarly work on gender neutralization",
                "Your research on gender system variation"
            ],
            'language_policy': [
                "Your expertise in language policy implementation",
                "Your research on linguistic regulation",
                "Your work on institutional language planning",
                "Your analysis of language policy effectiveness"
            ],
            'inclusive_writing': [
                "Your practical approach to inclusive writing",
                "Your research on bias-free language practices",
                "Your work on inclusive communication guidelines",
                "Your insights into gender-inclusive writing"
            ],
            'sociolinguistic_variation': [
                "Your sociolinguistic perspective on language change",
                "Your analysis of linguistic variation and social meaning",
                "Your research on language attitudes and perception",
                "Your work on sociolinguistic innovation"
            ],
            'cross_linguistic': [
                "Your cross-linguistic research approach",
                "Your comparative analysis across languages",
                "Your typological perspective on gender systems",
                "Your multilingual research framework"
            ],
            'computational_approaches': [
                "Your computational approach to linguistic analysis",
                "Your work in computational sociolinguistics",
                "Your research using corpus linguistic methods",
                "Your innovative use of NLP techniques"
            ],
            'pedagogy_education': [
                "Your educational research on language teaching",
                "Your pedagogical approach to inclusive language",
                "Your work on curriculum development",
                "Your research on language learning outcomes"
            ]
        }
        
        # Templates for connection phrases
        self.connection_templates = [
            "aligns perfectly with our mission to",
            "directly supports our goal of",
            "contributes significantly to our understanding of",
            "provides valuable insights for our work on",
            "enhances our platform's focus on",
            "strengthens our community's expertise in"
        ]
        
        # Specific paper mention templates
        self.paper_mention_templates = [
            "your recent paper on '{title}'",
            "your insightful work '{title}'",
            "your research '{title}'",
            "your publication '{title}'",
            "your study on '{title}'"
        ]
        
        # Subject line templates
        self.subject_templates = {
            'initial': [
                "Research collaboration opportunity - {researcher_name}",
                "Invitation to join Fommes.org research community",
                "Your {expertise} research caught our attention",
                "Connecting inclusive language researchers - Fommes.org",
                "Academic collaboration: {specific_area} research"
            ],
            'follow_up': [
                "Following up: Fommes.org research community",
                "Quick follow-up on our research collaboration invitation",
                "Still interested in connecting? - Fommes.org",
                "Your {expertise} expertise - Fommes community"
            ]
        }
    
    def generate_personalization_data(self, researcher: Researcher) -> Dict:
        """
        Generate comprehensive personalization data for a researcher
        
        Args:
            researcher: Researcher model instance
            
        Returns:
            Dictionary with personalization variables
        """
        try:
            # Analyze researcher's work
            research_analysis = self.paper_analyzer.analyze_researcher_papers(researcher)
            
            # Generate basic researcher data
            personalization = self._get_basic_researcher_data(researcher)
            
            # Generate research compliment
            compliment = self._generate_research_compliment(researcher, research_analysis)
            personalization['research_compliment'] = compliment
            
            # Generate specific paper mention
            paper_mention = self._generate_paper_mention(researcher, research_analysis)
            personalization['specific_paper_mention'] = paper_mention
            
            # Generate connection note
            connection = self._generate_connection_note(research_analysis)
            personalization['connection_note'] = connection
            
            # Generate expertise match
            expertise_match = self._generate_expertise_match(researcher, research_analysis)
            personalization['expertise_match'] = expertise_match
            
            # Generate specific research area
            research_area = self._generate_research_area(research_analysis)
            personalization['specific_research_area'] = research_area
            
            # Add campaign-specific data
            personalization.update(self._get_campaign_data())
            
            # Add tracking data
            personalization['researcher_id'] = researcher.id
            personalization['tracking_id'] = f"researcher_{researcher.id}"
            
            logger.info(f"Generated personalization for {researcher.name}")
            return personalization
            
        except Exception as e:
            logger.error(f"Error generating personalization for {researcher.name}: {e}")
            return self._get_fallback_personalization(researcher)
    
    def _get_basic_researcher_data(self, researcher: Researcher) -> Dict:
        """
        Get basic researcher information
        """
        # Determine title
        title = "Dr." if "dr" in researcher.name.lower() or "prof" in researcher.name.lower() else ""
        if not title and researcher.title:
            title = researcher.title
        
        return {
            'researcher_name': researcher.name,
            'researcher_title': title,
            'researcher_email': researcher.email,
            'institution': researcher.institution or "your institution",
            'language': researcher.language.title() if researcher.language else "English",
            'expertise_area': researcher.expertise_area.replace('_', ' ').title() if researcher.expertise_area else "linguistics"
        }
    
    def _generate_research_compliment(self, researcher: Researcher, analysis: Dict) -> str:
        """
        Generate a specific research compliment
        """
        top_themes = analysis.get('top_themes', [])
        
        if not top_themes:
            return f"Your research in {researcher.expertise_area or 'inclusive language'}"
        
        # Use the strongest theme
        primary_theme = top_themes[0][0]
        
        # Get appropriate compliment template
        templates = self.compliment_templates.get(primary_theme, 
            ["Your research work", "Your academic contributions", "Your scholarly work"])
        
        compliment = random.choice(templates)
        
        # Add specificity if we have good papers
        best_papers = analysis.get('best_papers', [])
        if best_papers and len(best_papers) > 0:
            best_paper = best_papers[0]
            if best_paper['relevance_score'] > 0.6:
                key_terms = best_paper.get('key_terms', [])
                if key_terms:
                    specific_term = key_terms[0].replace('_', ' ')
                    compliment += f" on {specific_term}"
        
        return compliment
    
    def _generate_paper_mention(self, researcher: Researcher, analysis: Dict) -> str:
        """
        Generate mention of a specific paper
        """
        best_papers = analysis.get('best_papers', [])
        
        if not best_papers:
            return "your recent research contributions"
        
        # Choose the most relevant paper
        best_paper = best_papers[0]
        title = best_paper.get('title', '')
        
        if not title:
            return "your recent research contributions"
        
        # Truncate long titles
        if len(title) > 60:
            title = title[:60] + "..."
        
        # Choose template
        template = random.choice(self.paper_mention_templates)
        return template.format(title=title)
    
    def _generate_connection_note(self, analysis: Dict) -> str:
        """
        Generate connection to Fommes mission
        """
        top_themes = analysis.get('top_themes', [])
        
        if not top_themes:
            connection_phrase = random.choice(self.connection_templates)
            return f"{connection_phrase} advance inclusive language research"
        
        # Use the primary theme
        primary_theme = top_themes[0][0]
        
        theme_connections = {
            'pronoun_innovation': "develop practical pronoun system solutions",
            'grammatical_gender': "create more inclusive grammatical frameworks",
            'language_policy': "inform evidence-based language policy",
            'inclusive_writing': "develop practical writing guidelines",
            'sociolinguistic_variation': "understand language change and acceptance",
            'cross_linguistic': "support multilingual inclusive language approaches",
            'computational_approaches': "build inclusive language technology tools",
            'pedagogy_education': "improve inclusive language education"
        }
        
        mission_connection = theme_connections.get(primary_theme, 
            "advance inclusive language research and practice")
        
        connection_phrase = random.choice(self.connection_templates)
        return f"{connection_phrase} {mission_connection}"
    
    def _generate_expertise_match(self, researcher: Researcher, analysis: Dict) -> str:
        """
        Generate expertise match description
        """
        if researcher.expertise_area:
            base_expertise = researcher.expertise_area.replace('_', ' ')
        else:
            base_expertise = "linguistic research"
        
        # Add specificity from analysis
        top_themes = analysis.get('top_themes', [])
        if top_themes:
            theme_name = top_themes[0][0].replace('_', ' ')
            return f"{base_expertise} with focus on {theme_name}"
        
        return base_expertise
    
    def _generate_research_area(self, analysis: Dict) -> str:
        """
        Generate specific research area description
        """
        top_themes = analysis.get('top_themes', [])
        
        if not top_themes:
            return "inclusive language research"
        
        # Convert theme to readable format
        theme_readable = {
            'pronoun_innovation': "pronoun system innovation",
            'grammatical_gender': "grammatical gender research",
            'language_policy': "language policy and planning",
            'inclusive_writing': "inclusive writing practices",
            'sociolinguistic_variation': "sociolinguistic variation studies",
            'cross_linguistic': "cross-linguistic analysis",
            'computational_approaches': "computational linguistics applications",
            'pedagogy_education': "language pedagogy and education"
        }
        
        primary_theme = top_themes[0][0]
        return theme_readable.get(primary_theme, "inclusive language research")
    
    def _get_campaign_data(self) -> Dict:
        """
        Get general campaign data
        """
        return {
            'sender_name': "Dr. Yariv Friedman",  # Update with actual sender
            'sender_title': "Research Coordinator",
            'sender_email': "contact@fommes.org",
            'community_size': "500",  # Update with actual numbers
            'supported_languages': "English, French, German, Spanish, and Hebrew",
            'total_languages': "5",
            'peer_institutions': "Harvard, Stanford, MIT, and Oxford",
            'related_topics': "pronoun innovation, inclusive writing, and language policy",
            'topic_1': "Cross-linguistic pronoun innovation",
            'topic_2': "Inclusive language policy implementation", 
            'topic_3': "Sociolinguistic approaches to gender-neutral language",
            'specific_research_areas': "computational sociolinguistics, language policy, and cross-linguistic gender studies"
        }
    
    def _get_fallback_personalization(self, researcher: Researcher) -> Dict:
        """
        Generate fallback personalization when analysis fails
        """
        basic_data = self._get_basic_researcher_data(researcher)
        basic_data.update({
            'research_compliment': f"Your work in {researcher.expertise_area or 'linguistics'}",
            'specific_paper_mention': "your research contributions",
            'connection_note': "aligns with our mission to advance inclusive language research",
            'expertise_match': researcher.expertise_area or "linguistic research",
            'specific_research_area': "inclusive language research"
        })
        basic_data.update(self._get_campaign_data())
        return basic_data
    
    def generate_subject_line(self, researcher: Researcher, campaign_type: str = 'initial') -> str:
        """
        Generate personalized subject line
        """
        try:
            templates = self.subject_templates.get(campaign_type, self.subject_templates['initial'])
            template = random.choice(templates)
            
            # Fill in variables
            subject = template.format(
                researcher_name=researcher.name.split()[0],  # First name
                expertise=researcher.expertise_area.replace('_', ' ') if researcher.expertise_area else 'linguistics',
                specific_area=researcher.expertise_area.replace('_', ' ') if researcher.expertise_area else 'inclusive language'
            )
            
            return subject
            
        except Exception as e:
            logger.error(f"Error generating subject line: {e}")
            return "Research collaboration opportunity - Fommes.org"
    
    def batch_generate_personalization(self, researchers: List[Researcher]) -> List[Dict]:
        """
        Generate personalization data for a batch of researchers
        """
        personalization_data = []
        
        for i, researcher in enumerate(researchers):
            try:
                data = self.generate_personalization_data(researcher)
                personalization_data.append(data)
                
                # Progress logging
                if (i + 1) % 10 == 0:
                    logger.info(f"Generated personalization for {i + 1}/{len(researchers)} researchers")
                    
            except Exception as e:
                logger.error(f"Error in batch personalization for {researcher.name}: {e}")
                fallback_data = self._get_fallback_personalization(researcher)
                personalization_data.append(fallback_data)
        
        return personalization_data
    
    def test_personalization(self, researcher: Researcher) -> Dict:
        """
        Generate test personalization data with debug information
        """
        personalization = self.generate_personalization_data(researcher)
        
        # Add debug information
        personalization['debug_info'] = {
            'researcher_papers_count': researcher.papers.count(),
            'research_keywords': list(researcher.research_keywords) if researcher.research_keywords else [],
            'citation_count': researcher.citation_count,
            'h_index': researcher.h_index,
            'generated_at': str(timezone.now())
        }
        
        return personalization
