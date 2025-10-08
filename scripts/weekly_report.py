#!/usr/bin/env python3
"""
Weekly Todo Report Generator
Generates a comprehensive weekly report of todo progress across all projects.
Usage: python weekly_report.py
"""

import os
import re
import datetime
from pathlib import Path
from collections import defaultdict

def analyze_todo_file(filepath):
    """Analyze a single todo file and extract metrics."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract basic metrics
        total_tasks = len(re.findall(r'- \[[ x]\]', content))
        completed_tasks = len(re.findall(r'- \[x\]', content))
        pending_tasks = total_tasks - completed_tasks
        
        # Extract tags
        tags = re.findall(r'\{([^}]+)\}', content)
        
        # Extract title/heading
        title_match = re.search(r'^# (.+)$', content, re.MULTILINE)
        title = title_match.group(1) if title_match else filepath.stem
        
        # Calculate completion rate
        completion_rate = (completed_tasks / total_tasks) if total_tasks > 0 else 0
        
        return {
            'title': title,
            'filepath': filepath,
            'total_tasks': total_tasks,
            'completed_tasks': completed_tasks,
            'pending_tasks': pending_tasks,
            'completion_rate': completion_rate,
            'tags': tags,
            'content': content
        }
    except Exception as e:
        print(f"⚠️  Error analyzing {filepath}: {e}")
        return None

def extract_high_priority_tasks(todo_files):
    """Extract high priority tasks from all todo files."""
    high_priority_tasks = []
    
    for todo in todo_files:
        if not todo:
            continue
            
        # Look for tasks with priority indicators
        priority_patterns = [
            r'- \[ \].*\{[^}]*urgent[^}]*\}.*',
            r'- \[ \].*\{[^}]*high[^}]*\}.*',
            r'- \[ \].*\{[^}]*critical[^}]*\}.*'
        ]
        
        for pattern in priority_patterns:
            matches = re.findall(pattern, todo['content'], re.IGNORECASE)
            for match in matches:
                # Clean up the task text
                task_text = re.sub(r'\{[^}]*\}', '', match).strip()
                task_text = task_text.replace('- [ ]', '').strip()
                
                high_priority_tasks.append({
                    'task': task_text,
                    'source': todo['title'],
                    'filepath': todo['filepath']
                })
    
    return high_priority_tasks

def generate_tag_summary(todo_files):
    """Generate summary by tags across all todos."""
    tag_stats = defaultdict(lambda: {'total': 0, 'completed': 0, 'pending': 0})
    
    for todo in todo_files:
        if not todo:
            continue
            
        # Find all tasks with tags
        task_lines = re.findall(r'- \[[ x]\].*\{([^}]+)\}.*', todo['content'])
        completed_lines = re.findall(r'- \[x\].*\{([^}]+)\}.*', todo['content'])
        
        for tag_line in task_lines:
            tags = [tag.strip() for tag in tag_line.split('}') if tag.strip()]
            for tag_group in tags:
                individual_tags = [t.strip() for t in tag_group.replace('{', '').split() if t.strip()]
                for tag in individual_tags:
                    tag_stats[tag]['total'] += 1
        
        for tag_line in completed_lines:
            tags = [tag.strip() for tag in tag_line.split('}') if tag.strip()]
            for tag_group in tags:
                individual_tags = [t.strip() for t in tag_group.replace('{', '').split() if t.strip()]
                for tag in individual_tags:
                    tag_stats[tag]['completed'] += 1
    
    # Calculate pending for each tag
    for tag in tag_stats:
        tag_stats[tag]['pending'] = tag_stats[tag]['total'] - tag_stats[tag]['completed']
    
    return dict(tag_stats)

def generate_report():
    """Generate the complete weekly report."""
    print("📊 Generating weekly todo report...")
    
    # Change to workspace directory
    script_dir = Path(__file__).parent
    workspace_dir = script_dir.parent
    os.chdir(workspace_dir)
    
    # Collect all todo files
    todo_files = []
    for md_file in Path("docs/todos").rglob("*.md"):
        if "archive" in str(md_file) or "templates" in str(md_file):
            continue
        
        analysis = analyze_todo_file(md_file)
        if analysis:
            todo_files.append(analysis)
    
    # Generate report content
    report_date = datetime.date.today()
    week_start = report_date - datetime.timedelta(days=report_date.weekday())
    week_end = week_start + datetime.timedelta(days=6)
    
    report_content = f"""# Weekly Todo Report
