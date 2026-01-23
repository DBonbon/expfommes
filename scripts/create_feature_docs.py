#!/usr/bin/env python3
"""
Feature Design Document Generator
Creates feature design docs and work logs with proper linking.
Usage: python create_feature_docs.py [feature-name]
"""

import os
import sys
import datetime
from pathlib import Path

def create_feature_docs(feature_name):
    """Create feature design doc and work log from templates."""
    
    # Clean up feature name for filename
    filename_base = feature_name.lower().replace(" ", "-").replace("/", "-")
    
    # Paths
    design_doc_path = Path(f"docs/features/{filename_base}-design.md")
    work_log_path = Path(f"docs/features/{filename_base}-worklog.md")
    
    # Load templates
    design_template_path = Path("docs/features/templates/feature-design-template.md")
    worklog_template_path = Path("docs/features/templates/work-log-template.md")
    
    # Read templates
    with open(design_template_path, 'r', encoding='utf-8') as f:
        design_template = f.read()
    
    with open(worklog_template_path, 'r', encoding='utf-8') as f:
        worklog_template = f.read()
    
    # Replace placeholders in design doc
    design_content = design_template.replace("[Feature Name]", feature_name)
    design_content = design_content.replace("[Date]", datetime.date.today().strftime("%Y-%m-%d"))
    design_content = design_content.replace("[link-to-worklog.md]", f"{filename_base}-worklog.md")
    
    # Replace placeholders in work log
    worklog_content = worklog_template.replace("[Feature Name]", feature_name)
    worklog_content = worklog_content.replace("[link-to-design-doc.md]", f"{filename_base}-design.md")
    worklog_content = worklog_content.replace("[Date]", datetime.date.today().strftime("%Y-%m-%d"))
    
    # Write files
    with open(design_doc_path, 'w', encoding='utf-8') as f:
        f.write(design_content)
    
    with open(work_log_path, 'w', encoding='utf-8') as f:
        f.write(worklog_content)
    
    print(f"✅ Created feature documentation:")
    print(f"📋 Design doc: {design_doc_path}")
    print(f"📝 Work log: {work_log_path}")
    
    # Suggest todo format
    print(f"\n💡 Suggested todo item format:")
    print(f"- [ ] {{domain}} {{type}} {feature_name}")
    print(f"  - [Brief description]")
    print(f"  - Design: {design_doc_path}")
    print(f"  - Progress: {work_log_path}")
    
    return design_doc_path, work_log_path

def main():
    """Main function."""
    if len(sys.argv) != 2:
        print("Usage: python create_feature_docs.py [feature-name]")
        print("Example: python create_feature_docs.py 'User Registration Onboarding'")
        sys.exit(1)
    
    feature_name = sys.argv[1]
    
    # Change to workspace directory
    script_dir = Path(__file__).parent
    workspace_dir = script_dir.parent
    os.chdir(workspace_dir)
    
    # Check if templates exist
    design_template = Path("docs/features/templates/feature-design-template.md")
    if not design_template.exists():
        print(f"❌ Template not found: {design_template}")
        sys.exit(1)
    
    # Create documents
    design_doc, work_log = create_feature_docs(feature_name)
    
    print(f"\n🚀 Ready to start working on: {feature_name}")
    print(f"📖 Next steps:")
    print(f"   1. Fill out the design doc: {design_doc}")
    print(f"   2. Add the todo item to your current sprint")
    print(f"   3. Start logging work in: {work_log}")

if __name__ == "__main__":
    main()