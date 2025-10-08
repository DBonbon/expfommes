#!/usr/bin/env python3
"""
Automated Testing and Validation System for AI Todo Implementation
Provides hooks for testing, validation, and human review points.
"""

import os
import sys
import json
import subprocess
import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum

from autonomous_todo_executor import TodoTask, TodoStatus, TodoTracker

class TestStatus(Enum):
    PENDING = "pending"
    RUNNING = "running"
    PASSED = "passed"
    FAILED = "failed"
    SKIPPED = "skipped"

class ValidationLevel(Enum):
    BASIC = "basic"      # Simple checks (syntax, linting)
    FUNCTIONAL = "functional"  # Feature works as expected
    INTEGRATION = "integration"  # Works with other components
    MANUAL = "manual"    # Requires human review

@dataclass
class TestResult:
    test_name: str
    status: TestStatus
    message: str
    timestamp: str
    details: Optional[Dict] = None

class AutomatedTestingSystem:
    """Handles automated testing for todo implementations."""
    
    def __init__(self):
        self.workspace_root = Path(__file__).parent.parent
        self.tracker = TodoTracker()
        
        # Test configurations by category
        self.test_configs = {
            'backend': {
                'commands': [
                    'python manage.py check',
                    'python manage.py makemigrations --dry-run --check',
                    'flake8 --max-line-length=100 --exclude=migrations',
                ],
                'validation_level': ValidationLevel.FUNCTIONAL
            },
            'frontend': {
                'commands': [
                    'npm run lint',
                    'npm run build',
                ],
                'validation_level': ValidationLevel.FUNCTIONAL
            },
            'mobile': {
                'commands': [
                    'npm run build',
                ],
                'validation_level': ValidationLevel.MANUAL  # Requires device testing
            },
            'content': {
                'commands': [],
                'validation_level': ValidationLevel.BASIC
            }
        }
    
    def run_tests_for_todo(self, todo_id: str) -> List[TestResult]:
        """Run all appropriate tests for a todo."""
        if todo_id not in self.tracker.todos:
            return [TestResult(
                test_name="todo_lookup",
                status=TestStatus.FAILED,
                message=f"Todo {todo_id} not found",
                timestamp=datetime.datetime.now().isoformat()
            )]
        
        todo = self.tracker.todos[todo_id]
        results = []
        
        print(f"🧪 Running tests for: {todo.title}")
        
        # Basic file validation
        results.extend(self._run_basic_validation(todo))
        
        # Category-specific tests
        category_config = self.test_configs.get(todo.category, {})
        commands = category_config.get('commands', [])
        
        for command in commands:
            result = self._run_command_test(command, todo)
            results.append(result)
        
        # Validation level check
        validation_level = category_config.get('validation_level', ValidationLevel.BASIC)
        if validation_level == ValidationLevel.MANUAL:
            results.append(TestResult(
                test_name="manual_validation_required",
                status=TestStatus.PENDING,
                message="This todo requires manual validation",
                timestamp=datetime.datetime.now().isoformat(),
                details={'validation_level': validation_level.value}
            ))
        
        # Save test results
        self._save_test_results(todo_id, results)
        
        return results
    
    def _run_basic_validation(self, todo: TodoTask) -> List[TestResult]:
        """Run basic validation checks."""
        results = []
        
        # Check if branch exists
        try:
            result = subprocess.run(
                ['git', 'show-ref', '--verify', f'refs/heads/{todo.branch_name}'],
                cwd=self.workspace_root,
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                results.append(TestResult(
                    test_name="branch_exists",
                    status=TestStatus.PASSED,
                    message=f"Branch {todo.branch_name} exists",
                    timestamp=datetime.datetime.now().isoformat()
                ))
            else:
                results.append(TestResult(
                    test_name="branch_exists",
                    status=TestStatus.FAILED,
                    message=f"Branch {todo.branch_name} does not exist",
                    timestamp=datetime.datetime.now().isoformat()
                ))
        except Exception as e:
            results.append(TestResult(
                test_name="branch_check",
                status=TestStatus.FAILED,
                message=f"Error checking branch: {e}",
                timestamp=datetime.datetime.now().isoformat()
            ))
        
        # Check for uncommitted changes
        try:
            result = subprocess.run(
                ['git', 'status', '--porcelain'],
                cwd=self.workspace_root,
                capture_output=True,
                text=True
            )
            
            if result.stdout.strip():
                results.append(TestResult(
                    test_name="uncommitted_changes",
                    status=TestStatus.FAILED,
                    message="There are uncommitted changes",
                    timestamp=datetime.datetime.now().isoformat(),
                    details={'changes': result.stdout.strip()}
                ))
            else:
                results.append(TestResult(
                    test_name="clean_working_tree",
                    status=TestStatus.PASSED,
                    message="Working tree is clean",
                    timestamp=datetime.datetime.now().isoformat()
                ))
        except Exception as e:
            results.append(TestResult(
                test_name="git_status_check",
                status=TestStatus.FAILED,
                message=f"Error checking git status: {e}",
                timestamp=datetime.datetime.now().isoformat()
            ))
        
        return results
    
    def _run_command_test(self, command: str, todo: TodoTask) -> TestResult:
        """Run a specific command test."""
        print(f"   Running: {command}")
        
        try:
            result = subprocess.run(
                command.split(),
                cwd=self.workspace_root,
                capture_output=True,
                text=True,
                timeout=300  # 5 minute timeout
            )
            
            if result.returncode == 0:
                return TestResult(
                    test_name=f"command_{command.replace(' ', '_')}",
                    status=TestStatus.PASSED,
                    message=f"Command succeeded: {command}",
                    timestamp=datetime.datetime.now().isoformat(),
                    details={
                        'stdout': result.stdout[:1000] if result.stdout else None,
                        'stderr': result.stderr[:1000] if result.stderr else None
                    }
                )
            else:
                return TestResult(
                    test_name=f"command_{command.replace(' ', '_')}",
                    status=TestStatus.FAILED,
                    message=f"Command failed: {command}",
                    timestamp=datetime.datetime.now().isoformat(),
                    details={
                        'returncode': result.returncode,
                        'stdout': result.stdout[:1000] if result.stdout else None,
                        'stderr': result.stderr[:1000] if result.stderr else None
                    }
                )
        
        except subprocess.TimeoutExpired:
            return TestResult(
                test_name=f"command_{command.replace(' ', '_')}",
                status=TestStatus.FAILED,
                message=f"Command timed out: {command}",
                timestamp=datetime.datetime.now().isoformat()
            )
        except Exception as e:
            return TestResult(
                test_name=f"command_{command.replace(' ', '_')}",
                status=TestStatus.FAILED,
                message=f"Command error: {e}",
                timestamp=datetime.datetime.now().isoformat()
            )
    
    def _save_test_results(self, todo_id: str, results: List[TestResult]):
        """Save test results to file."""
        results_dir = self.workspace_root / "docs" / "todos" / "test_results"
        results_dir.mkdir(parents=True, exist_ok=True)
        
        results_file = results_dir / f"{todo_id}_results.json"
        
        results_data = {
            'todo_id': todo_id,
            'timestamp': datetime.datetime.now().isoformat(),
            'results': [
                {
                    'test_name': r.test_name,
                    'status': r.status.value,
                    'message': r.message,
                    'timestamp': r.timestamp,
                    'details': r.details
                }
                for r in results
            ]
        }
        
        with open(results_file, 'w', encoding='utf-8') as f:
            json.dump(results_data, f, indent=2, ensure_ascii=False)
    
    def get_test_summary(self, todo_id: str) -> Dict:
        """Get a summary of test results for a todo."""
        results_file = self.workspace_root / "docs" / "todos" / "test_results" / f"{todo_id}_results.json"
        
        if not results_file.exists():
            return {'status': 'no_tests', 'message': 'No test results found'}
        
        try:
            with open(results_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            results = data.get('results', [])
            passed = sum(1 for r in results if r['status'] == 'passed')
            failed = sum(1 for r in results if r['status'] == 'failed')
            pending = sum(1 for r in results if r['status'] == 'pending')
            
            overall_status = 'passed'
            if failed > 0:
                overall_status = 'failed'
            elif pending > 0:
                overall_status = 'pending'
            
            return {
                'status': overall_status,
                'total': len(results),
                'passed': passed,
                'failed': failed,
                'pending': pending,
                'timestamp': data.get('timestamp')
            }
            
        except Exception as e:
            return {'status': 'error', 'message': f'Error reading test results: {e}'}

class HumanReviewSystem:
    """Manages human review points and approval workflows."""
    
    def __init__(self):
        self.workspace_root = Path(__file__).parent.parent
        self.tracker = TodoTracker()
        self.review_dir = self.workspace_root / "docs" / "todos" / "reviews"
        self.review_dir.mkdir(parents=True, exist_ok=True)
    
    def create_review_request(self, todo_id: str, test_results: List[TestResult]) -> str:
        """Create a human review request."""
        if todo_id not in self.tracker.todos:
            raise ValueError(f"Todo {todo_id} not found")
        
        todo = self.tracker.todos[todo_id]
        
        # Analyze test results
        passed_tests = [r for r in test_results if r.status == TestStatus.PASSED]
        failed_tests = [r for r in test_results if r.status == TestStatus.FAILED]
        pending_tests = [r for r in test_results if r.status == TestStatus.PENDING]
        
        review_content = f"""# Human Review Request: {todo.title}

**Todo ID**: {todo_id}
**Category**: {todo.category}
**Priority**: {todo.priority.value}
**Branch**: {todo.branch_name}
**Created**: {datetime.datetime.now().isoformat()}

## Description
{todo.description}

## Implementation Summary
AI has completed implementation of this todo and requires human review.

## Test Results Summary
- ✅ **Passed**: {len(passed_tests)} tests
- ❌ **Failed**: {len(failed_tests)} tests
- ⏳ **Pending**: {len(pending_tests)} tests

### Passed Tests
"""
        
        for test in passed_tests:
            review_content += f"- ✅ {test.test_name}: {test.message}\n"
        
        if failed_tests:
            review_content += "\n### Failed Tests\n"
            for test in failed_tests:
                review_content += f"- ❌ {test.test_name}: {test.message}\n"
        
        if pending_tests:
            review_content += "\n### Pending Manual Validation\n"
            for test in pending_tests:
                review_content += f"- ⏳ {test.test_name}: {test.message}\n"
        
        review_content += f"""

## Review Checklist

### Functionality Review
- [ ] Feature works as expected
- [ ] No breaking changes introduced
- [ ] Edge cases handled appropriately
- [ ] Error handling is robust

### Code Quality Review
- [ ] Code follows project conventions
- [ ] Adequate comments and documentation
- [ ] No security vulnerabilities
- [ ] Performance considerations addressed

### Testing Review
- [ ] All automated tests pass
- [ ] Manual testing completed (if required)
- [ ] Cross-browser testing (for frontend)
- [ ] Mobile responsiveness (for UI changes)

### Integration Review
- [ ] Changes integrate well with existing code
- [ ] No conflicts with other features
- [ ] Database migrations (if any) are safe
- [ ] API backward compatibility maintained

## Decision

### ✅ Approve
- [ ] **APPROVE**: Implementation is ready for merge
  - Reason: [Why is this ready?]
  - Additional notes: [Any final comments]

### 🔄 Request Changes
- [ ] **REQUEST CHANGES**: Implementation needs modifications
  - Issues found: [List specific issues]
  - Recommendations: [What should be changed?]

### ❌ Reject
- [ ] **REJECT**: Implementation should not proceed
  - Reason: [Why is this being rejected?]
  - Alternative approach: [Suggested alternative]

## Reviewer Notes
[Space for reviewer to add notes, observations, and decisions]

---
**Review completed by**: [Name]
**Review date**: [Date]
**Decision**: [Approve/Request Changes/Reject]
"""
        
        review_file = self.review_dir / f"{todo_id}_review.md"
        
        with open(review_file, 'w', encoding='utf-8') as f:
            f.write(review_content)
        
        # Update todo status to review
        self.tracker.update_todo_status(
            todo_id, 
            TodoStatus.REVIEW, 
            f"Human review requested: {review_file}"
        )
        
        return str(review_file)
    
    def get_pending_reviews(self) -> List[TodoTask]:
        """Get all todos pending human review."""
        return [
            todo for todo in self.tracker.todos.values() 
            if todo.status == TodoStatus.REVIEW
        ]

class ValidationOrchestrator:
    """Orchestrates the complete testing and validation workflow."""
    
    def __init__(self):
        self.testing_system = AutomatedTestingSystem()
        self.review_system = HumanReviewSystem()
        self.tracker = TodoTracker()
    
    def validate_todo(self, todo_id: str) -> Dict:
        """Run complete validation for a todo."""
        print(f"🔍 Validating todo: {todo_id}")
        
        # Run automated tests
        test_results = self.testing_system.run_tests_for_todo(todo_id)
        
        # Analyze results
        failed_tests = [r for r in test_results if r.status == TestStatus.FAILED]
        pending_tests = [r for r in test_results if r.status == TestStatus.PENDING]
        
        if failed_tests:
            # Failed tests - mark as blocked
            self.tracker.update_todo_status(
                todo_id, 
                TodoStatus.BLOCKED, 
                f"Validation failed: {len(failed_tests)} test(s) failed"
            )
            
            return {
                'status': 'failed',
                'message': f"{len(failed_tests)} tests failed",
                'failed_tests': [f.test_name for f in failed_tests]
            }
        
        elif pending_tests:
            # Manual validation required
            review_file = self.review_system.create_review_request(todo_id, test_results)
            
            return {
                'status': 'review_required',
                'message': 'Manual review required',
                'review_file': review_file,
                'pending_tests': [p.test_name for p in pending_tests]
            }
        
        else:
            # All tests passed - ready for completion
            self.tracker.update_todo_status(
                todo_id, 
                TodoStatus.COMPLETED, 
                "All validation tests passed"
            )
            
            return {
                'status': 'passed',
                'message': 'All tests passed - todo completed',
                'test_count': len(test_results)
            }
    
    def validate_all_testing_todos(self) -> Dict:
        """Validate all todos in testing status."""
        testing_todos = [
            todo for todo in self.tracker.todos.values() 
            if todo.status == TodoStatus.TESTING
        ]
        
        results = {}
        
        for todo in testing_todos:
            result = self.validate_todo(todo.id)
            results[todo.id] = result
        
        return results

def main():
    """Main CLI interface for testing and validation."""
    if len(sys.argv) < 2:
        print("Usage: python testing_validation_system.py [test|validate|review] [todo_id]")
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == "test" and len(sys.argv) > 2:
        todo_id = sys.argv[2]
        testing_system = AutomatedTestingSystem()
        results = testing_system.run_tests_for_todo(todo_id)
        
        print(f"\n🧪 Test Results for {todo_id}:")
        for result in results:
            status_icon = {"passed": "✅", "failed": "❌", "pending": "⏳"}.get(result.status.value, "❓")
            print(f"   {status_icon} {result.test_name}: {result.message}")
    
    elif command == "validate":
        orchestrator = ValidationOrchestrator()
        
        if len(sys.argv) > 2:
            todo_id = sys.argv[2]
            result = orchestrator.validate_todo(todo_id)
            print(f"✅ Validation result: {result}")
        else:
            results = orchestrator.validate_all_testing_todos()
            print(f"✅ Validated {len(results)} todos:")
            for todo_id, result in results.items():
                print(f"   {todo_id}: {result['status']} - {result['message']}")
    
    elif command == "review":
        review_system = HumanReviewSystem()
        pending_reviews = review_system.get_pending_reviews()
        
        print(f"📋 Pending Reviews ({len(pending_reviews)}):")
        for todo in pending_reviews:
            print(f"   - {todo.id}: {todo.title}")
    
    else:
        print(f"Unknown command: {command}")
        print("Available commands: test <todo_id>, validate [todo_id], review")

if __name__ == "__main__":
    main()