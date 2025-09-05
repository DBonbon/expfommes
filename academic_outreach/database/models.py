"""
Database models for academic outreach system using SQLite
"""
import sqlite3
import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional, Any
import logging

from config.settings import DATABASE_PATH

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DatabaseManager:
    """Manages the SQLite database for researcher data"""
    
    def __init__(self, db_path: str = DATABASE_PATH):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the database with required tables"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute('''
                    CREATE TABLE IF NOT EXISTS researchers (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        email TEXT UNIQUE,
                        institution TEXT,
                        department TEXT,
                        language TEXT NOT NULL,
                        expertise_area TEXT,
                        papers JSON,
                        google_scholar_url TEXT,
                        h_index INTEGER,
                        citation_count INTEGER,
                        recent_publications INTEGER,
                        contact_notes TEXT,
                        personal_website TEXT,
                        orcid_id TEXT,
                        
                        -- Contact tracking
                        contact_status TEXT DEFAULT 'not_contacted',
                        first_contact_date TIMESTAMP,
                        last_contact_date TIMESTAMP,
                        response_status TEXT DEFAULT 'no_response',
                        response_date TIMESTAMP,
                        follow_up_count INTEGER DEFAULT 0,
                        
                        -- Email tracking
                        email_opened BOOLEAN DEFAULT FALSE,
                        email_clicked BOOLEAN DEFAULT FALSE,
                        unsubscribed BOOLEAN DEFAULT FALSE,
                        
                        -- Data quality
                        data_quality_score REAL DEFAULT 0.0,
                        last_verified TIMESTAMP,
                        source_urls JSON,
                        
                        -- Timestamps
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                ''')
                
                conn.execute('''
                    CREATE TABLE IF NOT EXISTS email_campaigns (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        researcher_id INTEGER,
                        campaign_name TEXT,
                        email_type TEXT,
                        subject TEXT,
                        sent_at TIMESTAMP,
                        opened_at TIMESTAMP,
                        clicked_at TIMESTAMP,
                        responded_at TIMESTAMP,
                        bounce_status TEXT,
                        error_message TEXT,
                        FOREIGN KEY (researcher_id) REFERENCES researchers (id)
                    )
                ''')
                
                conn.execute('''
                    CREATE TABLE IF NOT EXISTS search_results (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        search_query TEXT,
                        language TEXT,
                        source TEXT,
                        results_count INTEGER,
                        search_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        processing_status TEXT DEFAULT 'pending'
                    )
                ''')
                
                # Create indexes for better performance
                conn.execute('CREATE INDEX IF NOT EXISTS idx_researchers_email ON researchers(email)')
                conn.execute('CREATE INDEX IF NOT EXISTS idx_researchers_language ON researchers(language)')
                conn.execute('CREATE INDEX IF NOT EXISTS idx_researchers_status ON researchers(contact_status)')
                conn.execute('CREATE INDEX IF NOT EXISTS idx_campaigns_researcher ON email_campaigns(researcher_id)')
                
                conn.commit()
                logger.info("Database initialized successfully")
                
        except Exception as e:
            logger.error(f"Error initializing database: {e}")
            raise

    def add_researcher(self, researcher_data: Dict[str, Any]) -> int:
        """Add a new researcher to the database"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                # Convert lists/dicts to JSON strings
                if 'papers' in researcher_data and isinstance(researcher_data['papers'], (list, dict)):
                    researcher_data['papers'] = json.dumps(researcher_data['papers'])
                if 'source_urls' in researcher_data and isinstance(researcher_data['source_urls'], list):
                    researcher_data['source_urls'] = json.dumps(researcher_data['source_urls'])
                
                # Set update timestamp
                researcher_data['updated_at'] = datetime.now().isoformat()
                
                columns = list(researcher_data.keys())
                placeholders = ['?' for _ in columns]
                values = list(researcher_data.values())
                
                query = f'''
                    INSERT INTO researchers ({', '.join(columns)})
                    VALUES ({', '.join(placeholders)})
                '''
                
                cursor = conn.execute(query, values)
                researcher_id = cursor.lastrowid
                conn.commit()
                
                logger.info(f"Added researcher: {researcher_data.get('name')} (ID: {researcher_id})")
                return researcher_id
                
        except sqlite3.IntegrityError as e:
            if 'UNIQUE constraint failed' in str(e):
                logger.warning(f"Researcher with email {researcher_data.get('email')} already exists")
                return self.get_researcher_by_email(researcher_data.get('email'))['id']
            else:
                logger.error(f"Integrity error adding researcher: {e}")
                raise
        except Exception as e:
            logger.error(f"Error adding researcher: {e}")
            raise

    def get_researcher_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """Get researcher by email address"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.row_factory = sqlite3.Row
                cursor = conn.execute('SELECT * FROM researchers WHERE email = ?', (email,))
                row = cursor.fetchone()
                
                if row:
                    researcher = dict(row)
                    # Parse JSON fields
                    if researcher['papers']:
                        researcher['papers'] = json.loads(researcher['papers'])
                    if researcher['source_urls']:
                        researcher['source_urls'] = json.loads(researcher['source_urls'])
                    return researcher
                return None
                
        except Exception as e:
            logger.error(f"Error getting researcher by email: {e}")
            return None

    def get_researchers_to_contact(self, language: str = None, limit: int = 20) -> List[Dict[str, Any]]:
        """Get researchers who haven't been contacted yet"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.row_factory = sqlite3.Row
                
                query = '''
                    SELECT * FROM researchers 
                    WHERE contact_status = 'not_contacted' 
                    AND email IS NOT NULL 
                    AND email != ''
                '''
                params = []
                
                if language:
                    query += ' AND language = ?'
                    params.append(language)
                
                query += ' ORDER BY data_quality_score DESC, citation_count DESC LIMIT ?'
                params.append(limit)
                
                cursor = conn.execute(query, params)
                researchers = []
                
                for row in cursor.fetchall():
                    researcher = dict(row)
                    # Parse JSON fields
                    if researcher['papers']:
                        researcher['papers'] = json.loads(researcher['papers'])
                    if researcher['source_urls']:
                        researcher['source_urls'] = json.loads(researcher['source_urls'])
                    researchers.append(researcher)
                
                return researchers
                
        except Exception as e:
            logger.error(f"Error getting researchers to contact: {e}")
            return []

    def update_contact_status(self, researcher_id: int, status: str, additional_data: Dict[str, Any] = None):
        """Update researcher contact status"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                update_data = {
                    'contact_status': status,
                    'updated_at': datetime.now().isoformat()
                }
                
                if status == 'contacted':
                    update_data['first_contact_date'] = datetime.now().isoformat()
                    update_data['last_contact_date'] = datetime.now().isoformat()
                
                if additional_data:
                    update_data.update(additional_data)
                
                # Build UPDATE query
                set_clause = ', '.join([f"{k} = ?" for k in update_data.keys()])
                values = list(update_data.values()) + [researcher_id]
                
                query = f'UPDATE researchers SET {set_clause} WHERE id = ?'
                conn.execute(query, values)
                conn.commit()
                
                logger.info(f"Updated researcher {researcher_id} status to {status}")
                
        except Exception as e:
            logger.error(f"Error updating contact status: {e}")
            raise

    def log_email_campaign(self, campaign_data: Dict[str, Any]) -> int:
        """Log an email campaign"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                columns = list(campaign_data.keys())
                placeholders = ['?' for _ in columns]
                values = list(campaign_data.values())
                
                query = f'''
                    INSERT INTO email_campaigns ({', '.join(columns)})
                    VALUES ({', '.join(placeholders)})
                '''
                
                cursor = conn.execute(query, values)
                campaign_id = cursor.lastrowid
                conn.commit()
                
                return campaign_id
                
        except Exception as e:
            logger.error(f"Error logging email campaign: {e}")
            raise

    def get_statistics(self) -> Dict[str, Any]:
        """Get database statistics"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                stats = {}
                
                # Total researchers
                cursor = conn.execute('SELECT COUNT(*) FROM researchers')
                stats['total_researchers'] = cursor.fetchone()[0]
                
                # By language
                cursor = conn.execute('SELECT language, COUNT(*) FROM researchers GROUP BY language')
                stats['by_language'] = dict(cursor.fetchall())
                
                # By contact status
                cursor = conn.execute('SELECT contact_status, COUNT(*) FROM researchers GROUP BY contact_status')
                stats['by_contact_status'] = dict(cursor.fetchall())
                
                # Response rates
                cursor = conn.execute('SELECT response_status, COUNT(*) FROM researchers WHERE contact_status = "contacted" GROUP BY response_status')
                stats['response_rates'] = dict(cursor.fetchall())
                
                # Recent activity
                week_ago = (datetime.now() - timedelta(days=7)).isoformat()
                cursor = conn.execute('SELECT COUNT(*) FROM researchers WHERE created_at > ?', (week_ago,))
                stats['added_this_week'] = cursor.fetchone()[0]
                
                cursor = conn.execute('SELECT COUNT(*) FROM email_campaigns WHERE sent_at > ?', (week_ago,))
                stats['emails_sent_this_week'] = cursor.fetchone()[0]
                
                return stats
                
        except Exception as e:
            logger.error(f"Error getting statistics: {e}")
            return {}

    def export_data(self, output_file: str, language: str = None):
        """Export researcher data to CSV"""
        try:
            import pandas as pd
            
            with sqlite3.connect(self.db_path) as conn:
                query = 'SELECT * FROM researchers'
                params = []
                
                if language:
                    query += ' WHERE language = ?'
                    params.append(language)
                
                df = pd.read_sql_query(query, conn, params=params)
                df.to_csv(output_file, index=False)
                logger.info(f"Data exported to {output_file}")
                
        except Exception as e:
            logger.error(f"Error exporting data: {e}")
            raise

    def cleanup_old_data(self, days: int = 365):
        """Clean up old data based on retention policy"""
        try:
            cutoff_date = (datetime.now() - timedelta(days=days)).isoformat()
            
            with sqlite3.connect(self.db_path) as conn:
                # Delete old search results
                cursor = conn.execute('DELETE FROM search_results WHERE search_date < ?', (cutoff_date,))
                deleted_searches = cursor.rowcount
                
                # Delete old campaign logs (but keep researcher data)
                cursor = conn.execute('DELETE FROM email_campaigns WHERE sent_at < ?', (cutoff_date,))
                deleted_campaigns = cursor.rowcount
                
                conn.commit()
                
                logger.info(f"Cleanup complete: {deleted_searches} search results, {deleted_campaigns} campaigns deleted")
                
        except Exception as e:
            logger.error(f"Error during cleanup: {e}")
            raise

# Create a global database instance
db = DatabaseManager()

if __name__ == "__main__":
    # Test the database
    print("Testing database...")
    stats = db.get_statistics()
    print(f"Database statistics: {stats}")
    print("Database test completed successfully!")
