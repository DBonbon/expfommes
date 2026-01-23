#!/usr/bin/env python
import os
import sys
from PIL import Image
from pathlib import Path
import argparse
from concurrent.futures import ProcessPoolExecutor
import time

def optimize_image(args):
    """
    Optimize a single image based on specified parameters.
    Returns stats about the optimization.
    """
    source_path, target_path, target_format, max_dimension, quality = args
    
    try:
        # Open the image
        img = Image.open(source_path)
        
        # Get original file size
        original_size = os.path.getsize(source_path)
        
        # Resize if necessary
        width, height = img.size
        if max_dimension and (width > max_dimension or height > max_dimension):
            # Calculate new dimensions maintaining aspect ratio
            if width > height:
                new_width = max_dimension
                new_height = int(height * (max_dimension / width))
            else:
                new_height = max_dimension
                new_width = int(width * (max_dimension / height))
                
            # Resize the image (use LANCZOS for better quality)
            img = img.resize((new_width, new_height), Image.LANCZOS)
        else:
            new_width, new_height = width, height
        
        # Determine the output format
        if target_format == 'auto':
            # Use original format
            format_name = img.format
        else:
            format_name = target_format.upper()
        
        # Handle alpha channel when converting to JPEG
        if format_name == 'JPEG' and img.mode in ('RGBA', 'LA'):
            # JPEG doesn't support transparency, so convert to RGB with white background
            background = Image.new('RGB', img.size, (255, 255, 255))
            background.paste(img, mask=img.split()[3] if img.mode == 'RGBA' else img.split()[1])
            img = background
        
        # Save options
        save_options = {}
        if format_name == 'JPEG':
            save_options['quality'] = quality
            save_options['optimize'] = True
        elif format_name == 'PNG':
            save_options['optimize'] = True
        elif format_name == 'WEBP':
            save_options['quality'] = quality
            save_options['method'] = 6  # Highest compression method
        
        # Ensure the target directory exists
        target_dir = os.path.dirname(target_path)
        if target_dir:
            os.makedirs(target_dir, exist_ok=True)
        
        # Adjust the file extension if the format changed
        if target_format != 'auto':
            target_path = os.path.splitext(target_path)[0] + '.' + target_format.lower()
        
        # Save the optimized image
        img.save(target_path, format=format_name, **save_options)
        
        # Get optimized file size
        optimized_size = os.path.getsize(target_path)
        
        return {
            'source': source_path,
            'target': target_path,
            'original_size': original_size,
            'optimized_size': optimized_size,
            'size_reduction': original_size - optimized_size,
            'size_reduction_percent': round((1 - optimized_size / original_size) * 100, 1),
            'original_dimensions': (width, height),
            'new_dimensions': (new_width, new_height),
            'format': format_name,
            'success': True,
        }
    except Exception as e:
        return {
            'source': source_path,
            'target': target_path,
            'success': False,
            'error': str(e)
        }

