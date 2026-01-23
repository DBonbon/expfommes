#!/usr/bin/env python3
"""
Todo Creation Script
Creates new todo files from templates with user input.
Usage: python create_todo.py [feature|campaign|bug|sprint|content]
"""

import os
import sys
import datetime
from pathlib import Path

def get_user_input(prompt, default=None):
    """Get user input with optional default value."""
    if default:
        response = input(f"{prompt} [{default}]: ").strip()
        return response if response else default
    else:
        return input(f"{prompt}: ").strip()

def create_feature_todo():
    """Create a new feature todo from template."""
    print("Creating new feature todo...")
    print("Please provide the following information:\n")
    
    feature_name = get_user_input("Feature name")
    owner = get_user_input("Owner/Team", "Development Team")
    priority = get_user_input("Priority (High/Medium/Low)", "Medium")
    effort = get_user_input("Estimated effort (Small/Medium/Large)", "Medium")
    
    # Load template
    template_path = Path("docs/todos/templates/feature-template.md")
    with open(template_path, 'r', encoding='utf-8') as f:
        template = f.read()
    
    # Replace placeholders
    content = template.replace("[Feature Name]", feature_name)
    content = content.replace("[Team/Person responsible]", owner)
    content = content.replace("[High/Medium/Low]", priority)
    content = content.replace("[Small/Medium/Large or specific timeframe]", effort)
    content = content.replace("[Date]", datetime.date.today().strftime("%Y-%m-%d"))
    
    # Create filename from feature name
    filename = feature_name.lower().replace(" ", "-").replace("/", "-") + ".md"
    filepath = Path(f"docs/todos/features/{filename}")
    
    # Create features directory if it doesn't exist
    filepath.parent.mkdir(parents=True, exist_ok=True)
    
    # Write file
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ Created feature todo: {filepath}")
    return filepath

def create_campaign_todo():
    """Create a new campaign todo from template."""
    print("Creating new campaign todo...")
    
    campaign_name = get_user_input("Campaign name")
    objective = get_user_input("Campaign objective")
    owner = get_user_input("Owner/Team", "Marketing Team")
    timeline = get_user_input("Timeline (e.g., Q4 2025)", "Q4 2025")
    
    # Load template
    template_path = Path("docs/todos/templates/campaign-template.md")
    with open(template_path, 'r', encoding='utf-8') as f:
        template = f.read()
    
    # Replace placeholders
    content = template.replace("[Campaign Name]", campaign_name)
    content = content.replace("[Clear goal statement - what do you want to achieve?]", objective)
    content = content.replace("[Team/Person responsible]", owner)
    content = content.replace("[Start date] - [End date]", timeline)
    
    # Create filename from campaign name
    filename = campaign_name.lower().replace(" ", "-").replace("/", "-") + ".md"
    filepath = Path(f"docs/todos/campaigns/{filename}")
    
    # Create file
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ Created campaign todo: {filepath}")
    return filepath

def create_bug_todo():
    """Create a new bug todo from template."""
    print("Creating new bug todo...")
    
    bug_description = get_user_input("Brief bug description")
    severity = get_user_input("Severity (Critical/High/Medium/Low)", "Medium")
    priority = get_user_input("Priority (Urgent/High/Medium/Low)", "Medium")
    reporter = get_user_input("Reporter", "User")
    
    # Load template
    template_path = Path("docs/todos/templates/bug-template.md")
    with open(template_path, 'r', encoding='utf-8') as f:
        template = f.read()
    
    # Replace placeholders
    content = template.replace("[Brief Description]", bug_description)
    content = content.replace("[Critical/High/Medium/Low]", severity)
    content = content.replace("[Urgent/High/Medium/Low]", priority)
    content = content.replace("[Who reported it]", reporter)
    content = content.replace("[Date]", datetime.date.today().strftime("%Y-%m-%d"))
    
    # Create filename from bug description
    filename = bug_description.lower().replace(" ", "-").replace("/", "-") + ".md"
    filepath = Path(f"docs/todos/bugs/{filename}")
    
    # Create bugs directory if it doesn't exist
    filepath.parent.mkdir(parents=True, exist_ok=True)
    
    # Write file
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ Created bug todo: {filepath}")
    return filepath

