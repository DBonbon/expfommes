#!/usr/bin/env python3
"""
Academic Outreach System - Python Runner
Simple command-line interface for running the outreach system
"""
import sys
import argparse
import json
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

def main():
    parser = argparse.ArgumentParser(
        description='Academic Outreach System - Fommes.org',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python runner.py status                    # Check system status
  python runner.py discovery -l english     # Find English researchers
  python runner.py outreach -l french       # Send emails to French researchers
  python runner.py full                     # Run complete campaign
  python runner.py test                     # Run system tests
  python runner.py report                   # Generate status report
  python runner.py export -l spanish        # Export Spanish researchers
        """
    )
    
    parser.add_argument('command', 
                       choices=['status', 'discovery', 'outreach', 'full', 'test', 'report', 'export', 'cleanup'],
                       help='Command to run')
    
    parser.add_argument('--language', '-l', type=str, 
                       choices=['english', 'french', 'german', 'spanish', 'hebrew'],
                       help='Language to focus on')
    
    parser.add_argument('--max-results', '-m', type=int, default=20,
                       help='Maximum results for discovery (default: 20)')
    
    parser.add_argument('--max-emails', '-e', type=int,
                       help='Maximum emails to send')
    
    parser.add_argument('--format', '-f', type=str, default='csv',
                       choices=['csv', 'json'],
                       help='Export format (default: csv)')
    
    parser.add_argument('--days', '-d', type=int, default=365,
                       help='Days for cleanup (default: 365)')
    
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Verbose output')
    
    args = parser.parse_args()
    
    print("🚀 Academic Outreach System - Fommes.org")
    print("=" * 50)
    
    try:
        if args.command == 'status':
            from scripts.orchestrator import get_status
            status = get_status()
            print(json.dumps(status, indent=2))
            
        elif args.command == 'discovery':
            from scripts.orchestrator import run_discovery_only
            print(f"🔍 Running research discovery...")
            if args.language:
                print(f"📍 Language: {args.language}")
            print(f"📊 Max results: {args.max_results}")
            
            results = run_discovery_only(args.language, args.max_results)
            print(f"\n✅ Discovery completed!")
            print(f"📈 Found {len(results)} researchers")
            
            if args.verbose and results:
                print("\n📋 Sample researchers:")
                for i, researcher in enumerate(results[:3]):
                    print(f"  {i+1}. {researcher.get('name', 'Unknown')} - {researcher.get('institution', 'Unknown')}")
            
        elif args.command == 'outreach':
            from scripts.orchestrator import run_outreach_only
            print(f"📧 Running email outreach...")
            if args.language:
                print(f"📍 Language: {args.language}")
            if args.max_emails:
                print(f"📊 Max emails: {args.max_emails}")
            
            results = run_outreach_only(args.language, args.max_emails)
            print(f"\n✅ Outreach completed!")
            print(f"📤 Emails sent: {results.get('sent', 0)}")
            print(f"❌ Failed: {results.get('failed', 0)}")
            
            if results.get('errors'):
                print(f"⚠️  Errors encountered:")
                for error in results['errors'][:3]:
                    print(f"   - {error}")
            
        elif args.command == 'full':
            from scripts.orchestrator import run_daily_outreach
            print(f"🎯 Running full campaign...")
            if args.language:
                print(f"📍 Language: {args.language}")
            
            results = run_daily_outreach(args.language)
            print(f"\n✅ Full campaign completed!")
            
            discovery = results.get('discovery', {})
            outreach = results.get('outreach', {})
            
            print(f"🔍 Discovery: {discovery.get('researchers_found', 0)} researchers found")
            print(f"📧 Outreach: {outreach.get('sent', 0)} emails sent")
            print(f"⏱️  Duration: {results.get('duration_minutes', 0):.1f} minutes")
            
            if results.get('errors'):
                print(f"⚠️  Errors: {len(results['errors'])} issues encountered")
            
        elif args.command == 'test':
            print("🧪 Running system tests...")
            import test_system
            success = test_system.run_all_tests()
            sys.exit(0 if success else 1)
            
        elif args.command == 'report':
            from manage import generate_report, manager
            print("📊 Generating status report...")
            
            report = generate_report()
            filepath = manager.save_report(report)
            
            print(f"\n✅ Report generated: {filepath}")
            
            # Show summary
            summary = report.get('summary', {})
            print(f"\n📈 Quick Summary:")
            print(f"   Total researchers: {summary.get('total_researchers', 0)}")
            print(f"   Response rate: {summary.get('overall_response_rate', '0.0%')}")
            print(f"   Added this week: {summary.get('recent_activity', {}).get('added_this_week', 0)}")
            print(f"   Emails this week: {summary.get('recent_activity', {}).get('emails_sent_this_week', 0)}")
            
        elif args.command == 'export':
            from manage import export_data
            print("📤 Exporting researcher data...")
            if args.language:
                print(f"📍 Language: {args.language}")
            print(f"📄 Format: {args.format}")
            
            filepath = export_data(args.language, args.format)
            print(f"\n✅ Data exported: {filepath}")
            
        elif args.command == 'cleanup':
            from manage import cleanup_data
            print(f"🧹 Cleaning up data older than {args.days} days...")
            
            cleanup_data(args.days)
            print(f"\n✅ Cleanup completed!")
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user")
        sys.exit(1)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
