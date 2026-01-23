import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os
import random
import argparse
import sys
import textwrap
from dotenv import load_dotenv

def generate_text_cloud(mask_path, text, colors, sizes, angles, bg_color, density, output_path):
    """
    Generate a text cloud within the area defined by a mask
    
    Parameters:
    - mask_path: Path to the binary mask image
    - text: Text to use in the cloud
    - colors: List of colors for the text
    - sizes: List of font sizes
    - angles: List of rotation angles
    - bg_color: Background color
    - density: How densely to pack the text (0.1 to 1.0)
    - output_path: Path to save the resulting image
    """
    # Load the mask
    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    if mask is None:
        print(f"Error: Could not load mask from {mask_path}")
        return False
    
    # Get dimensions
    height, width = mask.shape
    
    # Create a base image with background color
    bg_color_rgb = tuple(int(bg_color.lstrip('#')[i:i+2], 16) for i in (0, 2, 4))
    base_img = Image.new('RGB', (width, height), bg_color_rgb)
    draw = ImageDraw.Draw(base_img)
    
    # Find coordinates where mask is active (255)
    mask_coords = np.where(mask == 255)
    if len(mask_coords[0]) == 0:
        print("Error: Mask is empty. No areas to fill with text.")
        return False
    
    # Pack text into the masked area
    y_coords = mask_coords[0]
    x_coords = mask_coords[1]
    
    # Calculate how many points to use based on density
    num_points = int(len(y_coords) * density * 0.01)  # Use just a fraction of points for performance
    if num_points < 10:
        num_points = min(10, len(y_coords))  # Ensure at least some points
    
    # Randomly sample points from the mask
    indices = random.sample(range(len(y_coords)), num_points)
    points = [(x_coords[i], y_coords[i]) for i in indices]
    
    # Get available fonts
    available_fonts = [
        "arial.ttf", 
        "times.ttf", 
        "verdana.ttf", 
        "calibri.ttf",
        "segoeui.ttf",
        "georgia.ttf",
        "comic.ttf"
    ]
    
    # Try to locate fonts in common directories
    font_dirs = [
        "C:/Windows/Fonts/",
        "/usr/share/fonts/truetype/",
        "/System/Library/Fonts/"
    ]
    
    fonts = []
    for font_name in available_fonts:
        found = False
        for font_dir in font_dirs:
            font_path = os.path.join(font_dir, font_name)
            if os.path.exists(font_path):
                fonts.append(font_path)
                found = True
                break
        if not found:
            print(f"Warning: Font {font_name} not found. Skipping.")
    
    if not fonts:
        print("Error: No usable fonts found. Using default font.")
        # Try to use a default font that PIL might find
        try:
            for size in sizes:
                fonts.append(ImageFont.truetype(size=size))
        except:
            print("Error: Could not create default font.")
            return False
    
    # Prepare text wrapping
    words = text.split()
    
    # Place text at random points
    for x, y in points:
        # Randomly select appearance
        color = random.choice(colors)
        size = random.choice(sizes)
        angle = random.choice(angles)
        font_path = random.choice(fonts)
        
        try:
            # Create font
            try:
                font = ImageFont.truetype(font_path, size)
            except:
                # If specific font fails, try default
                font = ImageFont.truetype(size=size)
            
            # Choose random amount of text
            segment_length = random.randint(1, min(5, len(words)))
            start_idx = random.randint(0, len(words) - segment_length)
            text_segment = ' '.join(words[start_idx:start_idx + segment_length])
            
            # Draw the text with rotation
            if angle != 0:
                # For rotated text, we need to create a temporary image
                txt_img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
                txt_draw = ImageDraw.Draw(txt_img)
                
                # Draw on temporary image
                txt_draw.text((x, y), text_segment, fill=color, font=font)
                
                # Rotate and paste
                rotated = txt_img.rotate(angle, expand=True)
                base_img.paste(rotated, (0, 0), rotated)
            else:
                # Draw directly for non-rotated text
                draw.text((x, y), text_segment, fill=color, font=font)
        
        except Exception as e:
            print(f"Warning: Could not draw text at ({x}, {y}): {e}")
            continue
    
    # Save the result
    try:
        base_img.save(output_path)
        print(f"Text cloud saved to: {output_path}")
        return True
    except Exception as e:
        print(f"Error saving image: {e}")
        return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Generate a text cloud within a masked area')
    parser.add_argument('--mask', help='Path to the mask image')
    parser.add_argument('--text', help='Text to use in the cloud')
    parser.add_argument('--colors', help='Comma-separated list of colors in hex format')
    parser.add_argument('--sizes', help='Comma-separated list of font sizes')
    parser.add_argument('--angles', help='Comma-separated list of rotation angles')
    parser.add_argument('--bg', help='Background color in hex format')
    parser.add_argument('--density', type=float, help='Text density (0.1 to 1.0)')
    parser.add_argument('--output', help='Path to save the output image')
    
    args = parser.parse_args()
    
    # If no args provided, try to load from .env
    if not (args.mask and args.text and args.output):
        load_dotenv()
        
        # Get mask path from generated mask
        if not args.mask:
            mask_path = os.environ.get('MASK_PATH', '')
            if not mask_path:
                # Try to find the most recently created mask
                output_dir = os.environ.get('OUTPUT_DIR', '')
                if output_dir:
                    mask_files = [f for f in os.listdir(output_dir) if f.endswith('_mask.png')]
                    if mask_files:
                        # Get most recent file
                        mask_path = os.path.join(output_dir, max(mask_files, key=lambda f: os.path.getmtime(os.path.join(output_dir, f))))
            args.mask = mask_path
        
        if not args.text:
            args.text = os.environ.get('TEXT', 'Sample text for cloud generation')
        
        if not args.colors:
            args.colors = os.environ.get('TEXT_COLOR', '#FFFFFF,#FF0000,#00FF00,#0000FF')
        
        if not args.sizes:
            args.sizes = os.environ.get('TEXT_SIZES', '12,16,20,24,30')
        
        if not args.angles:
            args.angles = os.environ.get('TEXT_ANGLE', '0,45,90,-45')
        
        if not args.bg:
            args.bg = os.environ.get('BACKGROUND_COLOR', '#000000')
        
        if not args.density:
            try:
                args.density = float(os.environ.get('TEXT_DENSITY', '0.8'))
            except:
                args.density = 0.8
        
        if not args.output:
            output_prefix = os.environ.get('OUTPUT_PREFIX', 'textcloud_')
            output_dir = os.environ.get('OUTPUT_DIR', '')
            if args.mask and output_dir:
                mask_name = os.path.basename(args.mask).split('_')[0]
                args.output = os.path.join(output_dir, f"{output_prefix}{mask_name}.png")
    
    # Process args
    if not args.mask:
        print("Error: No mask path specified")
        sys.exit(1)
    
    if not args.output:
        print("Error: No output path specified")
        sys.exit(1)
    
    # Parse color list
    colors = []
    for color_hex in args.colors.split(','):
        try:
            if color_hex.startswith('#'):
                # Convert hex to RGB
                colors.append(color_hex)
            else:
                colors.append(f"#{color_hex}")
        except:
            print(f"Warning: Could not parse color {color_hex}")
    
    if not colors:
        colors = ['#FFFFFF']  # Default to white
    
    # Parse sizes
    try:
        sizes = [int(size.strip()) for size in args.sizes.split(',')]
    except:
        print("Warning: Could not parse font sizes, using defaults")
        sizes = [12, 16, 20, 24, 30]
    
    # Parse angles
    try:
        angles = [int(angle.strip()) for angle in args.angles.split(',')]
    except:
        print("Warning: Could not parse angles, using defaults")
        angles = [0, 45, 90, -45]
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    
    # Generate the text cloud
    success = generate_text_cloud(
        args.mask,
        args.text,
        colors,
        sizes,
        angles,
        args.bg,
        args.density,
        args.output
    )
    
    if success:
        print("Text cloud generation complete!")
    else:
        print("Text cloud generation failed.")
        sys.exit(1)
