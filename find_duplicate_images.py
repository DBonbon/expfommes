#!/usr/bin/env python
import os
import numpy as np
from PIL import Image
import imagehash
from pathlib import Path
from collections import defaultdict
import json
import shutil
from concurrent.futures import ProcessPoolExecutor

# Configuration
IMAGE_FOLDER = 'all_images'  # folder containing images
OUTPUT_FILE = 'duplicate_images_report.json'
SIMILARITY_THRESHOLD = 5  # Lower values = more strict matching (0 is exact match)
CREATE_DUPLICATES_FOLDER = True  # Create a folder with symbolic links to duplicates
ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}

def compute_image_hash(file_path):
    """Compute perceptual hash for an image file."""
    try:
        img = Image.open(file_path)
        # Compute multiple hash types for better accuracy
        phash = imagehash.phash(img)
        dhash = imagehash.dhash(img)
        whash = imagehash.whash(img)
        # Average the hashes for a more robust similarity measure
        avg_hash = (phash + dhash + whash) / 3
        return {
            'file': str(file_path),
            'phash': str(phash),
            'dhash': str(dhash), 
            'whash': str(whash),
            'avg_hash': str(avg_hash),
            'size': os.path.getsize(file_path),
            'dimensions': img.size
        }
    except Exception as e:
        print(f"Error processing {file_path}: {str(e)}")
        return None

def find_similar_images(hash_list, threshold=5):
    """Find similar images based on perceptual hashing."""
    similar_groups = []
    processed = set()
    
    for i, img1 in enumerate(hash_list):
        if img1['file'] in processed:
            continue
            
        # Start a new group with this image
        current_group = [img1]
        processed.add(img1['file'])
        
        # Compare with all other images
        for j, img2 in enumerate(hash_list):
            if i == j or img2['file'] in processed:
                continue
                
            # Calculate similarity using average hash
            hash1 = imagehash.hex_to_hash(img1['avg_hash'])
            hash2 = imagehash.hex_to_hash(img2['avg_hash'])
            
            if hash1 - hash2 <= threshold:
                current_group.append(img2)
                processed.add(img2['file'])
        
        # Only add groups with more than one image (duplicates/similars)
        if len(current_group) > 1:
            similar_groups.append(current_group)
    
    return similar_groups

def create_duplicates_folder(similar_groups):
    """Create a folder with symbolic links to duplicate images."""
    duplicates_dir = Path("duplicate_images")
    if duplicates_dir.exists():
        shutil.rmtree(duplicates_dir)
    duplicates_dir.mkdir()
    
    for i, group in enumerate(similar_groups):
        group_dir = duplicates_dir / f"group_{i+1}"
        group_dir.mkdir()
        
        for j, img in enumerate(group):
            source = Path(img['file'])
            # Create a hard copy instead of a symlink (works better across platforms)
            dest = group_dir / f"{j+1}_{source.name}"
            shutil.copy2(source, dest)
    
    return len(similar_groups)

def main():
    """Main function to find similar images."""
    print(f"Analyzing images in {IMAGE_FOLDER} for duplicates...")
    
    # Get all image files
    image_files = []
    for dirpath, dirnames, filenames in os.walk(IMAGE_FOLDER):
        for fname in filenames:
            file_path = Path(dirpath) / fname
            if file_path.suffix.lower() in ALLOWED_EXTENSIONS:
                image_files.append(file_path)
    
    print(f"Found {len(image_files)} images. Computing perceptual hashes...")
    
    # Compute hashes for all images (using parallel processing)
    image_hashes = []
    with ProcessPoolExecutor() as executor:
        for result in executor.map(compute_image_hash, image_files):
            if result:
                image_hashes.append(result)
    
    print(f"Successfully computed hashes for {len(image_hashes)} images.")
    
    # Find similar images
    print(f"Finding similar images (threshold: {SIMILARITY_THRESHOLD})...")
    similar_groups = find_similar_images(image_hashes, SIMILARITY_THRESHOLD)
    
    # Generate report
    total_duplicates = sum(len(group) - 1 for group in similar_groups)
    report = {
        'total_images_analyzed': len(image_hashes),
        'duplicate_groups': len(similar_groups),
        'total_duplicate_images': total_duplicates,
        'potential_space_savings_bytes': sum(
            sum(img['size'] for img in group[1:])  # Size of all but the first image in each group
            for group in similar_groups
        ),
        'groups': [
            {
                'group_id': i+1,
                'images': [
                    {
                        'file': img['file'],
                        'size': img['size'],
                        'dimensions': img['dimensions']
                    } for img in group
                ],
                'sample_images': [group[0]['file'], group[-1]['file']] if len(group) > 1 else [group[0]['file']]
            }
            for i, group in enumerate(similar_groups)
        ]
    }
    
    # Add human-readable size
    report['potential_space_savings'] = format_size(report['potential_space_savings_bytes'])
    
    # Save report
    with open(OUTPUT_FILE, 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"✅ Analysis complete! Report saved to {OUTPUT_FILE}")
    print(f"   Found {len(similar_groups)} groups of similar images")
    print(f"   Total potential duplicates: {total_duplicates}")
    print(f"   Potential space savings: {report['potential_space_savings']}")
    
    # Create duplicates folder
    if CREATE_DUPLICATES_FOLDER and similar_groups:
        num_groups = create_duplicates_folder(similar_groups)
        print(f"\n✅ Created 'duplicate_images' folder with {num_groups} groups of similar images")
        print("   Review these groups and delete unwanted duplicates")

def format_size(size_bytes):
    """Format size in bytes to human readable format."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"

if __name__ == "__main__":
    main()
