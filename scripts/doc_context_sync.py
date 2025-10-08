#!/usr/bin/env python3
"""
Documentation-to-Context Sync System
Maintains consistency between human documentation and AI context memory.
"""

import os
import json
import hashlib
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

class DocContextSync:
    """Synchronizes documentation with AI context memory."""
    
    def __init__(self):
        self.workspace_root = Path(__file__).parent.parent  # This should be fommes/
        self.docs_dir = self.workspace_root / "docs"
        self.context_dir = self.workspace_root / "docs" / "ai-context"
        self.context_dir.mkdir(parents=True, exist_ok=True)
        
        # Mapping of documentation to context files
        self.doc_mappings = {
            "frontend": {
                "source_docs": [
                    "docs/mapping/frontend/architecture-overview.md",
                    "docs/mapping/frontend/layout-system.md", 
                    "docs/mapping/frontend/styling-guidelines.md"
                ],
                "context_file": "docs/mapping/frontend/ai-context-memory.md",
                "analysis_needed": [
                    "frontend/components/",
                    "frontend/styles/", 
                    "frontend/tailwind.config.js"
                ]
            },
            "backend": {
                "source_docs": [
                    "docs/backend-architecture.md"  # To be created
                ],
                "context_file": "docs/backend/ai-context-memory.md",
                "analysis_needed": [
                    "src/main/",
                    "src/customuser/",
                    "src/requirements/"
                ]
            }
        }
    
    def generate_file_hash(self, file_path: Path) -> str:
        """Generate hash of file contents for change detection."""
        if not file_path.exists():
            return ""
        
        with open(file_path, 'rb') as f:
            return hashlib.md5(f.read()).hexdigest()
    
    def analyze_frontend_structure(self) -> Dict:
        """Analyze frontend structure and return context data."""
        frontend_dir = self.workspace_root / "frontend"
        if not frontend_dir.exists():
            return {"error": f"Frontend directory not found at {frontend_dir}"}
        
        analysis = {
            "timestamp": datetime.now().isoformat(),
            "structure": {},
            "components": {},
            "styling": {},
            "issues": []
        }
        
        # Component structure analysis
        components_dir = frontend_dir / "components"
        if components_dir.exists():
            for category_dir in components_dir.iterdir():
                if category_dir.is_dir():
                    components = []
                    for comp_file in category_dir.rglob("*.{js,jsx,tsx}"):
                        components.append(comp_file.name)
                    analysis["components"][category_dir.name] = components
        
        # Styling analysis
        styles_dir = frontend_dir / "styles"
        if styles_dir.exists():
            analysis["styling"]["files"] = [f.name for f in styles_dir.glob("*.css")]
        
        # Tailwind config analysis
        tailwind_config = frontend_dir / "tailwind.config.js"
        if tailwind_config.exists():
            analysis["styling"]["tailwind_config"] = "present"
            # Could parse actual config here
        
        return analysis
    
    def detect_documentation_changes(self, category: str) -> List[str]:
        """Detect which documentation files have changed."""
        if category not in self.doc_mappings:
            return []
        
        changed_files = []
        mapping = self.doc_mappings[category]
        
        # Check if tracking file exists
        tracking_file = self.context_dir / f"{category}_doc_hashes.json"
        
        if tracking_file.exists():
            with open(tracking_file, 'r') as f:
                stored_hashes = json.load(f)
        else:
            stored_hashes = {}
        
        # Check each source document
        current_hashes = {}
        for doc_path in mapping["source_docs"]:
            full_path = self.workspace_root / doc_path
            current_hash = self.generate_file_hash(full_path)
            current_hashes[doc_path] = current_hash
            
            if doc_path not in stored_hashes or stored_hashes[doc_path] != current_hash:
                changed_files.append(doc_path)
        
        # Update stored hashes
        with open(tracking_file, 'w') as f:
            json.dump(current_hashes, f, indent=2)
        
        return changed_files
    
    def sync_frontend_context(self) -> Dict:
        """Sync frontend documentation to context memory."""
        changed_docs = self.detect_documentation_changes("frontend")
        
        if not changed_docs:
            return {"status": "no_changes", "message": "Documentation unchanged"}
        
        # Perform fresh analysis
        analysis = self.analyze_frontend_structure()
        
        # Update context memory
        context_file = self.workspace_root / self.doc_mappings["frontend"]["context_file"]
        
        # Read current context
        if context_file.exists():
            with open(context_file, 'r', encoding='utf-8') as f:
                current_context = f.read()
        else:
            current_context = ""
        
        # Update analysis section
        analysis_section = f"""
## Latest Analysis Results

**Analysis Timestamp**: {analysis['timestamp']}
**Documentation Changes**: {', '.join(changed_docs)}

### Component Structure
```json
{json.dumps(analysis['components'], indent=2)}
```

### Styling Analysis  
```json
{json.dumps(analysis['styling'], indent=2)}
```

### Issues Detected
{chr(10).join(['- ' + issue for issue in analysis.get('issues', [])])}
"""
        
        # Append or update analysis section
        if "## Latest Analysis Results" in current_context:
            # Replace existing analysis
            parts = current_context.split("## Latest Analysis Results")
            updated_context = parts[0] + analysis_section
        else:
            # Append new analysis
            updated_context = current_context + analysis_section
        
        # Write updated context
        with open(context_file, 'w', encoding='utf-8') as f:
            f.write(updated_context)
        
        return {
            "status": "updated",
            "changed_docs": changed_docs,
            "analysis": analysis
        }
    
    def create_context_template(self, category: str) -> str:
        """Create a new context memory template."""
        template = f"""# {category.title()} Context Memory System

> **AI Living Memory**: Dynamic context for autonomous {category} task execution

## Project Detection Results

### Technology Stack
[TO BE ANALYZED]

### File Structure Analysis
```
[TO BE MAPPED]
```

## Current Issues & Context

### Known Issues
[TO BE IDENTIFIED]

## Implementation Strategy

### For {category.title()} Tasks
[TO BE DEFINED]

## Context Updates

### Documentation Source
[AUTO-UPDATED FROM DOCUMENTATION CHANGES]

### Next Analysis Needed
[TO BE DETERMINED]

---
**Last Analysis**: {datetime.now().isoformat()}
**Confidence Level**: 0% (needs initial analysis)
**Ready For**: Analysis required
**Blocked On**: Initial structure analysis
"""
        return template
    
    def sync_all_contexts(self) -> Dict:
        """Sync all category contexts."""
        results = {}
        
        for category in self.doc_mappings.keys():
            if category == "frontend":
                results[category] = self.sync_frontend_context()
            else:
                # For other categories, just check for changes
                changed_docs = self.detect_documentation_changes(category)
                results[category] = {
                    "status": "pending",
                    "changed_docs": changed_docs,
                    "message": f"Analysis needed for {category}"
                }
        
        return results

