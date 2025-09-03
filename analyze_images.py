#!/usr/bin/env python
import os
import json
from collections import defaultdict
from PIL import Image
import matplotlib.pyplot as plt
from pathlib import Path
import humanize

# Configuration
IMAGE_FOLDER = 'all_images'  # folder containing images
OUTPUT_FILE = 'image_analysis_report.json'
GENERATE_CHARTS = True  # Set to False if you don't want to generate charts

# Size categories in pixels (area)
SIZE_CATEGORIES = {
    'tiny': (0, 10000),         # 0 - 10,000 pixels (e.g., 100x100)
    'small': (10000, 62500),    # 10,000 - 62,500 pixels (e.g., 250x250)
    'medium': (62500, 250000),  # 62,500 - 250,000 pixels (e.g., 500x500)
    'large': (250000, 1000000), # 250,000 - 1,000,000 pixels (e.g., 1000x1000)
    'xlarge': (1000000, float('inf'))  # Over 1,000,000 pixels
}

# Initialize data structures
stats = {
    'total_count': 0,
    'total_size_bytes': 0,
    'by_extension': defaultdict(lambda: {
        'count': 0,
        'total_size_bytes': 0,
        'avg_width': 0,
        'avg_height': 0,
        'min_width': float('inf'),
        'min_height': float('inf'),
        'max_width': 0,
        'max_height': 0,
    }),
    'by_size_category': defaultdict(int),
    'potential_issues': [],
}

def analyze_image(file_path):
    """Analyze a single image file."""
    try:
        file_size = os.path.getsize(file_path)
        extension = os.path.splitext(file_path)[1].lower()
        
        # Open image and get dimensions
        with Image.open(file_path) as img:
            width, height = img.size
            format_name = img.format
            mode = img.mode
            
            # Update stats
            stats['total_count'] += 1
            stats['total_size_bytes'] += file_size
            
            ext_stats = stats['by_extension'][extension]
            ext_stats['count'] += 1
            ext_stats['total_size_bytes'] += file_size
            
            # Update min/max dimensions
            ext_stats['min_width'] = min(ext_stats['min_width'], width)
            ext_stats['min_height'] = min(ext_stats['min_height'], height)
            ext_stats['max_width'] = max(ext_stats['max_width'], width)
            ext_stats['max_height'] = max(ext_stats['max_height'], height)
            
            # Update running average for width and height
            count = ext_stats['count']
            ext_stats['avg_width'] = (ext_stats['avg_width'] * (count - 1) + width) / count
            ext_stats['avg_height'] = (ext_stats['avg_height'] * (count - 1) + height) / count
            
            # Determine size category
            area = width * height
            for category, (min_area, max_area) in SIZE_CATEGORIES.items():
                if min_area <= area < max_area:
                    stats['by_size_category'][category] += 1
                    break
            
            # Check for potential issues
            check_for_issues(file_path, img, width, height, file_size, extension)
            
            return {
                'file': file_path,
                'width': width,
                'height': height,
                'format': format_name,
                'mode': mode,
                'size_bytes': file_size
            }
    except Exception as e:
        stats['potential_issues'].append({
            'file': file_path,
            'issue': f"Failed to analyze: {str(e)}"
        })
        return None

def check_for_issues(file_path, img, width, height, file_size, extension):
    """Check for potential optimization issues."""
    # Check for overly large images
    if width > 2000 or height > 2000:
        stats['potential_issues'].append({
            'file': file_path,
            'issue': f"Large dimensions: {width}x{height}",
            'recommendation': "Consider resizing for web use"
        })
    
    # Check for inefficient format
    if extension in ['.jpg', '.jpeg'] and file_size > 200000:
        stats['potential_issues'].append({
            'file': file_path,
            'issue': f"Large JPEG: {humanize.naturalsize(file_size)}",
            'recommendation': "Consider optimizing with tools like mozjpeg or converting to WebP"
        })
    elif extension == '.png' and file_size > 300000:
        stats['potential_issues'].append({
            'file': file_path, 
            'issue': f"Large PNG: {humanize.naturalsize(file_size)}",
            'recommendation': "Consider optimizing with tools like pngquant or converting to WebP"
        })
    
    # Check for transparency in JPEGs (which doesn't work)
    if extension in ['.jpg', '.jpeg'] and 'A' in img.mode:
        stats['potential_issues'].append({
            'file': file_path,
            'issue': "JPEG with alpha channel (not supported)",
            'recommendation': "Convert to PNG or WebP to preserve transparency"
        })
    
    # Check for non-transparent PNGs that could be JPEGs
    if extension == '.png' and 'A' not in img.mode and file_size > 100000:
        stats['potential_issues'].append({
            'file': file_path,
            'issue': "Non-transparent PNG",
            'recommendation': "Convert to JPEG or WebP for better compression"
        })