def create_content_todo():
    """Create a new content todo from template."""
    print("Creating new content todo...")
    print("Please provide the following information:\n")
    
    content_title = get_user_input("Content task title")
    content_type = get_user_input("Content type (pages/copy/images/organization)", "organization")
    priority = get_user_input("Priority (High/Medium/Low)", "Medium")
    owner = get_user_input("Owner/Team", "Content Team")
    
    # Create content specific template
    template_content = f"""# Content Task: {content_title}

## Overview
- **Type**: {content_type}
- **Priority**: {priority}
- **Owner**: {owner}
- **Created**: {datetime.date.today().strftime("%Y-%m-%d")}
- **Status**: Planning

## Objective
[Describe what this content task aims to accomplish]

## Current State
[Describe the current state of the content]

## Requirements
- [ ] [Requirement 1]
- [ ] [Requirement 2]
- [ ] [Requirement 3]

## Content Planning
- [ ] Audit existing content
- [ ] Define content structure and organization
- [ ] Create content outline or wireframes
- [ ] Plan content flow and navigation
- [ ] Identify content gaps and needs

## Content Creation/Organization
- [ ] [Specific content task 1]
- [ ] [Specific content task 2]
- [ ] [Specific content task 3]

## Review & Optimization
- [ ] Content review and editing
- [ ] SEO optimization
- [ ] Accessibility review
- [ ] Mobile optimization check
- [ ] User experience testing

## Success Criteria
- [Define what success looks like]
- [Measurable outcomes]

## Dependencies
- [List any dependencies or blockers]

## Notes
[Additional context, decisions, or considerations]

## Related Content
- [Links to related content tasks]
- [Associated campaigns or features]
"""
    
    # Create filename from content title
    filename = content_title.lower().replace(" ", "-").replace("/", "-") + ".md"
    filepath = Path(f"docs/todos/content/{filename}")
    
    # Create content directory if it doesn't exist
    filepath.parent.mkdir(parents=True, exist_ok=True)
    
    # Write file
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(template_content)
    
    print(f"✅ Created content todo: {filepath}")
    return filepath

def create_sprint_todo():
    """Create a new sprint todo from template."""
    print("Creating new sprint todo...")
    
    sprint_name = get_user_input("Sprint name/number")
    sprint_goal = get_user_input("Sprint goal")
    duration = get_user_input("Sprint duration", "2 weeks")
    team = get_user_input("Team members", "Development Team")
    
    start_date = datetime.date.today()
    end_date = start_date + datetime.timedelta(days=14)  # Default 2 weeks
    
    # Load template
    template_path = Path("docs/todos/templates/sprint-template.md")
    with open(template_path, 'r', encoding='utf-8') as f:
        template = f.read()
    
    # Replace placeholders
    content = template.replace("[Sprint Name/Number]", sprint_name)
    content = content.replace("[Date Range]", f"{start_date} - {end_date}")
    content = content.replace("[What is the main objective for this sprint?]", sprint_goal)
    content = content.replace("[2 weeks / 1 week / etc.]", duration)
    content = content.replace("[Team members involved]", team)
    content = content.replace("[Date]", start_date.strftime("%Y-%m-%d"))
    
    # Create filename from sprint name
    filename = f"sprint-{sprint_name.lower().replace(' ', '-')}.md"
    filepath = Path(f"docs/todos/sprints/{filename}")
    
    # Create sprints directory if it doesn't exist
    filepath.parent.mkdir(parents=True, exist_ok=True)
    
    # Write file
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ Created sprint todo: {filepath}")
    return filepath

def main():
    """Main function to handle command line arguments."""
    if len(sys.argv) != 2:
        print("Usage: python create_todo.py [feature|campaign|bug|sprint|content]")
        sys.exit(1)
    
    todo_type = sys.argv[1].lower()
    
    # Change to workspace directory
    script_dir = Path(__file__).parent
    workspace_dir = script_dir.parent
    os.chdir(workspace_dir)
    
    if todo_type == "feature":
        filepath = create_feature_todo()
    elif todo_type == "campaign":
        filepath = create_campaign_todo()
    elif todo_type == "bug":
        filepath = create_bug_todo()
    elif todo_type == "sprint":
        filepath = create_sprint_todo()
    elif todo_type == "content":
        filepath = create_content_todo()
    else:
        print(f"❌ Unknown todo type: {todo_type}")
        print("Available types: feature, campaign, bug, sprint, content")
        sys.exit(1)
    
    print(f"\n📝 Todo created successfully!")
    print(f"📁 File: {filepath}")
    print(f"💡 Tip: You can now edit this file to add more details.")

if __name__ == "__main__":
    main()