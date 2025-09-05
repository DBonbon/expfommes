"""
Personalization engine for generating customized research notes
"""
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from typing import Dict, List, Optional, Any
import logging

try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

from config.settings import OPENAI_API_KEY

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

class PersonalizationEngine:
    """Generates personalized research notes for academics"""
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 2)
        )
        
        # Initialize OpenAI if available
        if OPENAI_AVAILABLE and OPENAI_API_KEY and OPENAI_API_KEY != 'your_openai_api_key_here':
            openai.api_key = OPENAI_API_KEY
            self.openai_enabled = True
        else:
            self.openai_enabled = False
            logger.warning("OpenAI not configured, using rule-based personalization")
    
    def generate_research_compliment(self, researcher: Dict[str, Any]) -> str:
        """Generate a personalized research compliment"""
        try:
            if self.openai_enabled:
                return self._generate_openai_compliment(researcher)
            else:
                return self._generate_rule_based_compliment(researcher)
        except Exception as e:
            logger.error(f"Error generating compliment: {e}")
            return self._get_fallback_compliment(researcher)
    
    def _generate_openai_compliment(self, researcher: Dict[str, Any]) -> str:
        """Generate compliment using OpenAI"""
        try:
            # Prepare context about the researcher
            context = self._prepare_researcher_context(researcher)
            
            prompt = f"""
Generate a professional, specific compliment for an academic researcher based on their work. 
The compliment should be 1-2 sentences, highlighting their contribution to inclusive language research.

Researcher context:
{context}

Generate a compliment that:
1. Is specific to their work area
2. Sounds genuine and professional
3. Connects to inclusive language themes
4. Is appropriate for academic correspondence

Compliment:"""

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150,
                temperature=0.7
            )
            
            compliment = response.choices[0].message.content.strip()
            return compliment
            
        except Exception as e:
            logger.error(f"OpenAI compliment generation failed: {e}")
            return self._generate_rule_based_compliment(researcher)
    
    def _generate_rule_based_compliment(self, researcher: Dict[str, Any]) -> str:
        """Generate compliment using rule-based approach"""
        try:
            name = researcher.get('name', 'your').split()[-1]  # Last name
            expertise = researcher.get('expertise_area', 'linguistics')
            institution = researcher.get('institution', '')
            papers = researcher.get('papers', [])
            
            # Choose compliment template based on expertise area
            templates = self._get_compliment_templates()
            
            # Find best matching template
            best_template = None
            for keyword, template_list in templates.items():
                if keyword.lower() in expertise.lower():
                    best_template = np.random.choice(template_list)
                    break
            
            if not best_template:
                best_template = np.random.choice(templates['general'])
            
            # Fill template variables
            recent_paper = ""
            if papers and len(papers) > 0:
                recent_paper = papers[0].get('title', '')
            
            compliment = best_template.format(
                name=name,
                expertise=expertise,
                institution=institution,
                paper_title=recent_paper
            )
            
            return compliment
            
        except Exception as e:
            logger.error(f"Rule-based compliment generation failed: {e}")
            return self._get_fallback_compliment(researcher)
    
    def _get_compliment_templates(self) -> Dict[str, List[str]]:
        """Get compliment templates organized by expertise area"""
        return {
            'pronoun': [
                "Your innovative research on pronoun systems has significantly advanced our understanding of {expertise}.",
                "Your groundbreaking work on pronoun innovation, particularly in the context of {expertise}, has been truly inspiring.",
                "The depth of your analysis in pronoun research has contributed tremendously to the field of {expertise}."
            ],
            'gender': [
                "Your comprehensive approach to gender linguistics research has provided valuable insights to the academic community.",
                "Your work on gender-inclusive language practices represents a significant contribution to {expertise}.",
                "The intersection of gender studies and linguistics in your research offers a unique perspective that we greatly admire."
            ],
            'policy': [
                "Your research on language policy implementation has practical implications that extend beyond academic circles.",
                "Your work on institutional language policies provides a crucial bridge between theory and practice in {expertise}.",
                "The policy-oriented focus of your research addresses real-world challenges in language inclusivity."
            ],
            'sociolinguistic': [
                "Your sociolinguistic research methodology provides crucial insights into language change and social dynamics.",
                "Your work examining the social dimensions of language use has advanced our understanding of {expertise}.",
                "The social context you bring to linguistic analysis enriches the field significantly."
            ],
            'cross-linguistic': [
                "Your cross-linguistic comparative studies offer valuable insights into universal and language-specific patterns.",
                "Your work comparing inclusive language practices across different languages provides crucial comparative data.",
                "The multilingual perspective in your research contributes significantly to our global understanding of {expertise}."
            ],
            'pedagogy': [
                "Your research on language teaching methodologies has practical applications that benefit educators worldwide.",
                "Your work on pedagogical approaches to inclusive language education provides valuable guidance for practitioners.",
                "The educational focus of your research bridges the gap between linguistic theory and classroom practice."
            ],
            'general': [
                "Your scholarly contributions to {expertise} have caught our attention and admiration.",
                "Your research in {expertise} represents the kind of innovative thinking we value in our academic community.",
                "The rigor and insight evident in your work on {expertise} align perfectly with our research interests.",
                "Your academic contributions to the field of {expertise} have been noted with great interest by our research team."
            ]
        }
    
    def _get_fallback_compliment(self, researcher: Dict[str, Any]) -> str:
        """Get a safe fallback compliment"""
        expertise = researcher.get('expertise_area', 'linguistics')
        return f"Your scholarly work in {expertise} represents the kind of innovative research that advances our understanding of inclusive language practices."
    
    def _prepare_researcher_context(self, researcher: Dict[str, Any]) -> str:
        """Prepare context string for OpenAI"""
        context_parts = []
        
        if researcher.get('name'):
            context_parts.append(f"Name: {researcher['name']}")
        
        if researcher.get('institution'):
            context_parts.append(f"Institution: {researcher['institution']}")
        
        if researcher.get('expertise_area'):
            context_parts.append(f"Expertise: {researcher['expertise_area']}")
        
        if researcher.get('papers'):
            papers = researcher['papers'][:3]  # First 3 papers
            paper_titles = [p.get('title', '') for p in papers if p.get('title')]
            if paper_titles:
                context_parts.append(f"Recent papers: {'; '.join(paper_titles)}")
        
        return '\n'.join(context_parts)
    
    def generate_connection_note(self, researcher: Dict[str, Any]) -> str:
        """Generate a note about how the researcher's work connects to Fommes"""
        try:
            expertise = researcher.get('expertise_area', 'linguistics')
            institution = researcher.get('institution', 'your institution')
            language = researcher.get('language', 'english')
            
            # Connection templates by expertise
            connections = {
                'pronoun': f"Your work on pronoun systems directly relates to our platform's focus on developing gender-neutral language solutions across different linguistic contexts.",
                'gender': f"Your research on gender linguistics complements our mission to create inclusive language resources for diverse communities.",
                'policy': f"Your expertise in language policy aligns with our goal of supporting institutional adoption of inclusive language practices.",
                'sociolinguistic': f"Your sociolinguistic approach resonates with our platform's emphasis on understanding language change in social contexts.",
                'cross-linguistic': f"Your comparative linguistic research supports our mission to develop inclusive language solutions across multiple languages.",
                'pedagogy': f"Your educational research connects perfectly with our platform's goal of providing learning resources for inclusive language practices.",
                'inclusive': f"Your work on inclusive language directly aligns with Fommes.org's core mission of promoting linguistic inclusivity.",
                'neutral': f"Your research on gender-neutral language forms the foundation of what we're trying to achieve at Fommes.org."
            }
            
            # Find best match
            for keyword, connection in connections.items():
                if keyword in expertise.lower():
                    return connection
            
            # Default connection
            return f"Your research at {institution} contributes to the growing body of work that Fommes.org aims to support and amplify in the academic community."
            
        except Exception as e:
            logger.error(f"Error generating connection note: {e}")
            return "Your research aligns with our mission of promoting inclusive language practices in academic and professional contexts."
    
    def analyze_paper_relevance(self, paper_titles: List[str], fommes_keywords: List[str]) -> Dict[str, float]:
        """Analyze how relevant papers are to Fommes mission"""
        try:
            if not paper_titles:
                return {}
            
            # Combine all texts
            all_texts = paper_titles + fommes_keywords
            
            # Vectorize
            tfidf_matrix = self.vectorizer.fit_transform(all_texts)
            
            # Calculate similarity between papers and Fommes keywords
            paper_vectors = tfidf_matrix[:len(paper_titles)]
            keyword_vectors = tfidf_matrix[len(paper_titles):]
            
            # Average keyword vector
            avg_keyword_vector = np.mean(keyword_vectors.toarray(), axis=0).reshape(1, -1)
            
            # Calculate similarities
            similarities = cosine_similarity(paper_vectors, avg_keyword_vector).flatten()
            
            # Return paper-relevance mapping
            return {
                paper_titles[i]: float(similarities[i]) 
                for i in range(len(paper_titles))
            }
            
        except Exception as e:
            logger.error(f"Error analyzing paper relevance: {e}")
            return {}
    
    def select_best_paper_to_mention(self, researcher: Dict[str, Any]) -> str:
        """Select the best paper to mention in the email"""
        try:
            papers = researcher.get('papers', [])
            if not papers:
                return "your research"
            
            # Get paper titles
            paper_titles = [p.get('title', '') for p in papers if p.get('title')]
            if not paper_titles:
                return "your research"
            
            # Fommes keywords for relevance analysis
            fommes_keywords = [
                "inclusive language", "gender-neutral", "pronoun", "linguistic equality",
                "language policy", "gender linguistics", "social linguistics"
            ]
            
            # Analyze relevance
            relevance_scores = self.analyze_paper_relevance(paper_titles, fommes_keywords)
            
            if relevance_scores:
                # Return most relevant paper
                best_paper = max(relevance_scores.items(), key=lambda x: x[1])
                return best_paper[0]
            else:
                # Return most recent (first in list)
                return paper_titles[0]
                
        except Exception as e:
            logger.error(f"Error selecting best paper: {e}")
            return "your research"
    
    def personalize_researcher_email(self, researcher: Dict[str, Any]) -> Dict[str, str]:
        """Generate complete personalized email for a researcher"""
        try:
            # Get personalization elements
            language = researcher.get('language', 'english')
            name = researcher.get('name', 'Researcher')
            first_name = name.split()[0] if name else 'Researcher'
            institution = researcher.get('institution', 'your institution')
            expertise = researcher.get('expertise_area', 'linguistics')
            
            # Generate compliment
            compliment = self.generate_research_compliment(researcher)
            
            # Get email templates by language
            templates = self._get_email_templates()
            template = templates.get(language, templates['english'])
            
            # Create subject
            subject = template['subject']
            
            # Create email body
            body = template['body'].format(
                researcher_name=first_name,
                full_name=name,
                institution=institution,
                expertise_area=expertise,
                research_compliment=compliment,
                specific_paper=self.select_best_paper_to_mention(researcher),
                connection_note=self.generate_connection_note(researcher)
            )
            
            return {
                'subject': subject,
                'body': body,
                'language': language
            }
            
        except Exception as e:
            logger.error(f"Error creating complete email: {e}")
            # Return basic email
            return {
                'subject': 'Academic Collaboration Opportunity - Fommes.org',
                'body': f"""Dear {researcher.get('name', 'Researcher')},

I hope this email finds you well. I am writing from Fommes.org, a platform dedicated to advancing inclusive language research and practices.

Your work in {researcher.get('expertise_area', 'linguistics')} has caught our attention, and we believe there could be valuable opportunities for collaboration.

We would love to explore potential partnerships with you and {researcher.get('institution', 'your institution')}.

Best regards,
The Fommes Research Team
contact@fommes.org""",
                'language': researcher.get('language', 'english')
            }
    
    def _get_email_templates(self) -> Dict[str, Dict[str, str]]:
        """Get email templates by language"""
        return {
            'english': {
                'subject': 'Academic Collaboration Opportunity - Fommes.org',
                'body': """Dear {researcher_name},

I hope this email finds you well. I am writing from Fommes.org, a platform dedicated to advancing inclusive language research and practices across academic communities.

{research_compliment}

Your work at {institution} particularly resonates with our mission to promote linguistic inclusivity and gender-neutral language innovations. We believe your expertise in {expertise_area} could contribute significantly to our growing network of researchers and practitioners.

Fommes.org serves as a collaborative platform where academics, linguists, and language practitioners share research, publish articles, and engage in meaningful discussions about inclusive language practices. We would be honored to feature your insights and research on our platform.

Would you be interested in exploring potential collaboration opportunities? These could include:

• Contributing articles or research findings to our platform
• Participating in academic discussions and webinars
• Collaborating on research projects with our network
• Sharing your expertise with our community of language practitioners

We believe that your perspective and research would add tremendous value to our community, and we would love to discuss how we can support your research initiatives as well.

Thank you for your time and consideration. I look forward to the possibility of connecting and exploring how we might work together to advance inclusive language practices.

Best regards,

The Fommes Research Team
contact@fommes.org
https://fommes.org

P.S. Feel free to visit our platform to learn more about our current research projects and community initiatives."""
            },
            'french': {
                'subject': 'Opportunité de collaboration académique - Fommes.org',
                'body': """Cher/Chère {researcher_name},

J'espère que ce courriel vous trouve en bonne santé. Je vous écris de la part de Fommes.org, une plateforme dédiée à l'avancement de la recherche et des pratiques de langage inclusif dans les communautés académiques.

{research_compliment}

Votre travail à {institution} résonne particulièrement avec notre mission de promouvoir l'inclusivité linguistique et les innovations en matière de langage neutre. Nous pensons que votre expertise en {expertise_area} pourrait contribuer de manière significative à notre réseau croissant de chercheurs et de praticiens.

Fommes.org sert de plateforme collaborative où les universitaires, linguistes et praticiens du langage partagent des recherches, publient des articles et s'engagent dans des discussions significatives sur les pratiques de langage inclusif.

Seriez-vous intéressé(e) à explorer des opportunités de collaboration potentielles? Celles-ci pourraient inclure:

• Contribuer des articles ou des résultats de recherche à notre plateforme
• Participer à des discussions académiques et des webinaires
• Collaborer sur des projets de recherche avec notre réseau
• Partager votre expertise avec notre communauté de praticiens du langage

Merci pour votre temps et votre considération.

Cordialement,

L'Équipe de Recherche Fommes
contact@fommes.org
https://fommes.org"""
            },
            'spanish': {
                'subject': 'Oportunidad de colaboración académica - Fommes.org',
                'body': """Estimado/a {researcher_name},

Espero que este correo le encuentre bien. Le escribo desde Fommes.org, una plataforma dedicada al avance de la investigación y prácticas de lenguaje inclusivo en comunidades académicas.

{research_compliment}

Su trabajo en {institution} resuena particularmente con nuestra misión de promover la inclusividad lingüística y las innovaciones en lenguaje neutral. Creemos que su experiencia en {expertise_area} podría contribuir significativamente a nuestra creciente red de investigadores y profesionales.

¿Estaría interesado/a en explorar oportunidades de colaboración potenciales?

Gracias por su tiempo y consideración.

Cordialmente,

El Equipo de Investigación Fommes
contact@fommes.org
https://fommes.org"""
            },
            'german': {
                'subject': 'Akademische Zusammenarbeit - Fommes.org',
                'body': """Liebe/r {researcher_name},

ich hoffe, diese E-Mail erreicht Sie bei bester Gesundheit. Ich schreibe Ihnen von Fommes.org, einer Plattform, die sich der Förderung inklusiver Sprachforschung und -praxis widmet.

{research_compliment}

Ihre Arbeit an {institution} steht besonders im Einklang mit unserer Mission, sprachliche Inklusivität zu fördern.

Wären Sie interessiert an möglichen Kooperationsmöglichkeiten?

Mit freundlichen Grüßen,

Das Fommes Forschungsteam
contact@fommes.org
https://fommes.org"""
            },
            'hebrew': {
                'subject': 'הזדמנות לשיתוף פעולה אקדמי - Fommes.org',
                'body': """שלום רב {researcher_name},

אני כותב אליך מ-Fommes.org, פלטפורמה המוקדשת לקידום מחקר ופרקטיקות של שפה כוללנית.

{research_compliment}

העבודה שלך ב{institution} מהדהדת במיוחד עם המשימה שלנו לקדם כלליות לשונית.

האם תהיה מעוניין לבחון הזדמנויות שיתוף פעולה?

בברכה,

צוות המחקר של Fommes
contact@fommes.org
https://fommes.org"""
            }
        }

# Create global instance
personalizer = PersonalizationEngine()

def personalize_email_for_researcher(researcher: Dict[str, Any]) -> Dict[str, str]:
    """Main function to personalize email for a researcher"""
    return personalizer.personalize_researcher_email(researcher)

if __name__ == "__main__":
    # Test personalization
    print("Testing personalization engine...")
    
    # Sample researcher
    test_researcher = {
        'name': 'Dr. Jane Smith',
        'institution': 'University of Example',
        'expertise_area': 'gender linguistics',
        'language': 'english',
        'papers': [
            {'title': 'Gender-Neutral Pronouns in Academic Writing', 'year': 2023},
            {'title': 'Inclusive Language Policy Implementation', 'year': 2022}
        ]
    }
    
    personalization = personalize_email_for_researcher(test_researcher)
    print(f"Generated personalization: {personalization}")
    
    print("Personalization test completed!")
