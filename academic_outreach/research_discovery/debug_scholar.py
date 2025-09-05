#!/usr/bin/env python3
"""
Debug version to see what data we're getting from Google Scholar
"""
import requests
import time
from bs4 import BeautifulSoup
from urllib.parse import quote_plus
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

def debug_google_scholar():
    """Debug what we get from Google Scholar"""
    
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    })
    
    keyword = "inclusive language"
    search_url = f"https://scholar.google.com/scholar?q=\"{quote_plus(keyword)}\"&hl=en&as_sdt=0,5"
    
    print(f"🔍 Searching: {search_url}")
    
    try:
        response = session.get(search_url, timeout=15)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        results = soup.find_all('div', class_='gs_r')
        
        print(f"\n📄 Found {len(results)} results")
        
        for i, result in enumerate(results[:3], 1):
            print(f"\n--- Result {i} ---")
            
            # Title
            title_elem = result.find('h3', class_='gs_rt')
            if title_elem:
                title = title_elem.get_text().strip()
                print(f"📝 Title: {title}")
            
            # Authors
            authors_elem = result.find('div', class_='gs_a')
            if authors_elem:
                authors_text = authors_elem.get_text()
                print(f"👥 Authors raw: '{authors_text}'")
                
                # Try to parse this
                parts = authors_text.split(' - ')
                if len(parts) >= 2:
                    authors_part = parts[0]
                    rest = ' - '.join(parts[1:])
                    print(f"   Authors part: '{authors_part}'")
                    print(f"   Institution part: '{rest}'")
            
            # Abstract
            snippet_elem = result.find('div', class_='gs_rs')
            if snippet_elem:
                snippet = snippet_elem.get_text().strip()
                print(f"📖 Abstract: {snippet[:100]}...")
                
            # Citation info
            cited_elem = result.find('div', class_='gs_fl')
            if cited_elem:
                cited_text = cited_elem.get_text()
                print(f"📊 Citation info: {cited_text}")
                
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    debug_google_scholar()
