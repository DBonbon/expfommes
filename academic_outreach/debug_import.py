#!/usr/bin/env python3
"""Debug script to test email_system.sender import"""

print("Testing email_system.sender import...")

try:
    import email_system.sender
    print("✅ Module imported successfully")
    print(f"Available attributes: {dir(email_system.sender)}")
    
    # Try to access EmailTemplateManager
    if hasattr(email_system.sender, 'EmailTemplateManager'):
        print("✅ EmailTemplateManager found")
        template_manager = email_system.sender.EmailTemplateManager()
        print("✅ EmailTemplateManager instantiated")
    else:
        print("❌ EmailTemplateManager not found")
        
    # Try to access EmailSender
    if hasattr(email_system.sender, 'EmailSender'):
        print("✅ EmailSender found")
    else:
        print("❌ EmailSender not found")
        
except ImportError as e:
    print(f"❌ Import error: {e}")
    import traceback
    traceback.print_exc()
except Exception as e:
    print(f"❌ Other error: {e}")
    import traceback
    traceback.print_exc()
