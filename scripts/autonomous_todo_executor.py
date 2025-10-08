#!/usr/bin/env python3
"""
Autonomous Todo Executor
Enables AI-driven execution of todo items with proper git flow management.
"""

import os
import sys
import json
import datetime
import subprocess
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict
from enum import Enum

class TodoStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    BLOCKED = "blocked"
    TESTING = "testing"
    REVIEW = "review"

class TodoPriority(Enum):
    URGENT = "urgent"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

@dataclass
class TodoTask:
    id: str
    title: str
    description: str
    category: str  # backend, frontend, content, etc.
    tags: List[str]
    priority: TodoPriority
    status: TodoStatus
    branch_name: str
    estimated_effort: str  # easy, medium, hard
    created_date: str
    started_date: Optional[str] = None
    completed_date: Optional[str] = None
    blocked_reason: Optional[str] = None
    commit_hash: Optional[str] = None
    test_results: Optional[Dict] = None
    ai_notes: List[str] = None

    def __post_init__(self):
        if self.ai_notes is None:
            self.ai_notes = []

class GitFlowManager:
    """Manages git operations for autonomous todo execution."""
    
    def __init__(self, base_branch: str = "develop"):
        self.base_branch = base_branch
        self.workspace_root = Path(__file__).parent.parent
    
    def create_feature_branch(self, todo: TodoTask) -> bool:
        """Create a new feature branch for the todo."""
        try:
            # Ensure we're on the base branch and it's up to date
            subprocess.run(["git", "checkout", self.base_branch], check=True, cwd=self.workspace_root)
            subprocess.run(["git", "pull", "origin", self.base_branch], check=True, cwd=self.workspace_root)
            
            # Create and checkout the feature branch
            subprocess.run(["git", "checkout", "-b", todo.branch_name], check=True, cwd=self.workspace_root)
            
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to create branch {todo.branch_name}: {e}")
            return False
    
    def commit_changes(self, todo: TodoTask, message: str) -> Optional[str]:
        """Commit current changes with a structured message."""
        try:
            # Add all changes
            subprocess.run(["git", "add", "."], check=True, cwd=self.workspace_root)
            
            # Create structured commit message
            full_message = f"feat({todo.category}): {message}\n\nTodo-ID: {todo.id}\nStatus: {todo.status.value}"
            
            # Commit
            result = subprocess.run(
                ["git", "commit", "-m", full_message], 
                check=True, 
                cwd=self.workspace_root,
                capture_output=True,
                text=True
            )
            
            # Get commit hash
            hash_result = subprocess.run(
                ["git", "rev-parse", "HEAD"], 
                check=True, 
                cwd=self.workspace_root,
                capture_output=True,
                text=True
            )
            
            return hash_result.stdout.strip()
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to commit changes: {e}")
            return None
    
    def push_branch(self, branch_name: str) -> bool:
        """Push the feature branch to remote."""
        try:
            subprocess.run(
                ["git", "push", "-u", "origin", branch_name], 
                check=True, 
                cwd=self.workspace_root
            )
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to push branch {branch_name}: {e}")
            return False

