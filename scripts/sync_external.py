#!/usr/bin/env python3
"""
External Tool Sync Script
Syncs todo status to external tools like Notion, GitHub Issues, etc.
Usage: python sync_external.py
"""

import os
import json
import datetime
from pathlib import Path
import requests
from typing import Dict, List, Optional

class NotionSync:
    """Sync todos to Notion database."""
    
    def __init__(self, api_key: str, database_id: str):
        self.api_key = api_key
        self.database_id = database_id
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Notion-Version": "2022-06-28"
        }
    
    def sync_high_level_status(self, project_summaries: List[Dict]):
        """Sync high-level project status to Notion."""
        print("🔄 Syncing to Notion...")
        
        for project in project_summaries:
            try:
                # Check if project already exists
                existing_page = self._find_existing_page(project['title'])
                
                if existing_page:
                    self._update_page(existing_page['id'], project)
                else:
                    self._create_page(project)
                    
            except Exception as e:
                print(f"⚠️  Error syncing {project['title']} to Notion: {e}")
    
    def _find_existing_page(self, title: str) -> Optional[Dict]:
        """Find existing page in Notion database."""
        # Implementation would query Notion database
        # This is a placeholder for the actual implementation
        return None
    
    def _create_page(self, project: Dict):
        """Create new page in Notion."""
        # Implementation would create page in Notion
        # This is a placeholder for the actual implementation
        print(f"  📝 Would create Notion page for: {project['title']}")
    
    def _update_page(self, page_id: str, project: Dict):
        """Update existing page in Notion."""
        # Implementation would update page in Notion
        # This is a placeholder for the actual implementation
        print(f"  ✏️  Would update Notion page for: {project['title']}")

class GitHubSync:
    """Sync todos to GitHub Issues."""
    
    def __init__(self, token: str, repo: str):
        self.token = token
        self.repo = repo
        self.headers = {
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github.v3+json"
        }
    
    def sync_technical_tasks(self, technical_todos: List[Dict]):
        """Sync technical todos to GitHub Issues."""
        print("🔄 Syncing to GitHub Issues...")
        
        for todo in technical_todos:
            if self._should_sync_to_github(todo):
                try:
                    existing_issue = self._find_existing_issue(todo['title'])
                    
                    if existing_issue:
                        self._update_issue(existing_issue['number'], todo)
                    else:
                        self._create_issue(todo)
                        
                except Exception as e:
                    print(f"⚠️  Error syncing {todo['title']} to GitHub: {e}")
    
    def _should_sync_to_github(self, todo: Dict) -> bool:
        """Determine if todo should be synced to GitHub."""
        # Sync technical todos with bugs or features
        return any(tag in ['bug', 'feature', 'technical', 'frontend', 'backend'] 
                  for tag in todo.get('tags', []))
    
    def _find_existing_issue(self, title: str) -> Optional[Dict]:
        """Find existing GitHub issue."""
        # Implementation would search GitHub issues
        # This is a placeholder for the actual implementation
        return None
    
    def _create_issue(self, todo: Dict):
        """Create new GitHub issue."""
        # Implementation would create GitHub issue
        # This is a placeholder for the actual implementation
        print(f"  🐛 Would create GitHub issue for: {todo['title']}")
    
    def _update_issue(self, issue_number: int, todo: Dict):
        """Update existing GitHub issue."""
        # Implementation would update GitHub issue
        # This is a placeholder for the actual implementation
        print(f"  ✏️  Would update GitHub issue #{issue_number} for: {todo['title']}")

def load_sync_config() -> Dict:
    """Load sync configuration from file."""
    config_path = Path("docs/todos/sync-config.json")
    
    if not config_path.exists():
        # Create default config file
        default_config = {
            "notion": {
                "enabled": False,
                "api_key": "",
                "database_id": "",
                "sync_frequency": "weekly"
            },
            "github": {
                "enabled": False,
                "token": "",
                "repo": "",
                "sync_technical_only": True
            },
            "slack": {
                "enabled": False,
                "webhook_url": "",
                "channel": "#todos"
            }
        }
        
        with open(config_path, 'w') as f:
            json.dump(default_config, f, indent=2)
        
        print(f"📋 Created default sync config at: {config_path}")
        print("💡 Edit this file to enable external tool sync")
        
    with open(config_path, 'r') as f:
        return json.load(f)