**Week of**: {week_start.strftime('%B %d')} - {week_end.strftime('%B %d, %Y')}
**Generated**: {report_date.strftime('%Y-%m-%d %H:%M')}

## 📈 Overall Progress

"""
    
    # Overall statistics
    total_tasks = sum(todo['total_tasks'] for todo in todo_files)
    completed_tasks = sum(todo['completed_tasks'] for todo in todo_files)
    pending_tasks = total_tasks - completed_tasks
    overall_completion = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
    
    report_content += f"""### Summary
- **Total Tasks**: {total_tasks}
- **Completed**: {completed_tasks} ({overall_completion:.1f}%)
- **Pending**: {pending_tasks}
- **Active Todo Files**: {len(todo_files)}

"""
    
    # Project breakdown
    report_content += "## 📋 Project Breakdown\n\n"
    
    # Sort by completion rate (lowest first to highlight what needs attention)
    sorted_todos = sorted(todo_files, key=lambda x: x['completion_rate'])
    
    for todo in sorted_todos:
        status_emoji = "🟢" if todo['completion_rate'] > 0.8 else "🟡" if todo['completion_rate'] > 0.5 else "🔴"
        
        report_content += f"""### {status_emoji} {todo['title']}
- **Progress**: {todo['completed_tasks']}/{todo['total_tasks']} ({todo['completion_rate']:.1f}%)
- **File**: `{todo['filepath'].relative_to(Path('docs/todos'))}`

"""
    
    # High priority tasks
    high_priority = extract_high_priority_tasks(todo_files)
    if high_priority:
        report_content += "## 🚨 High Priority Tasks\n\n"
        for task in high_priority[:10]:  # Limit to top 10
            report_content += f"- **{task['source']}**: {task['task']}\n"
        report_content += "\n"
    
    # Tag summary
    tag_stats = generate_tag_summary(todo_files)
    if tag_stats:
        report_content += "## 🏷️ Progress by Category\n\n"
        
        # Sort tags by total tasks (most active first)
        sorted_tags = sorted(tag_stats.items(), key=lambda x: x[1]['total'], reverse=True)
        
        for tag, stats in sorted_tags[:15]:  # Top 15 tags
            completion_rate = (stats['completed'] / stats['total'] * 100) if stats['total'] > 0 else 0
            report_content += f"- **{tag}**: {stats['completed']}/{stats['total']} ({completion_rate:.0f}%)\n"
        
        report_content += "\n"
    
    # Recommendations
    report_content += """## 💡 Recommendations

### Focus Areas This Week
"""
    
    # Find areas that need attention
    low_completion_todos = [todo for todo in todo_files if todo['completion_rate'] < 0.3 and todo['total_tasks'] > 0]
    if low_completion_todos:
        report_content += "**Projects needing attention** (< 30% complete):\n"
        for todo in low_completion_todos[:5]:
            report_content += f"- {todo['title']} ({todo['completion_rate']:.0f}% complete)\n"
        report_content += "\n"
    
    if high_priority:
        report_content += f"**High priority tasks**: {len(high_priority)} urgent/critical tasks identified\n\n"
    
    # Save report
    reports_dir = Path("docs/todos/reports")
    reports_dir.mkdir(exist_ok=True)
    
    report_filename = f"weekly-report-{report_date.strftime('%Y-%m-%d')}.md"
    report_path = reports_dir / report_filename
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report_content)
    
    # Also update latest report
    latest_path = reports_dir / "latest-weekly-report.md"
    with open(latest_path, 'w', encoding='utf-8') as f:
        f.write(report_content)
    
    print(f"✅ Report generated: {report_path}")
    print(f"📊 Summary: {completed_tasks}/{total_tasks} tasks completed ({overall_completion:.1f}%)")
    
    return report_path

def main():
    """Main function."""
    try:
        report_path = generate_report()
        print(f"\n📋 Weekly report saved to: {report_path}")
        print("💡 Tip: Review the report to identify focus areas for this week!")
    except Exception as e:
        print(f"❌ Error generating report: {e}")

if __name__ == "__main__":
    main()