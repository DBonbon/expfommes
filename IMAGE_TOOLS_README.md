# Image Processing Tools

This repository contains a collection of Python scripts for finding, analyzing, and optimizing images in your project.

## Prerequisites

Before using these scripts, make sure you have the required Python packages installed:

```bash
pip install pillow matplotlib numpy imagehash humanize
```

## Available Tools

### 1. find_all_images.py

This script finds all images in your project and copies them to a central folder for easier management.

**Usage:**
```bash
python find_all_images.py
```

**Features:**
- Searches through your project directory recursively
- Copies images to the 'all_images' folder
- Avoids duplicate copies based on file name prefixes
- Supports common image formats (jpg, jpeg, png, webp, gif)

### 2. analyze_images.py

Analyzes images in the specified folder and generates statistics about them.

**Usage:**
```bash
python analyze_images.py
```

**Features:**
- Counts images by file type
- Calculates total and average size of images
- Groups images by size category
- Measures dimensions (width and height)
- Identifies potential optimization opportunities
- Generates visualization charts (requires matplotlib)
- Creates a detailed JSON report

### 3. find_duplicate_images.py

Finds duplicate or visually similar images using perceptual hashing.

**Usage:**
```bash
python find_duplicate_images.py
```

**Features:**
- Uses multiple hash algorithms for better accuracy
- Groups similar images together
- Creates a folder with duplicate images for easy review
- Estimates potential space savings
- Generates a JSON report of duplicate image groups

### 4. optimize_images.py

Batch optimizes images by resizing and compressing them.

**Usage:**
```bash
python optimize_images.py source_dir [target_dir] [options]
```

**Options:**
- `--formats`: File extensions to process (default: .jpg .jpeg .png .gif .webp)
- `--recursive`, `-r`: Recursively process subdirectories
- `--max-dimension`, `-d`: Maximum width or height in pixels
- `--quality`, `-q`: JPEG/WebP quality (1-100, default: 85)
- `--format`, `-f`: Target format (auto, jpg, png, webp)
- `--keep-animated`: Process animated GIFs and WebPs (may lose animation)
- `--dry-run`: Only analyze, don't modify any files
- `--threads`, `-t`: Number of worker threads (default: CPU count)

**Examples:**
```bash
# Dry run to estimate optimization potential
python optimize_images.py all_images --dry-run

# Resize all images to max 1000px dimension and convert to WebP
python optimize_images.py all_images optimized_images -d 1000 -f webp

# Optimize JPEGs only with 80% quality
python optimize_images.py all_images optimized_images --formats jpg jpeg -q 80
```

## Workflow Example

1. **Find all images in your project:**
   ```bash
   python find_all_images.py
   ```

2. **Analyze the images:**
   ```bash
   python analyze_images.py
   ```
   
3. **Find duplicate images:**
   ```bash
   python find_duplicate_images.py
   ```
   
4. **Optimize the images:**
   ```bash
   python optimize_images.py all_images optimized_images -d 1200 -q 85 -f webp
   ```

## Notes

- These scripts are designed to work together but can also be used independently
- The default image folder is 'all_images' in the current directory
- Reports are saved as JSON files in the current directory
- Charts are saved in the 'image_analysis_charts' folder
- Duplicate images are saved in the 'duplicate_images' folder

## Customization

You can customize these scripts by modifying the configuration variables at the top of each script:

- `IMAGE_FOLDER`: The folder containing images to analyze/optimize
- `OUTPUT_FILE`: The name of the report file
- `ALLOWED_EXTENSIONS`: File extensions to include
- `SIMILARITY_THRESHOLD`: How strict to be when matching similar images