def main():
    """CLI interface for documentation-context sync."""
    import sys
    
    sync_system = DocContextSync()
    
    if len(sys.argv) < 2:
        print("Usage: python doc_context_sync.py [sync|analyze|status] [category]")
        print("\nCommands:")
        print("  sync [category]    - Sync documentation to context")
        print("  analyze [category] - Analyze project structure")  
        print("  status             - Show sync status")
        sys.exit(1)
    
    command = sys.argv[1].lower()
    category = sys.argv[2] if len(sys.argv) > 2 else None
    
    if command == "sync":
        if category:
            if category == "frontend":
                result = sync_system.sync_frontend_context()
            else:
                result = {"error": f"Sync not implemented for {category}"}
        else:
            result = sync_system.sync_all_contexts()
        
        print(f"📄 Sync Results:")
        print(json.dumps(result, indent=2))
    
    elif command == "analyze":
        if category == "frontend":
            result = sync_system.analyze_frontend_structure()
            print(f"🔍 Frontend Analysis:")
            print(json.dumps(result, indent=2))
        else:
            print(f"❌ Analysis not implemented for {category}")
    
    elif command == "status":
        for cat in sync_system.doc_mappings.keys():
            changed = sync_system.detect_documentation_changes(cat)
            if changed:
                print(f"📝 {cat}: {len(changed)} documentation files changed")
            else:
                print(f"✅ {cat}: Documentation up to date")
    
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()