class TodoTracker:
    """Tracks todo progress and manages state persistence."""
    
    def __init__(self):
        self.workspace_root = Path(__file__).parent.parent
        self.tracking_file = self.workspace_root / "docs" / "todos" / "autonomous_tracking.json"
        self.tracking_file.parent.mkdir(parents=True, exist_ok=True)
        self.todos: Dict[str, TodoTask] = self.load_todos()
    
    def load_todos(self) -> Dict[str, TodoTask]:
        """Load todos from tracking file."""
        if not self.tracking_file.exists():
            return {}
        
        try:
            with open(self.tracking_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                todos = {}
                for todo_id, todo_data in data.items():
                    # Convert string values back to enums
                    todo_data['priority'] = TodoPriority(todo_data['priority'])
                    todo_data['status'] = TodoStatus(todo_data['status'])
                    todos[todo_id] = TodoTask(**todo_data)
                return todos
        except Exception as e:
            print(f"⚠️  Warning: Could not load tracking file: {e}")
            return {}
    
    def save_todos(self):
        """Save todos to tracking file."""
        try:
            data = {}
            for todo_id, todo in self.todos.items():
                todo_dict = asdict(todo)
                # Convert enums to strings for JSON serialization
                todo_dict['priority'] = todo.priority.value
                todo_dict['status'] = todo.status.value
                data[todo_id] = todo_dict
                
            with open(self.tracking_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"❌ Failed to save tracking file: {e}")
    
    def add_todo(self, todo: TodoTask):
        """Add a new todo to tracking."""
        self.todos[todo.id] = todo
        self.save_todos()
    
    def update_todo_status(self, todo_id: str, status: TodoStatus, notes: str = None):
        """Update todo status and add notes."""
        if todo_id in self.todos:
            self.todos[todo_id].status = status
            if status == TodoStatus.IN_PROGRESS and not self.todos[todo_id].started_date:
                self.todos[todo_id].started_date = datetime.datetime.now().isoformat()
            elif status == TodoStatus.COMPLETED:
                self.todos[todo_id].completed_date = datetime.datetime.now().isoformat()
            
            if notes:
                self.todos[todo_id].ai_notes.append(f"{datetime.datetime.now().isoformat()}: {notes}")
            
            self.save_todos()
    
    def get_pending_todos(self) -> List[TodoTask]:
        """Get all pending todos ordered by priority."""
        pending = [todo for todo in self.todos.values() if todo.status == TodoStatus.PENDING]
        
        # Sort by priority
        priority_order = {TodoPriority.URGENT: 0, TodoPriority.HIGH: 1, TodoPriority.MEDIUM: 2, TodoPriority.LOW: 3}
        return sorted(pending, key=lambda t: priority_order.get(t.priority, 4))

class AutonomousExecutor:
    """Main class for autonomous todo execution."""
    
    def __init__(self):
        self.tracker = TodoTracker()
        self.git_manager = GitFlowManager()
        self.workspace_root = Path(__file__).parent.parent
    
    def parse_central_todo(self) -> List[TodoTask]:
        """Parse the central todo file and create TodoTask objects."""
        central_todo_path = self.workspace_root / "todo" / "central_todo.md"
        
        if not central_todo_path.exists():
            print(f"❌ Central todo file not found: {central_todo_path}")
            return []
        
        with open(central_todo_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        todos = []
        lines = content.split('\n')
        
        for i, line in enumerate(lines):
            # Look for uncompleted todo items
            if line.strip().startswith('- [ ]'):
                todo = self._parse_todo_line(line, i)
                if todo:
                    todos.append(todo)
        
        return todos
    
    def _parse_todo_line(self, line: str, line_number: int) -> Optional[TodoTask]:
        """Parse a single todo line into a TodoTask object."""
        # Extract tags (things in curly braces)
        tags = re.findall(r'\{([^}]+)\}', line)
        
        # Remove tags from line to get clean description
        clean_line = re.sub(r'\{[^}]+\}', '', line).replace('- [ ]', '').strip()
        clean_line = re.sub(r'\s+', ' ', clean_line)  # Normalize whitespace
        
        if not clean_line:
            return None
        
        # Determine category from tags
        category = "general"
        if any(tag in tags for tag in ['backend', 'frontend', 'mobile', 'content', 'marketing', 'infrastructure']):
            category = next(tag for tag in tags if tag in ['backend', 'frontend', 'mobile', 'content', 'marketing', 'infrastructure'])
        
        # Determine priority from tags
        priority = TodoPriority.MEDIUM
        if 'urgent' in tags:
            priority = TodoPriority.URGENT
        elif 'high' in tags:
            priority = TodoPriority.HIGH
        elif 'low' in tags:
            priority = TodoPriority.LOW
        
        # Determine effort from tags
        effort = "medium"
        if 'easy' in tags:
            effort = "easy"
        elif any(tag in tags for tag in ['hard', 'complex']):
            effort = "hard"
        
        # Create unique ID and branch name
        todo_id = f"todo-{line_number}-{hash(clean_line) % 10000:04d}"
        branch_name = f"feature/{category}/{todo_id}"
        
        return TodoTask(
            id=todo_id,
            title=clean_line[:80] + "..." if len(clean_line) > 80 else clean_line,
            description=clean_line,
            category=category,
            tags=tags,
            priority=priority,
            status=TodoStatus.PENDING,
            branch_name=branch_name,
            estimated_effort=effort,
            created_date=datetime.datetime.now().isoformat()
        )
    
    def execute_next_todo(self) -> Optional[TodoTask]:
        """Execute the next pending todo item."""
        pending_todos = self.tracker.get_pending_todos()
        
        if not pending_todos:
            print("✅ No pending todos found!")
            return None
        
        # Get the highest priority todo
        todo = pending_todos[0]
        
        print(f"🚀 Starting execution of: {todo.title}")
        print(f"   Category: {todo.category}")
        print(f"   Priority: {todo.priority.value}")
        print(f"   Effort: {todo.estimated_effort}")
        
        # Update status to in progress
        self.tracker.update_todo_status(todo.id, TodoStatus.IN_PROGRESS, "Started autonomous execution")
        
        # Create feature branch
        if not self.git_manager.create_feature_branch(todo):
            self.tracker.update_todo_status(todo.id, TodoStatus.BLOCKED, "Failed to create feature branch")
            return todo
        
        print(f"✅ Created feature branch: {todo.branch_name}")
        
        # This is where the AI would do the actual work
        # For now, we'll create a placeholder implementation
        success = self._execute_todo_work(todo)
        
        if success:
            # Commit changes
            commit_hash = self.git_manager.commit_changes(todo, f"Implement {todo.title}")
            if commit_hash:
                todo.commit_hash = commit_hash
                self.tracker.update_todo_status(todo.id, TodoStatus.TESTING, f"Completed implementation, commit: {commit_hash}")
                
                # Push branch
                if self.git_manager.push_branch(todo.branch_name):
                    print(f"✅ Pushed branch: {todo.branch_name}")
                else:
                    print(f"⚠️  Warning: Failed to push branch")
            else:
                self.tracker.update_todo_status(todo.id, TodoStatus.BLOCKED, "Failed to commit changes")
        else:
            self.tracker.update_todo_status(todo.id, TodoStatus.BLOCKED, "Implementation failed or requires manual intervention")
        
        return todo
    
    def _execute_todo_work(self, todo: TodoTask) -> bool:
        """Execute the actual work for a todo. This is where AI implementation happens."""
        print(f"🔧 Executing work for: {todo.description}")
        
        # Create a work log file for this todo
        work_log_path = self.workspace_root / "docs" / "todos" / "work_logs" / f"{todo.id}.md"
        work_log_path.parent.mkdir(parents=True, exist_ok=True)
        
        work_log_content = f"""# Work Log: {todo.title}

**Todo ID**: {todo.id}
**Category**: {todo.category}
**Started**: {datetime.datetime.now().isoformat()}
**Branch**: {todo.branch_name}

## Description
{todo.description}

## Implementation Plan
{self._generate_implementation_plan(todo)}

## AI Implementation Notes
- This is a placeholder for actual AI implementation
- The AI would analyze the todo requirements
- Create necessary files and code changes
- Run tests and validate the implementation

## Status
🔄 **Ready for AI Implementation**

## Next Steps
1. AI analyzes the specific requirements
2. AI implements the necessary changes
3. AI runs tests and validates functionality
4. AI commits changes with detailed message
5. Human reviews and approves the implementation

## Files Modified
(Will be populated during implementation)

## Test Results
(Will be populated after testing)
"""
        
        with open(work_log_path, 'w', encoding='utf-8') as f:
            f.write(work_log_content)
        
        # For now, we'll return True to indicate "ready for implementation"
        # In a real implementation, this is where the AI would:
        # 1. Analyze the todo requirements
        # 2. Create/modify files
        # 3. Run tests
        # 4. Validate the implementation
        
        return True
    
    def _generate_implementation_plan(self, todo: TodoTask) -> str:
        """Generate an implementation plan based on the todo details."""
        category_plans = {
            "backend": [
                "1. Analyze existing backend structure",
                "2. Identify required models/views/serializers",
                "3. Implement backend changes",
                "4. Update URLs and routing",
                "5. Run backend tests",
                "6. Update API documentation"
            ],
            "frontend": [
                "1. Analyze existing frontend structure",
                "2. Identify required components/containers",
                "3. Implement frontend changes",
                "4. Update routing and navigation",
                "5. Apply responsive styling",
                "6. Test on multiple devices/browsers"
            ],
            "mobile": [
                "1. Test current mobile responsiveness",
                "2. Identify layout issues",
                "3. Implement responsive fixes",
                "4. Test across device sizes",
                "5. Validate touch interactions",
                "6. Verify performance on mobile"
            ],
            "content": [
                "1. Audit existing content",
                "2. Plan content structure",
                "3. Create/organize content",
                "4. Optimize for SEO",
                "5. Review for accessibility",
                "6. Test content display"
            ]
        }
        
        plan = category_plans.get(todo.category, [
            "1. Analyze requirements",
            "2. Plan implementation approach",
            "3. Implement changes",
            "4. Test functionality",
            "5. Validate results",
            "6. Document changes"
        ])
        
        return "\n".join(plan)
    
    def sync_todos_from_central(self):
        """Sync todos from central todo file to tracking system."""
        parsed_todos = self.parse_central_todo()
        
        for todo in parsed_todos:
            if todo.id not in self.tracker.todos:
                self.tracker.add_todo(todo)
                print(f"➕ Added new todo: {todo.title}")
        
        print(f"✅ Synced {len(parsed_todos)} todos from central file")
    
    def status_report(self):
        """Generate a status report of all todos."""
        print("\n" + "="*80)
        print("AUTONOMOUS TODO EXECUTION STATUS REPORT")
        print("="*80)
        
        status_counts = {}
        for todo in self.tracker.todos.values():
            status_counts[todo.status] = status_counts.get(todo.status, 0) + 1
        
        print(f"\n📊 Summary:")
        for status, count in status_counts.items():
            print(f"   {status.value}: {count}")
        
        print(f"\n🔄 In Progress:")
        in_progress = [t for t in self.tracker.todos.values() if t.status == TodoStatus.IN_PROGRESS]
        for todo in in_progress:
            print(f"   - {todo.title} (Branch: {todo.branch_name})")
        
        print(f"\n⚠️  Blocked:")
        blocked = [t for t in self.tracker.todos.values() if t.status == TodoStatus.BLOCKED]
        for todo in blocked:
            print(f"   - {todo.title}")
            if todo.blocked_reason:
                print(f"     Reason: {todo.blocked_reason}")
        
        print(f"\n🧪 Testing:")
        testing = [t for t in self.tracker.todos.values() if t.status == TodoStatus.TESTING]
        for todo in testing:
            print(f"   - {todo.title} (Branch: {todo.branch_name})")

def main():
    """Main CLI interface."""
    if len(sys.argv) < 2:
        print("Usage: python autonomous_todo_executor.py [sync|execute|status|report]")
        sys.exit(1)
    
    executor = AutonomousExecutor()
    command = sys.argv[1].lower()
    
    if command == "sync":
        executor.sync_todos_from_central()
    elif command == "execute":
        todo = executor.execute_next_todo()
        if todo:
            print(f"\n✅ Executed todo: {todo.title}")
            print(f"   Status: {todo.status.value}")
            print(f"   Branch: {todo.branch_name}")
    elif command == "status" or command == "report":
        executor.status_report()
    else:
        print(f"Unknown command: {command}")
        print("Available commands: sync, execute, status, report")

if __name__ == "__main__":
    main()