def generate_charts(stats_data):
    """Generate visualization charts based on the stats."""
    charts_dir = Path("image_analysis_charts")
    charts_dir.mkdir(exist_ok=True)
    
    # 1. Pie chart of image counts by extension
    ext_counts = {ext: data['count'] for ext, data in stats_data['by_extension'].items()}
    plt.figure(figsize=(10, 6))
    plt.pie(ext_counts.values(), labels=ext_counts.keys(), autopct='%1.1f%%')
    plt.title('Image Count by File Type')
    plt.savefig(charts_dir / "image_count_by_type.png")
    plt.close()
    
    # 2. Bar chart of total size by extension
    ext_sizes = {ext: data['total_size_bytes'] / (1024 * 1024) for ext, data in stats_data['by_extension'].items()}
    plt.figure(figsize=(10, 6))
    plt.bar(ext_sizes.keys(), ext_sizes.values())
    plt.title('Total Size by File Type (MB)')
    plt.ylabel('Size (MB)')
    plt.savefig(charts_dir / "image_size_by_type.png")
    plt.close()
    
    # 3. Bar chart of size categories
    plt.figure(figsize=(10, 6))
    plt.bar(stats_data['by_size_category'].keys(), stats_data['by_size_category'].values())
    plt.title('Images by Size Category')
    plt.ylabel('Count')
    plt.savefig(charts_dir / "images_by_size_category.png")
    plt.close()
    
    # 4. Scatter plot of width vs height for each image
    # This requires the detailed image data that we don't store in the summary
    # You could add this if needed

def main():
    """Main function to analyze images."""
    print(f"Analyzing images in {IMAGE_FOLDER}...")
    
    image_details = []
    
    # Walk through the image directory
    for dirpath, dirnames, filenames in os.walk(IMAGE_FOLDER):
        for fname in filenames:
            file_path = os.path.join(dirpath, fname)
            ext = os.path.splitext(file_path)[1].lower()
            if ext in ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg']:
                image_info = analyze_image(file_path)
                if image_info:
                    image_details.append(image_info)
    
    # Fix infinity values for min dimensions
    for ext_stats in stats['by_extension'].values():
        if ext_stats['min_width'] == float('inf'):
            ext_stats['min_width'] = 0
        if ext_stats['min_height'] == float('inf'):
            ext_stats['min_height'] = 0
    
    # Convert defaultdict to regular dict for JSON serialization
    stats_dict = {
        'total_count': stats['total_count'],
        'total_size_bytes': stats['total_size_bytes'],
        'total_size_human': humanize.naturalsize(stats['total_size_bytes']),
        'by_extension': {k: dict(v) for k, v in stats['by_extension'].items()},
        'by_size_category': dict(stats['by_size_category']),
        'potential_issues': stats['potential_issues'],
    }
    
    # Add human-readable sizes to extension stats
    for ext_data in stats_dict['by_extension'].values():
        ext_data['total_size_human'] = humanize.naturalsize(ext_data['total_size_bytes'])
        ext_data['avg_width'] = round(ext_data['avg_width'], 1)
        ext_data['avg_height'] = round(ext_data['avg_height'], 1)
    
    # Generate report
    with open(OUTPUT_FILE, 'w') as f:
        json.dump(stats_dict, f, indent=2)
    
    print(f"✅ Analysis complete! Report saved to {OUTPUT_FILE}")
    print(f"   Total images analyzed: {stats['total_count']}")
    print(f"   Total size: {humanize.naturalsize(stats['total_size_bytes'])}")
    
    # Generate optimization recommendations
    if stats['potential_issues']:
        print("\nOptimization Recommendations:")
        for issue in stats['potential_issues'][:5]:  # Show first 5 issues
            print(f"   - {os.path.basename(issue['file'])}: {issue['recommendation']}")
        if len(stats['potential_issues']) > 5:
            print(f"   ... and {len(stats['potential_issues']) - 5} more (see report for details)")
    
    # Generate charts
    if GENERATE_CHARTS and stats['total_count'] > 0:
        try:
            generate_charts(stats_dict)
            print("\n✅ Charts generated in 'image_analysis_charts' directory!")
        except Exception as e:
            print(f"\n❌ Error generating charts: {str(e)}")
            print("   Make sure matplotlib is installed (pip install matplotlib)")

if __name__ == "__main__":
    main()