def analyze_todos_for_sync():
    """Analyze todos and prepare data for external sync."""
    script_dir = Path(__file__).parent
    workspace_dir = script_dir.parent
    os.chdir(workspace_dir)
    
    project_summaries = []
    technical_todos = []
    
    # Analyze each todo file
    for md_file in Path("docs/todos").rglob("*.md"):
        if "archive" in str(md_file) or "templates" in str(md_file) or "reports" in str(md_file):
            continue
        
        try:
            with open(md_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract basic metrics
            import re
            total_tasks = len(re.findall(r'- \[[ x]\]', content))
            completed_tasks = len(re.findall(r'- \[x\]', content))
            
            # Extract title
            title_match = re.search(r'^# (.+)$', content, re.MULTILINE)
            title = title_match.group(1) if title_match else md_file.stem
            
            # Extract tags
            tags = re.findall(r'\{([^}]+)\}', content)
            all_tags = []
            for tag_group in tags:
                all_tags.extend([tag.strip() for tag in tag_group.split()])
            
            project_data = {
                'title': title,
                'filepath': str(md_file.relative_to(Path('docs/todos'))),
                'total_tasks': total_tasks,
                'completed_tasks': completed_tasks,
                'completion_rate': (completed_tasks / total_tasks) if total_tasks > 0 else 0,
                'tags': list(set(all_tags)),
                'last_updated': datetime.datetime.now().isoformat()
            }
            
            project_summaries.append(project_data)
            
            # Check if it's technical
            if any(tag in ['frontend', 'backend', 'technical', 'bug', 'feature'] for tag in all_tags):
                technical_todos.append(project_data)
                
        except Exception as e:
            print(f"⚠️  Error analyzing {md_file}: {e}")
    
    return project_summaries, technical_todos

def send_slack_summary(webhook_url: str, summary: Dict):
    """Send summary to Slack."""
    try:
        total_projects = len(summary['projects'])
        total_tasks = sum(p['total_tasks'] for p in summary['projects'])
        completed_tasks = sum(p['completed_tasks'] for p in summary['projects'])
        completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        
        message = {
            "text": f"📊 Weekly Todo Summary",
            "blocks": [
                {
                    "type": "header",
                    "text": {
                        "type": "plain_text",
                        "text": "📊 Todo Progress Update"
                    }
                },
                {
                    "type": "section",
                    "text": {
                        "type": "mrkdwn",
                        "text": f"*Overall Progress*: {completed_tasks}/{total_tasks} tasks ({completion_rate:.1f}%)\n*Active Projects*: {total_projects}"
                    }
                }
            ]
        }
        
        response = requests.post(webhook_url, json=message)
        if response.status_code == 200:
            print("✅ Slack summary sent successfully")
        else:
            print(f"⚠️  Failed to send Slack summary: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error sending Slack summary: {e}")

def main():
    """Main sync function."""
    print("🔄 Starting external tool sync...")
    
    # Load configuration
    config = load_sync_config()
    
    # Analyze todos
    project_summaries, technical_todos = analyze_todos_for_sync()
    
    if not project_summaries:
        print("📋 No todos found to sync")
        return
    
    print(f"📊 Found {len(project_summaries)} projects, {len(technical_todos)} technical todos")
    
    # Sync to Notion
    if config['notion']['enabled']:
        notion_sync = NotionSync(
            config['notion']['api_key'],
            config['notion']['database_id']
        )
        notion_sync.sync_high_level_status(project_summaries)
    else:
        print("⏭️  Notion sync disabled")
    
    # Sync to GitHub
    if config['github']['enabled']:
        github_sync = GitHubSync(
            config['github']['token'],
            config['github']['repo']
        )
        if config['github']['sync_technical_only']:
            github_sync.sync_technical_tasks(technical_todos)
        else:
            github_sync.sync_technical_tasks(project_summaries)
    else:
        print("⏭️  GitHub sync disabled")
    
    # Send Slack summary
    if config['slack']['enabled']:
        summary = {
            'projects': project_summaries,
            'generated_at': datetime.datetime.now().isoformat()
        }
        send_slack_summary(config['slack']['webhook_url'], summary)
    else:
        print("⏭️  Slack sync disabled")
    
    print("✅ External sync complete!")
    print("💡 Tip: Edit docs/todos/sync-config.json to enable specific integrations")

if __name__ == "__main__":
    main()