#!/usr/bin/env python3
"""
Sprint Progress Update Script
Updates current sprint status and moves completed tasks.
Usage: python update_sprint.py
"""

import os
import re
import datetime
from pathlib import Path

def find_current_sprint():
    """Find the current active sprint file."""
    current_sprint_path = Path("docs/todos/current-sprint.md")
    
    if current_sprint_path.exists():
        return current_sprint_path
    
    # Look for sprint files in sprints directory
    sprints_dir = Path("docs/todos/sprints")
    if sprints_dir.exists():
        sprint_files = list(sprints_dir.glob("*.md"))
        if sprint_files:
            # Return the most recent sprint file
            return max(sprint_files, key=lambda f: f.stat().st_mtime)
    
    return None

def update_sprint_progress(sprint_file):
    """Update sprint progress and daily standup."""
    print(f"📋 Updating sprint: {sprint_file.name}")
    
    with open(sprint_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Calculate current progress
    total_tasks = len(re.findall(r'- \[[ x]\]', content))
    completed_tasks = len(re.findall(r'- \[x\]', content))
    pending_tasks = total_tasks - completed_tasks
    
    if total_tasks == 0:
        print("⚠️  No tasks found in sprint file")
        return
    
    completion_rate = (completed_tasks / total_tasks) * 100
    
    print(f"📊 Sprint Progress: {completed_tasks}/{total_tasks} ({completion_rate:.1f}%)")
    
    # Add daily standup entry
    today = datetime.date.today()
    standup_entry = f"""
#### {today.strftime('%Y-%m-%d')} - Day {get_sprint_day(content, today)}
**Yesterday**: [What was completed]
**Today**: [Tasks for today]
**Blockers**: [Any issues]
"""
    
    # Find standup section and add entry
    standup_pattern = r'(### Daily Standups.*?)(\n### |$)'
    standup_match = re.search(standup_pattern, content, re.DOTALL)
    
    if standup_match:
        standup_section = standup_match.group(1)
        # Check if today's entry already exists
        if today.strftime('%Y-%m-%d') not in standup_section:
            new_standup = standup_section + standup_entry
            content = content.replace(standup_match.group(1), new_standup)
    
    # Update progress tracking section
    week_summary_pattern = r'(#### Week \d+ Summary.*?)(\n#### |$)'
    current_week = get_current_week_number()
    
    week_summary = f"""#### Week {current_week} Summary
- **Completed**: {completed_tasks} tasks
- **In Progress**: [Current work]
- **Blocked**: [Any blocked items]
- **Velocity**: {completed_tasks} tasks completed
- **Updated**: {today.strftime('%Y-%m-%d')}

"""
    
    # Replace or add week summary
    if re.search(f'#### Week {current_week} Summary', content):
        # Update existing week summary
        content = re.sub(
            f'(#### Week {current_week} Summary.*?)(\n#### |$)',
            week_summary + r'\2',
            content,
            flags=re.DOTALL
        )
    else:
        # Add new week summary
        progress_pattern = r'(### Sprint Progress Tracking.*?)(\n### |$)'
        progress_match = re.search(progress_pattern, content, re.DOTALL)
        if progress_match:
            new_progress = progress_match.group(1) + "\n" + week_summary
            content = content.replace(progress_match.group(1), new_progress)
    
    # Save updated content
    with open(sprint_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ Updated sprint progress: {completion_rate:.1f}% complete")
    return completion_rate

def get_sprint_day(content, current_date):
    """Calculate which day of the sprint we're on."""
    # Extract start date from sprint content
    start_date_pattern = r'\*\*Start Date\*\*: (\d{4}-\d{2}-\d{2})'
    start_match = re.search(start_date_pattern, content)
    
    if start_match:
        start_date = datetime.datetime.strptime(start_match.group(1), '%Y-%m-%d').date()
        delta = current_date - start_date
        return delta.days + 1
    
    return 1

def get_current_week_number():
    """Get current week number of the year."""
    today = datetime.date.today()
    return today.isocalendar()[1]

def move_completed_tasks_to_backlog():
    """Move completed tasks from current sprint to backlog."""
    current_sprint = find_current_sprint()
    if not current_sprint:
        print("⚠️  No current sprint found")
        return
    
    backlog_path = Path("docs/todos/backlog.md")
    if not backlog_path.exists():
        print("⚠️  Backlog file not found")
        return
    
    with open(current_sprint, 'r', encoding='utf-8') as f:
        sprint_content = f.read()
    
    with open(backlog_path, 'r', encoding='utf-8') as f:
        backlog_content = f.read()
    
    # Find completed tasks in sprint
    completed_tasks = re.findall(r'- \[x\] \{[^}]*\} [^\n]*', sprint_content)
    
    if not completed_tasks:
        print("📋 No completed tasks to archive")
        return
    
    print(f"📦 Found {len(completed_tasks)} completed tasks to archive")
    
    # Add completed tasks to backlog archive section
    archive_section = "\n## Recently Completed\n\n"
    for task in completed_tasks:
        archive_section += task + f" - Completed: {datetime.date.today().strftime('%Y-%m-%d')}\n"
    
    # Add archive section to backlog
    if "## Recently Completed" in backlog_content:
        # Replace existing section
        backlog_content = re.sub(
            r'## Recently Completed.*?(\n## |$)',
            archive_section + r'\1',
            backlog_content,
            flags=re.DOTALL
        )
    else:
        # Add new section at the end
        backlog_content += "\n" + archive_section
    
    # Remove completed tasks from sprint
    for task in completed_tasks:
        sprint_content = sprint_content.replace(task, "")
    
    # Clean up empty lines
    sprint_content = re.sub(r'\n\n\n+', '\n\n', sprint_content)
    
    # Save updated files
    with open(current_sprint, 'w', encoding='utf-8') as f:
        f.write(sprint_content)
    
    with open(backlog_path, 'w', encoding='utf-8') as f:
        f.write(backlog_content)
    
    print(f"✅ Moved {len(completed_tasks)} completed tasks to backlog")

def suggest_next_sprint_tasks():
    """Suggest tasks for next sprint based on backlog priorities."""
    backlog_path = Path("docs/todos/backlog.md")
    if not backlog_path.exists():
        return
    
    with open(backlog_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find high priority tasks
    high_priority_tasks = re.findall(r'- \[ \].*\{[^}]*high[^}]*\}.*', content, re.IGNORECASE)
    urgent_tasks = re.findall(r'- \[ \].*\{[^}]*urgent[^}]*\}.*', content, re.IGNORECASE)
    
    suggestions = []
    
    if urgent_tasks:
        suggestions.extend(urgent_tasks[:3])  # Top 3 urgent
    
    if high_priority_tasks:
        suggestions.extend([task for task in high_priority_tasks[:5] if task not in suggestions])
    
    if suggestions:
        print("\n💡 Suggested tasks for next sprint:")
        for i, task in enumerate(suggestions[:8], 1):  # Max 8 suggestions
            clean_task = re.sub(r'\{[^}]*\}', '', task).replace('- [ ]', '').strip()
            print(f"   {i}. {clean_task}")

def main():
    """Main function to update sprint progress."""
    print("🏃 Updating sprint progress...")
    
    # Change to workspace directory
    script_dir = Path(__file__).parent
    workspace_dir = script_dir.parent
    os.chdir(workspace_dir)
    
    # Find current sprint
    current_sprint = find_current_sprint()
    if not current_sprint:
        print("❌ No current sprint found")
        print("💡 Create a sprint using: Ctrl+Shift+P > Tasks: Run Task > Create New Sprint Todo")
        return
    
    # Update sprint progress
    completion_rate = update_sprint_progress(current_sprint)
    
    # If sprint is mostly complete, suggest archiving
    if completion_rate > 80:
        print("\n🎉 Sprint is nearly complete!")
        response = input("❓ Archive completed tasks to backlog? (y/N): ").strip().lower()
        if response == 'y':
            move_completed_tasks_to_backlog()
            suggest_next_sprint_tasks()
    
    print(f"\n✅ Sprint update complete!")
    print(f"📁 Sprint file: {current_sprint}")

if __name__ == "__main__":
    main()