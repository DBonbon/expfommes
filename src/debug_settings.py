import os
import sys
import django
from django.conf import settings

def print_settings_debug():
    print("=" * 50)
    print("DJANGO SETTINGS DEBUG")
    print("=" * 50)
    
    # Detailed environment and settings investigation
    print(f"Current Working Directory: {os.getcwd()}")
    print(f"Python Path: {sys.path}")
    
    print("\n--- Environment Variables ---")
    for key, value in os.environ.items():
        if 'DJANGO' in key or 'SETTINGS' in key:
            print(f"{key}: {value}")
    
    print("\n--- Django Settings Details ---")
    print(f"DJANGO_SETTINGS_MODULE: {os.environ.get('DJANGO_SETTINGS_MODULE')}")
    print(f"Sys modules (pytest): {'pytest' in sys.modules}")
    print(f"Current settings module: {settings.SETTINGS_MODULE}")
    print(f"DEBUG: {settings.DEBUG}")
    
    print("\n--- Settings File Resolution ---")
    import importlib
    try:
        local_settings = importlib.import_module('teki.settings.local')
        print("Local settings module imported successfully")
        print(f"Local settings file path: {local_settings.__file__}")
    except ImportError as e:
        print(f"Error importing local settings: {e}")
    
    try:
        test_settings = importlib.import_module('teki.settings.test')
        print("Test settings module imported successfully")
        print(f"Test settings file path: {test_settings.__file__}")
    except ImportError as e:
        print(f"Error importing test settings: {e}")
    
    print("=" * 50)

if __name__ == "__main__":
    # Attempt to set the settings module
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'teki.settings.test')
    django.setup()
    print_settings_debug()