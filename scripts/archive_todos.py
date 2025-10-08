#!/usr/bin/env python3
"""
Todo Archival Script
Archives completed todos and generates completion summaries.
Usage: python archive_todos.py
"""

import os
import re
import datetime
from pathlib import Path
import shutil

def find_completed_todos(directory):
    """Find all completed todos in a directory."""
    completed_todos = []
    
    for md_file in Path(directory).rglob("*.md"):
        if "archive" in str(md_file) or "templates" in str(md_file):
            continue
            
        try:
            with open(md_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Count total, completed, and irrelevant checkboxes
            total_tasks = len(re.findall(r'- \[[ x0]\]', content))
            completed_tasks = len(re.findall(r'- \[x\]', content))
            irrelevant_tasks = len(re.findall(r'- \[0\]', content))
            pending_tasks = total_tasks - completed_tasks - irrelevant_tasks
            
            if total_tasks > 0:
                completion_rate = (completed_tasks + irrelevant_tasks) / total_tasks
                
                # Consider todo completed if 90%+ tasks are done or irrelevant
                if completion_rate >= 0.9:
                    completed_todos.append({
                        'file': md_file,
                        'completion_rate': completion_rate,
                        'total_tasks': total_tasks,
                        'completed_tasks': completed_tasks,
                        'irrelevant_tasks': irrelevant_tasks,
                        'pending_tasks': pending_tasks
                    })
        except Exception as e:
            print(f"⚠️  Error reading {md_file}: {e}")
    
    return completed_todos

def archive_todo(todo_info):
    """Archive a completed todo file."""
    source_file = todo_info['file']
    
    # Determine archive location based on source
    relative_path = source_file.relative_to(Path("docs/todos"))
    
    # Create archive structure
    archive_dir = Path("docs/todos/archive") / datetime.date.today().strftime("%Y-%m")
    archive_dir.mkdir(parents=True, exist_ok=True)
    
    # Create filename with completion date
    date_str = datetime.date.today().strftime("%Y%m%d")
    filename = f"{date_str}-{source_file.name}"
    archive_path = archive_dir / filename
    
    # Copy file to archive
    shutil.copy2(source_file, archive_path)
    
    # Add completion metadata to archived file
    with open(archive_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    completion_info = f"""
<!-- ARCHIVED -->
**Archived**: {datetime.date.today().strftime("%Y-%m-%d")}
**Completion Rate**: {todo_info['completion_rate']:.1%} ({todo_info['completed_tasks']}/{todo_info['total_tasks']} tasks)
**Original Location**: {relative_path}

---

"""
    
    with open(archive_path, 'w', encoding='utf-8') as f:
        f.write(completion_info + content)
    
    return archive_path

def update_completion_log(archived_todos):
    """Update the completion log with archived todos."""
    log_file = Path("docs/todos/archive/completion-log.md")
    
    # Create log if it doesn't exist
    if not log_file.exists():
        with open(log_file, 'w', encoding='utf-8') as f:
            f.write("# Todo Completion Log\n\n")
    
    # Add new entries
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f"\n## {datetime.date.today().strftime('%Y-%m-%d')}\n\n")
        
        for todo in archived_todos:
            source_name = todo['original_file'].stem
            completion_rate = todo['completion_rate']
            f.write(f"- **{source_name}** - {completion_rate:.1%} complete ({todo['completed_tasks']}/{todo['total_tasks']} tasks)\n")
        
        f.write(f"\nTotal archived: {len(archived_todos)} todos\n")

def main():
    """Main archival process."""
    print("🗂️  Starting todo archival process...")
    
    # Change to workspace directory
    script_dir = Path(__file__).parent
    workspace_dir = script_dir.parent
    os.chdir(workspace_dir)
    
    # Find completed todos
    completed_todos = find_completed_todos("docs/todos")
    
    if not completed_todos:
        print("✅ No completed todos found to archive.")
        return
    
    print(f"\n📋 Found {len(completed_todos)} completed todos:")
    for todo in completed_todos:
        print(f"   • {todo['file'].name} - {todo['completion_rate']:.1%} complete")
    
    # Ask for confirmation
    response = input(f"\n❓ Archive these {len(completed_todos)} todos? (y/N): ").strip().lower()
    if response != 'y':
        print("❌ Archival cancelled.")
        return
    
    # Archive each todo
    archived_todos = []
    for todo in completed_todos:
        try:
            archive_path = archive_todo(todo)
            archived_todos.append({
                'original_file': todo['file'],
                'archive_path': archive_path,
                'completion_rate': todo['completion_rate'],
                'completed_tasks': todo['completed_tasks'],
                'total_tasks': todo['total_tasks']
            })
            print(f"✅ Archived: {todo['file'].name} → {archive_path}")
            
            # Remove original file
            todo['file'].unlink()
            print(f"🗑️  Removed: {todo['file']}")
            
        except Exception as e:
            print(f"❌ Error archiving {todo['file']}: {e}")
    
    # Update completion log
    if archived_todos:
        update_completion_log(archived_todos)
        print(f"\n📊 Updated completion log with {len(archived_todos)} entries")
    
    print(f"\n🎉 Archival complete! Archived {len(archived_todos)} todos.")
    print(f"📁 Archive location: docs/todos/archive/{datetime.date.today().strftime('%Y-%m')}/")

if __name__ == "__main__":
    main()