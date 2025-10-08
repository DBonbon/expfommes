#!/usr/bin/env python3
"""
Master Autonomous Todo System
Orchestrates the complete autonomous todo execution workflow.
"""

import os
import sys
import json
import time
import datetime
from pathlib import Path
from typing import Dict, List, Optional

# Import our subsystems
from autonomous_todo_executor import AutonomousExecutor, TodoStatus
from ai_todo_implementation import AIImplementationEngine
from testing_validation_system import ValidationOrchestrator

class MasterOrchestrator:
    """Master orchestrator for the autonomous todo system."""
    
    def __init__(self):
        self.executor = AutonomousExecutor()
        self.ai_engine = AIImplementationEngine()
        self.validator = ValidationOrchestrator()
        self.workspace_root = Path(__file__).parent.parent
        
        # Configuration
        self.config = {
            'max_parallel_todos': 3,
            'auto_commit': True,
            'auto_push': True,
            'require_manual_review': True,
            'polling_interval': 300,  # 5 minutes
        }
        
        self.config_file = self.workspace_root / ".autonomous-todo-config.json"
        self.load_config()
    
    def load_config(self):
        """Load configuration from file."""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    user_config = json.load(f)
                    self.config.update(user_config)
            except Exception as e:
                print(f"⚠️  Warning: Could not load config: {e}")
    
    def save_config(self):
        """Save configuration to file."""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2)
        except Exception as e:
            print(f"❌ Failed to save config: {e}")
    
    def run_autonomous_cycle(self) -> Dict:
        """Run one complete autonomous execution cycle."""
        print("🤖 Starting autonomous todo execution cycle...")
        
        cycle_results = {
            'timestamp': datetime.datetime.now().isoformat(),
            'synced_todos': 0,
            'executed_todos': 0,
            'implemented_todos': 0,
            'validated_todos': 0,
            'completed_todos': 0,
            'blocked_todos': 0,
            'errors': []
        }
        
        try:
            # Step 1: Sync todos from central file
            print("📥 Syncing todos from central file...")
            self.executor.sync_todos_from_central()
            cycle_results['synced_todos'] = len(self.executor.tracker.todos)
            
            # Step 2: Execute next pending todos
            print("🚀 Executing pending todos...")
            executed_count = 0
            max_todos = self.config['max_parallel_todos']
            
            for _ in range(max_todos):
                todo = self.executor.execute_next_todo()
                if todo:
                    executed_count += 1
                    if todo.status == TodoStatus.BLOCKED:
                        cycle_results['blocked_todos'] += 1
                else:
                    break
            
            cycle_results['executed_todos'] = executed_count
            
            # Step 3: AI implementation of ready todos
            print("🧠 Running AI implementations...")
            candidates = self.ai_engine.get_implementation_candidates()
            implemented_count = 0
            
            for todo in candidates:
                success = self.ai_engine.implement_todo(todo.id)
                if success:
                    implemented_count += 1
            
            cycle_results['implemented_todos'] = implemented_count
            
            # Step 4: Validation and testing
            print("🔍 Running validation and testing...")
            validation_results = self.validator.validate_all_testing_todos()
            
            validated_count = len(validation_results)
            completed_count = sum(1 for r in validation_results.values() if r['status'] == 'passed')
            
            cycle_results['validated_todos'] = validated_count
            cycle_results['completed_todos'] = completed_count
            
            print("✅ Autonomous cycle completed successfully!")
            
        except Exception as e:
            error_msg = f"Error in autonomous cycle: {e}"
            print(f"❌ {error_msg}")
            cycle_results['errors'].append(error_msg)
        
        # Save cycle results
        self._save_cycle_results(cycle_results)
        
        return cycle_results
    
    def run_continuous_mode(self):
        """Run in continuous mode, executing cycles at regular intervals."""
        print("🔄 Starting continuous autonomous mode...")
        print(f"   Polling interval: {self.config['polling_interval']} seconds")
        print("   Press Ctrl+C to stop")
        
        cycle_count = 0
        
        try:
            while True:
                cycle_count += 1
                print(f"\n{'='*60}")
                print(f"🔄 Cycle {cycle_count} - {datetime.datetime.now().isoformat()}")
                print(f"{'='*60}")
                
                results = self.run_autonomous_cycle()
                
                # Print summary
                print(f"\n📊 Cycle {cycle_count} Summary:")
                print(f"   📥 Synced: {results['synced_todos']} todos")
                print(f"   🚀 Executed: {results['executed_todos']} todos")
                print(f"   🧠 Implemented: {results['implemented_todos']} todos")
                print(f"   🔍 Validated: {results['validated_todos']} todos")
                print(f"   ✅ Completed: {results['completed_todos']} todos")
                print(f"   ❌ Blocked: {results['blocked_todos']} todos")
                
                if results['errors']:
                    print(f"   ⚠️  Errors: {len(results['errors'])}")
                
                # Wait for next cycle
                print(f"\n⏳ Waiting {self.config['polling_interval']} seconds for next cycle...")
                time.sleep(self.config['polling_interval'])
                
        except KeyboardInterrupt:
            print(f"\n🛑 Continuous mode stopped by user after {cycle_count} cycles")
        except Exception as e:
            print(f"\n❌ Continuous mode error: {e}")
    
    def _save_cycle_results(self, results: Dict):
        """Save cycle results to file."""
        results_dir = self.workspace_root / "docs" / "todos" / "cycle_results"
        results_dir.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        results_file = results_dir / f"cycle_{timestamp}.json"
        
        try:
            with open(results_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"⚠️  Warning: Could not save cycle results: {e}")
    
    def status_dashboard(self):
        """Display a comprehensive status dashboard."""
        print("\n" + "="*80)
        print("🤖 AUTONOMOUS TODO SYSTEM - STATUS DASHBOARD")
        print("="*80)
        
        # Overall system status
        todos = self.executor.tracker.todos
        
        status_counts = {}
        for todo in todos.values():
            status_counts[todo.status] = status_counts.get(todo.status, 0) + 1
        
        print(f"\n📊 Overall Statistics:")
        print(f"   Total todos: {len(todos)}")
        for status, count in status_counts.items():
            emoji = {
                TodoStatus.PENDING: "⏳",
                TodoStatus.IN_PROGRESS: "🔄",
                TodoStatus.TESTING: "🧪",
                TodoStatus.REVIEW: "👀",
                TodoStatus.COMPLETED: "✅",
                TodoStatus.BLOCKED: "❌"
            }.get(status, "❓")
            print(f"   {emoji} {status.value}: {count}")
        
        # Active work
        print(f"\n🔄 Currently In Progress:")
        in_progress = [t for t in todos.values() if t.status == TodoStatus.IN_PROGRESS]
        if in_progress:
            for todo in in_progress:
                print(f"   - {todo.title[:60]}...")
                print(f"     Branch: {todo.branch_name}")
                print(f"     Category: {todo.category}")
        else:
            print("   No todos currently in progress")
        
        # Testing queue
        print(f"\n🧪 Testing Queue:")
        testing = [t for t in todos.values() if t.status == TodoStatus.TESTING]
        if testing:
            for todo in testing:
                print(f"   - {todo.title[:60]}...")
        else:
            print("   No todos in testing")
        
        # Review queue
        print(f"\n👀 Human Review Required:")
        review = [t for t in todos.values() if t.status == TodoStatus.REVIEW]
        if review:
            for todo in review:
                print(f"   - {todo.title[:60]}...")
        else:
            print("   No todos awaiting review")
        
        # Blocked items
        print(f"\n❌ Blocked Items:")
        blocked = [t for t in todos.values() if t.status == TodoStatus.BLOCKED]
        if blocked:
            for todo in blocked:
                print(f"   - {todo.title[:60]}...")
                if todo.ai_notes:
                    latest_note = todo.ai_notes[-1]
                    print(f"     Reason: {latest_note.split(': ', 1)[-1]}")
        else:
            print("   No blocked todos")
        
        # Recent completions
        print(f"\n✅ Recently Completed:")
        completed = [t for t in todos.values() if t.status == TodoStatus.COMPLETED]
        recent_completed = sorted(completed, key=lambda x: x.completed_date or "", reverse=True)[:5]
        
        if recent_completed:
            for todo in recent_completed:
                print(f"   - {todo.title[:60]}...")
                if todo.completed_date:
                    print(f"     Completed: {todo.completed_date}")
        else:
            print("   No completed todos")
        
        # System health
        print(f"\n🏥 System Health:")
        config_status = "✅ Loaded" if self.config_file.exists() else "⚠️  Default"
        print(f"   Configuration: {config_status}")
        print(f"   Max parallel todos: {self.config['max_parallel_todos']}")
        print(f"   Auto commit: {self.config['auto_commit']}")
        print(f"   Auto push: {self.config['auto_push']}")
        print(f"   Manual review: {self.config['require_manual_review']}")
    
    def configure_system(self):
        """Interactive configuration setup."""
        print("⚙️  Autonomous Todo System Configuration")
        print("=" * 40)
        
        print(f"\nCurrent configuration:")
        for key, value in self.config.items():
            print(f"   {key}: {value}")
        
        print(f"\nWould you like to modify any settings? (y/n): ", end="")
        if input().lower() != 'y':
            return
        
        # Interactive configuration
        try:
            max_parallel = input(f"Max parallel todos [{self.config['max_parallel_todos']}]: ").strip()
            if max_parallel:
                self.config['max_parallel_todos'] = int(max_parallel)
            
            auto_commit = input(f"Auto commit changes (true/false) [{self.config['auto_commit']}]: ").strip()
            if auto_commit:
                self.config['auto_commit'] = auto_commit.lower() == 'true'
            
            auto_push = input(f"Auto push branches (true/false) [{self.config['auto_push']}]: ").strip()
            if auto_push:
                self.config['auto_push'] = auto_push.lower() == 'true'
            
            manual_review = input(f"Require manual review (true/false) [{self.config['require_manual_review']}]: ").strip()
            if manual_review:
                self.config['require_manual_review'] = manual_review.lower() == 'true'
            
            polling_interval = input(f"Polling interval (seconds) [{self.config['polling_interval']}]: ").strip()
            if polling_interval:
                self.config['polling_interval'] = int(polling_interval)
            
            self.save_config()
            print("✅ Configuration saved!")
            
        except ValueError as e:
            print(f"❌ Invalid input: {e}")
        except Exception as e:
            print(f"❌ Configuration error: {e}")

def main():
    """Main CLI interface."""
    if len(sys.argv) < 2:
        print("Usage: python master_orchestrator.py [run|continuous|status|config]")
        print("\nCommands:")
        print("  run        - Execute one autonomous cycle")
        print("  continuous - Run in continuous mode")
        print("  status     - Show system status dashboard")
        print("  config     - Configure system settings")
        sys.exit(1)
    
    orchestrator = MasterOrchestrator()
    command = sys.argv[1].lower()
    
    if command == "run":
        results = orchestrator.run_autonomous_cycle()
        print(f"\n📊 Cycle Results:")
        print(f"   Executed: {results['executed_todos']} todos")
        print(f"   Implemented: {results['implemented_todos']} todos")
        print(f"   Completed: {results['completed_todos']} todos")
        if results['errors']:
            print(f"   Errors: {len(results['errors'])}")
    
    elif command == "continuous":
        orchestrator.run_continuous_mode()
    
    elif command == "status":
        orchestrator.status_dashboard()
    
    elif command == "config":
        orchestrator.configure_system()
    
    else:
        print(f"Unknown command: {command}")
        print("Available commands: run, continuous, status, config")

if __name__ == "__main__":
    main()