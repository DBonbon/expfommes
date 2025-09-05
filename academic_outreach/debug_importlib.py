#!/usr/bin/env python3
"""Debug script to load sender.py module properly"""

import sys
import importlib.util

try:
    # Load the module using importlib
    spec = importlib.util.spec_from_file_location("sender", "email_system/sender.py")
    sender_module = importlib.util.module_from_spec(spec)
    
    print("Loading module...")
    spec.loader.exec_module(sender_module)
    
    print("✅ Module loaded successfully")
    
    # Check what's available
    available = [x for x in dir(sender_module) if not x.startswith("_")]
    print(f"Available classes/functions: {available}")
    
    # Specifically check for our classes
    if hasattr(sender_module, 'EmailTemplateManager'):
        print("✅ EmailTemplateManager found")
    else:
        print("❌ EmailTemplateManager not found")
        
    if hasattr(sender_module, 'EmailSender'):
        print("✅ EmailSender found")
    else:
        print("❌ EmailSender not found")
        
except Exception as e:
    print(f"❌ Error loading module: {e}")
    import traceback
    traceback.print_exc()