def process_images(source_dir, target_dir, formats=None, recursive=False, max_dimension=None, 
                  quality=85, target_format='auto', skip_animated=True, dry_run=False, threads=None):
    """
    Process all images in source_dir and save optimized versions to target_dir.
    
    Args:
        source_dir: Path to source directory containing images
        target_dir: Path to target directory for optimized images
        formats: List of file extensions to process
        recursive: Whether to recursively process subdirectories
        max_dimension: Maximum width or height in pixels
        quality: JPEG/WebP quality setting (1-100)
        target_format: Format to convert to ('auto', 'jpg', 'png', 'webp')
        skip_animated: Skip animated GIFs/WebPs
        dry_run: If True, only analyze without modifying files
        threads: Number of worker threads (default: CPU count)
    """
    if formats is None:
        formats = ['.jpg', '.jpeg', '.png', '.gif', '.webp']
        
    # Convert to Path objects
    source_dir = Path(source_dir)
    target_dir = Path(target_dir)
    
    # Find all image files
    image_files = []
    
    if recursive:
        for root, _, files in os.walk(source_dir):
            for file in files:
                file_path = Path(root) / file
                if file_path.suffix.lower() in formats:
                    image_files.append(file_path)
    else:
        for file in os.listdir(source_dir):
            file_path = source_dir / file
            if file_path.is_file() and file_path.suffix.lower() in formats:
                image_files.append(file_path)
    
    print(f"Found {len(image_files)} images to process.")
    
    if dry_run:
        print("Dry run mode - no files will be modified.")
    
    # Skip animated images if requested
    if skip_animated:
        non_animated = []
        for img_path in image_files:
            try:
                if img_path.suffix.lower() in ['.gif', '.webp']:
                    # Check if image is animated
                    with Image.open(img_path) as img:
                        try:
                            img.seek(1)  # Try to seek to the second frame
                            # If we get here, it's animated
                            print(f"Skipping animated image: {img_path}")
                            continue
                        except EOFError:
                            # Not animated
                            pass
                non_animated.append(img_path)
            except Exception as e:
                print(f"Error checking animation for {img_path}: {e}")
                continue
        
        image_files = non_animated
    
    # Prepare optimization tasks
    tasks = []
    for source_path in image_files:
        # Determine target path - preserve directory structure if recursive
        if recursive:
            rel_path = source_path.relative_to(source_dir)
            target_path = target_dir / rel_path
        else:
            target_path = target_dir / source_path.name
            
        tasks.append((source_path, target_path, target_format, max_dimension, quality))
    
    if dry_run:
        # In dry run mode, just analyze the first few images to estimate savings
        sample_size = min(10, len(tasks))
        print(f"Analyzing {sample_size} sample images to estimate potential savings...")
        
        results = []
        for i, task in enumerate(tasks[:sample_size]):
            source_path = task[0]
            print(f"Analyzing image {i+1}/{sample_size}: {source_path}")
            # Create a temporary file path for the optimization test
            temp_path = Path(f"temp_optimize_{i}.tmp")
            task_with_temp = (source_path, temp_path, target_format, max_dimension, quality)
            results.append(optimize_image(task_with_temp))
            # Remove the temporary file
            if temp_path.exists():
                temp_path.unlink()
        
        # Calculate statistics
        total_original = sum(r['original_size'] for r in results if r['success'])
        total_optimized = sum(r['optimized_size'] for r in results if r['success'])
        avg_reduction_pct = sum(r['size_reduction_percent'] for r in results if r['success']) / len([r for r in results if r['success']])
        
        # Extrapolate to full dataset
        extrapolated_original = total_original * (len(tasks) / sample_size)
        extrapolated_optimized = total_optimized * (len(tasks) / sample_size)
        extrapolated_savings = extrapolated_original - extrapolated_optimized
        
        # Print results
        print("\nDRY RUN ANALYSIS")
        print(f"Sampled: {sample_size} of {len(tasks)} images")
        print(f"Average size reduction: {avg_reduction_pct:.1f}%")
        print(f"Estimated original size: {format_size(extrapolated_original)}")
        print(f"Estimated optimized size: {format_size(extrapolated_optimized)}")
        print(f"Estimated total savings: {format_size(extrapolated_savings)}")
        
    else:
        # Actually process the images
        print(f"Processing {len(tasks)} images...")
        if not threads:
            threads = os.cpu_count()
            
        start_time = time.time()
        results = []
        
        with ProcessPoolExecutor(max_workers=threads) as executor:
            for i, result in enumerate(executor.map(optimize_image, tasks)):
                results.append(result)
                # Progress update every 10 images
                if (i + 1) % 10 == 0 or i == len(tasks) - 1:
                    print(f"Processed {i+1}/{len(tasks)} images...")
        
        elapsed_time = time.time() - start_time
        
        # Calculate statistics
        successful = [r for r in results if r['success']]
        failed = [r for r in results if not r['success']]
        
        total_original = sum(r['original_size'] for r in successful)
        total_optimized = sum(r['optimized_size'] for r in successful)
        total_saved = total_original - total_optimized
        
        # Print results
        print("\nPROCESSING COMPLETE")
        print(f"Processed {len(tasks)} images in {elapsed_time:.1f} seconds")
        print(f"Successfully optimized: {len(successful)} images")
        print(f"Failed: {len(failed)} images")
        
        if successful:
            print(f"Original size: {format_size(total_original)}")
            print(f"Optimized size: {format_size(total_optimized)}")
            print(f"Space saved: {format_size(total_saved)} ({(total_saved/total_original)*100:.1f}%)")
        
        if failed:
            print("\nFAILED IMAGES:")
            for f in failed[:10]:  # Show first 10 failures
                print(f"  {f['source']}: {f['error']}")
            if len(failed) > 10:
                print(f"  ... and {len(failed) - 10} more.")

def format_size(size_bytes):
    """Format size in bytes to human readable format."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"

def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(description='Bulk image optimization tool')
    parser.add_argument('source', help='Source directory containing images')
    parser.add_argument('target', nargs='?', help='Target directory for optimized images')
    parser.add_argument('--formats', nargs='+', default=['.jpg', '.jpeg', '.png', '.gif', '.webp'], 
                        help='File extensions to process (default: .jpg .jpeg .png .gif .webp)')
    parser.add_argument('--recursive', '-r', action='store_true', 
                        help='Recursively process subdirectories')
    parser.add_argument('--max-dimension', '-d', type=int, default=None,
                        help='Maximum width or height in pixels')
    parser.add_argument('--quality', '-q', type=int, default=85,
                        help='JPEG/WebP quality (1-100, default: 85)')
    parser.add_argument('--format', '-f', choices=['auto', 'jpg', 'png', 'webp'], default='auto',
                        help='Target format (default: auto, keeps original format)')
    parser.add_argument('--keep-animated', action='store_true',
                        help='Process animated GIFs and WebPs (may lose animation)')
    parser.add_argument('--dry-run', action='store_true',
                        help='Only analyze, don\'t modify any files')
    parser.add_argument('--threads', '-t', type=int, default=None,
                        help='Number of worker threads (default: CPU count)')
    
    args = parser.parse_args()
    
    # If target is not specified and not in dry-run mode, create 'optimized' folder
    if not args.target and not args.dry_run:
        args.target = os.path.join(args.source, 'optimized')
    elif not args.target and args.dry_run:
        args.target = 'dry_run_temp'  # Dummy value for dry run
    
    # Convert format list to lowercase with leading dots
    formats = [ext.lower() if ext.startswith('.') else f'.{ext.lower()}' for ext in args.formats]
    
    # Process images
    process_images(
        args.source, 
        args.target,
        formats=formats,
        recursive=args.recursive,
        max_dimension=args.max_dimension,
        quality=args.quality,
        target_format=args.format,
        skip_animated=not args.keep_animated,
        dry_run=args.dry_run,
        threads=args.threads
    )

if __name__ == "__main__":
    main()
