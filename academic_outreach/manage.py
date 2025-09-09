"""
Management utilities for the academic outreach system
"""
import json
import csv
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional
import logging

from database.models import db

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OutreachManager:
    """Management utilities for the outreach system"""
    
    def __init__(self):
        self.exports_dir = Path("exports")
        self.exports_dir.mkdir(exist_ok=True)
        
        self.logs_dir = Path("logs")
        self.logs_dir.mkdir(exist_ok=True)
    
    def export_researchers(self, language: str = None, contact_status: str = None, 
                          format: str = 'csv') -> str:
        """Export researchers to CSV or JSON"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            # Build filename
            filename_parts = ['researchers', timestamp]
            if language:
                filename_parts.insert(-1, language)
            if contact_status:
                filename_parts.insert(-1, contact_status)
            
            extension = 'csv' if format == 'csv' else 'json'
            filename = '_'.join(filename_parts) + f'.{extension}'
            filepath = self.exports_dir / filename
            
            # Get data from database
            if format == 'csv':
                db.export_data(str(filepath), language)
            else:
                # JSON export
                researchers = self._get_researchers_for_export(language, contact_status)
                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(researchers, f, indent=2, ensure_ascii=False, default=str)
            
            logger.info(f"Researchers exported to {filepath}")
            return str(filepath)
            
        except Exception as e:
            logger.error(f"Error exporting researchers: {e}")
            raise
    
    def _get_researchers_for_export(self, language: str = None, contact_status: str = None) -> List[Dict[str, Any]]:
        """Get researchers for export"""
        try:
            import sqlite3
            from config.settings import DATABASE_PATH
            
            with sqlite3.connect(DATABASE_PATH) as conn:
                conn.row_factory = sqlite3.Row
                
                query = "SELECT * FROM researchers"
                params = []
                conditions = []
                
                if language:
                    conditions.append("language = ?")
                    params.append(language)
                
                if contact_status:
                    conditions.append("contact_status = ?")
                    params.append(contact_status)
                
                if conditions:
                    query += " WHERE " + " AND ".join(conditions)
                
                query += " ORDER BY created_at DESC"
                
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
            logger.error(f"Error getting researchers for export: {e}")
            return []
    
    def generate_status_report(self) -> Dict[str, Any]:
        """Generate comprehensive status report"""
        try:
            stats = db.get_statistics()
            
            report = {
                'generated_at': datetime.now().isoformat(),
                'summary': {
                    'total_researchers': stats.get('total_researchers', 0),
                    'researchers_by_language': stats.get('by_language', {}),
                    'contact_status_breakdown': stats.get('by_contact_status', {}),
                    'response_rates': stats.get('response_rates', {}),
                    'recent_activity': {
                        'added_this_week': stats.get('added_this_week', 0),
                        'emails_sent_this_week': stats.get('emails_sent_this_week', 0)
                    }
                }
            }
            
            # Calculate response rate percentage
            contacted = stats.get('by_contact_status', {}).get('contacted', 0)
            responded = sum(stats.get('response_rates', {}).values()) - stats.get('response_rates', {}).get('no_response', 0)
            
            if contacted > 0:
                response_rate = (responded / contacted) * 100
                report['summary']['overall_response_rate'] = f"{response_rate:.1f}%"
            else:
                report['summary']['overall_response_rate'] = "0.0%"
            
            # Get recent campaign results
            report['recent_campaigns'] = self._get_recent_campaigns()
            
            # Get top institutions
            report['top_institutions'] = self._get_top_institutions()
            
            # Get language distribution
            report['language_analysis'] = self._analyze_language_distribution()
            
            return report
            
        except Exception as e:
            logger.error(f"Error generating status report: {e}")
            return {'error': str(e)}
    
    def _get_recent_campaigns(self, days: int = 7) -> List[Dict[str, Any]]:
        """Get recent campaign results"""
        try:
            import sqlite3
            from config.settings import DATABASE_PATH
            
            since_date = (datetime.now() - timedelta(days=days)).isoformat()
            
            with sqlite3.connect(DATABASE_PATH) as conn:
                conn.row_factory = sqlite3.Row
                
                query = """
                    SELECT campaign_name, email_type, COUNT(*) as count, 
                           DATE(sent_at) as date
                    FROM email_campaigns 
                    WHERE sent_at > ?
                    GROUP BY campaign_name, email_type, DATE(sent_at)
                    ORDER BY date DESC
                """
                
                cursor = conn.execute(query, (since_date,))
                campaigns = [dict(row) for row in cursor.fetchall()]
                
                return campaigns
                
        except Exception as e:
            logger.error(f"Error getting recent campaigns: {e}")
            return []
    
    def _get_top_institutions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get top institutions by researcher count"""
        try:
            import sqlite3
            from config.settings import DATABASE_PATH
            
            with sqlite3.connect(DATABASE_PATH) as conn:
                conn.row_factory = sqlite3.Row
                
                query = """
                    SELECT institution, COUNT(*) as researcher_count
                    FROM researchers 
                    WHERE institution IS NOT NULL AND institution != ''
                    GROUP BY institution
                    ORDER BY researcher_count DESC
                    LIMIT ?
                """
                
                cursor = conn.execute(query, (limit,))
                institutions = [dict(row) for row in cursor.fetchall()]
                
                return institutions
                
        except Exception as e:
            logger.error(f"Error getting top institutions: {e}")
            return []
    
    def _analyze_language_distribution(self) -> Dict[str, Any]:
        """Analyze language distribution"""
        try:
            import sqlite3
            from config.settings import DATABASE_PATH
            
            with sqlite3.connect(DATABASE_PATH) as conn:
                conn.row_factory = sqlite3.Row
                
                # Get researchers by language and contact status
                query = """
                    SELECT language, contact_status, COUNT(*) as count
                    FROM researchers
                    GROUP BY language, contact_status
                """
                
                cursor = conn.execute(query)
                results = cursor.fetchall()
                
                # Organize by language
                analysis = {}
                for row in results:
                    lang = row['language']
                    if lang not in analysis:
                        analysis[lang] = {}
                    analysis[lang][row['contact_status']] = row['count']
                
                return analysis
                
        except Exception as e:
            logger.error(f"Error analyzing language distribution: {e}")
            return {}
    
    def save_report(self, report: Dict[str, Any], filename: str = None) -> str:
        """Save report to file"""
        try:
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"status_report_{timestamp}.json"
            
            filepath = self.logs_dir / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2, ensure_ascii=False, default=str)
            
            logger.info(f"Report saved to {filepath}")
            return str(filepath)
            
        except Exception as e:
            logger.error(f"Error saving report: {e}")
            raise
    
    def cleanup_old_data(self, days: int = 365):
        """Clean up old data"""
        try:
            logger.info(f"Cleaning up data older than {days} days...")
            db.cleanup_old_data(days)
            
            # Also clean up old export files
            cutoff_date = datetime.now() - timedelta(days=days)
            
            cleaned_files = 0
            for file_path in self.exports_dir.glob("*"):
                if file_path.is_file():
                    file_date = datetime.fromtimestamp(file_path.stat().st_mtime)
                    if file_date < cutoff_date:
                        file_path.unlink()
                        cleaned_files += 1
            
            logger.info(f"Cleaned up {cleaned_files} old export files")
            
        except Exception as e:
            logger.error(f"Error during cleanup: {e}")
            raise
    
    def get_researcher_details(self, email: str) -> Optional[Dict[str, Any]]:
        """Get detailed information about a specific researcher"""
        try:
            researcher = db.get_researcher_by_email(email)
            if not researcher:
                return None
            
            # Get email campaign history
            import sqlite3
            from config.settings import DATABASE_PATH
            
            with sqlite3.connect(DATABASE_PATH) as conn:
                conn.row_factory = sqlite3.Row
                
                query = """
                    SELECT * FROM email_campaigns 
                    WHERE researcher_id = ?
                    ORDER BY sent_at DESC
                """
                
                cursor = conn.execute(query, (researcher['id'],))
                campaigns = [dict(row) for row in cursor.fetchall()]
            
            researcher['email_history'] = campaigns
            return researcher
            
        except Exception as e:
            logger.error(f"Error getting researcher details: {e}")
            return None
    
    def update_researcher_status(self, email: str, status: str, notes: str = None) -> bool:
        """Update researcher contact status"""
        try:
            researcher = db.get_researcher_by_email(email)
            if not researcher:
                logger.error(f"Researcher with email {email} not found")
                return False
            
            additional_data = {}
            if notes:
                additional_data['contact_notes'] = notes
            
            if status in ['responded', 'interested', 'not_interested']:
                additional_data['response_status'] = status
                additional_data['response_date'] = datetime.now().isoformat()
            
            db.update_contact_status(researcher['id'], status, additional_data)
            logger.info(f"Updated researcher {email} status to {status}")
            return True
            
        except Exception as e:
            logger.error(f"Error updating researcher status: {e}")
            return False

# Create global manager instance
manager = OutreachManager()

def export_data(language: str = None, format: str = 'csv') -> str:
    """Export researcher data"""
    return manager.export_researchers(language=language, format=format)

def generate_report() -> Dict[str, Any]:
    """Generate status report"""
    return manager.generate_status_report()

def cleanup_data(days: int = 365):
    """Clean up old data"""
    manager.cleanup_old_data(days)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "report":
            report = generate_report()
            filepath = manager.save_report(report)
            print(f"Report generated: {filepath}")
            
        elif command == "export":
            language = sys.argv[2] if len(sys.argv) > 2 else None
            format = sys.argv[3] if len(sys.argv) > 3 else 'csv'
            filepath = export_data(language, format)
            print(f"Data exported: {filepath}")
            
        elif command == "cleanup":
            days = int(sys.argv[2]) if len(sys.argv) > 2 else 365
            cleanup_data(days)
            print(f"Cleanup completed (data older than {days} days)")
            
        else:
            print("Usage: python manage.py [report|export|cleanup]")
    else:
        # Default: generate report
        report = generate_report()
        print(json.dumps(report, indent=2))
