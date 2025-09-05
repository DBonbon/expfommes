#!/usr/bin/env python3
"""Minimal test to isolate the problem"""

print("Starting tests...")

print("1. Testing basic imports...")
try:
    import os
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    from email.mime.base import MIMEBase
    from email import encoders
    from typing import Dict, List, Optional, Any
    import logging
    from datetime import datetime
    from pathlib import Path
    import json
    print("✅ Basic imports successful")
except Exception as e:
    print(f"❌ Basic imports failed: {e}")

print("2. Testing sendgrid import...")
try:
    import sendgrid
    from sendgrid.helpers.mail import Mail, Email, To, Content
    print("✅ SendGrid imports successful")
    SENDGRID_AVAILABLE = True
except ImportError as e:
    print(f"⚠️ SendGrid not available: {e}")
    SENDGRID_AVAILABLE = False

print("3. Testing config imports...")
try:
    from config.settings import (
        SENDGRID_API_KEY, FROM_EMAIL, FROM_NAME, 
        EMAIL_SUBJECTS, TEMPLATES_DIR
    )
    print("✅ Config imports successful")
except Exception as e:
    print(f"❌ Config imports failed: {e}")

print("4. Testing database imports...")
try:
    from database.models import db
    print("✅ Database imports successful")
except Exception as e:
    print(f"❌ Database imports failed: {e}")

print("5. Testing class definition...")
try:
    class EmailSender:
        def __init__(self):
            print("EmailSender initialized")
    
    print("✅ EmailSender class definition successful")
except Exception as e:
    print(f"❌ EmailSender class definition failed: {e}")

print("6. Testing more complex class...")
try:
    class EmailTemplateManager:
        def __init__(self):
            self.templates_dir = Path("templates")
            self.templates_dir.mkdir(parents=True, exist_ok=True)
            print("EmailTemplateManager initialized")
    
    print("✅ EmailTemplateManager class definition successful")
except Exception as e:
    print(f"❌ EmailTemplateManager class definition failed: {e}")

print("All tests completed!")
