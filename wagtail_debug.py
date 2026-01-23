#!/usr/bin/env python3
"""
Minimal Wagtail Collapsible Debug Script
Only searches for specific patterns that affect collapsible behavior
"""

import re
from pathlib import Path

def find_blocks_file():
    """Find the blocks.py file"""
    src_path = Path("src") if Path("src").exists() else Path(".")
    
    for blocks_file in src_path.rglob("blocks.py"):
        return blocks_file
    return None

def extract_block_definitions(content, target_blocks):
    """Extract only the class definition lines and Meta classes for target blocks"""
    results = {}
    
    for block_name in target_blocks:
        # Find class definition line
        class_line_match = re.search(rf'^class\s+{block_name}\s*\([^)]+\):', content, re.MULTILINE)
        if class_line_match:
            inheritance = re.search(rf'class\s+{block_name}\s*\(([^)]+)\)', class_line_match.group(0))
            
            # Find Meta class within this block
            class_start = class_line_match.end()
            next_class = re.search(r'\nclass\s+\w+', content[class_start:])
            class_end = class_start + next_class.start() if next_class else len(content)
            class_content = content[class_start:class_end]
            
            meta_match = re.search(r'class\s+Meta:\s*\n((?:\s+\w+.*\n)*)', class_content)
            
            results[block_name] = {
                "inherits": inheritance.group(1).strip() if inheritance else "Unknown",
                "meta": meta_match.group(1).strip() if meta_match else None
            }
    
    return results

def check_admin_css():
    """Look for admin CSS that might affect collapsible behavior"""
    src_path = Path("src") if Path("src").exists() else Path(".")
    
    css_patterns = []
    
    # Look for wagtail_hooks.py
    for hooks_file in src_path.rglob("*hooks.py"):
        try:
            with open(hooks_file, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Look for CSS file references
            css_refs = re.findall(r'static\(["\']([^"\']*\.css)["\']', content)
            for css_ref in css_refs:
                css_patterns.append(f"CSS reference in {hooks_file}: {css_ref}")
                
        except Exception:
            continue
    
    return css_patterns

def main():
    # Find blocks.py
    blocks_file = find_blocks_file()
    if not blocks_file:
        print("ERROR: blocks.py not found")
        return
    
    try:
        with open(blocks_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"ERROR: Could not read {blocks_file}: {e}")
        return
    
    # Target blocks
    working = ["HeroBlock", "TeaserBlock"]
    non_working = ["LogoGridBlock", "IconBulletBlock", "IconBulletsBlock"]
    
    # Extract block info
    working_info = extract_block_definitions(content, working)
    non_working_info = extract_block_definitions(content, non_working)
    
    # Check for CollapsibleStructBlock definition
    collapsible_def = re.search(r'class\s+CollapsibleStructBlock.*?(?=\nclass|\Z)', content, re.DOTALL)
    
    # Check admin CSS
    css_info = check_admin_css()
    
    # Generate minimal report
    output = []
    output.append("MINIMAL COLLAPSIBLE DEBUG REPORT")
    output.append("=" * 40)
    
    output.append("\nWORKING (have arrows):")
    for block, info in working_info.items():
        output.append(f"{block}: inherits({info['inherits']}) meta({info['meta'] or 'None'})")
    
    output.append("\nNOT WORKING (no arrows):")
    for block, info in non_working_info.items():
        output.append(f"{block}: inherits({info['inherits']}) meta({info['meta'] or 'None'})")
    
    output.append(f"\nCollapsibleStructBlock defined: {'YES' if collapsible_def else 'NO'}")
    
    if css_info:
        output.append("\nADMIN CSS REFERENCES:")
        for css in css_info:
            output.append(f"  {css}")
    
    # Save and print
    report_content = "\n".join(output)
    
    with open("minimal_debug.txt", "w", encoding="utf-8") as f:
        f.write(report_content)
    
    print(report_content)
    print(f"\nSaved to: minimal_debug.txt")

if __name__ == "__main__":
    main()