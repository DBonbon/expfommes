import os
import sys
import argparse
import subprocess
import cv2
import numpy as np
from PIL import Image
from wordcloud import WordCloud, ImageColorGenerator
from dotenv import load_dotenv
import matplotlib.pyplot as plt
from pathlib import Path

# Load environment variables
load_dotenv()

def ensure_directory(directory):
    """Ensure the directory exists"""
    Path(directory).mkdir(parents=True, exist_ok=True)

def create_color_mask(image_path, output_dir, interactive=False):
    """Creates a color-based mask either interactively or using .env settings"""
    print(f"Creating color mask for image: {image_path}")
    
    if interactive:
        # Run the interactive script as a subprocess
        script_path = os.path.join(os.path.dirname(__file__), "create_color_mask.py")
        cmd = [sys.executable, script_path, "--image", image_path, "--output", output_dir]
        subprocess.run(cmd)
        
        # Return the expected output paths based on the naming convention in create_color_mask.py
        base_name = os.path.basename(image_path).split('.')[0]
        mask_path = os.path.join(output_dir, f"{base_name}_color_mask.png")
        
        if not os.path.exists(mask_path):
            print("Mask creation failed or was cancelled.")
            return None
        
        return mask_path
    else:
        # Use the .env settings to create a mask without user interaction
        img = cv2.imread(image_path)
        if img is None:
            print(f"Error: Could not load image from {image_path}")
            return None
        
        # Convert to RGB for display
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Ask user to click on the color to mask
        print("Please select a color from the image to create the mask.")
        plt.figure(figsize=(10, 8))
        plt.imshow(img_rgb)
        plt.title("Click on the color to mask, then close the window")
        plt.axis('off')
        
        # Show the image and get user's click
        points = plt.ginput(1, timeout=0)
        plt.close()
        
        if not points:
            print("No point selected.")
            return None
        
        # Get the color at the clicked point
        x, y = int(points[0][0]), int(points[0][1])
        selected_color = img_rgb[y, x]
        print(f"Selected color RGB: {selected_color}")
        
        # Get color tolerance from .env
        color_tolerance = int(os.getenv("COLOR_TOLERANCE", 30))
        
        # Create mask based on color similarity
        lower_bound = np.array([max(0, c - color_tolerance) for c in selected_color])
        upper_bound = np.array([min(255, c + color_tolerance) for c in selected_color])
        mask = cv2.inRange(img_rgb, lower_bound, upper_bound)
        
        # Save the mask
        base_name = os.path.basename(image_path).split('.')[0]
        mask_path = os.path.join(output_dir, f"{base_name}_color_mask.png")
        cv2.imwrite(mask_path, mask)
        
        # Save a preview with the mask highlighted
        masked_img = img.copy()
        mask_bgr = np.zeros_like(masked_img)
        mask_bgr[:,:,1] = mask  # Green channel
        masked_img = cv2.addWeighted(masked_img, 1, mask_bgr, 0.5, 0)
        preview_path = os.path.join(output_dir, f"{base_name}_mask_preview.png")
        cv2.imwrite(preview_path, masked_img)
        
        print(f"Mask saved to: {mask_path}")
        print(f"Preview saved to: {preview_path}")
        
        return mask_path

def create_text_cloud(mask_path, output_dir):
    """Creates a word cloud image based on the mask - CORRECTLY IMPLEMENTING THE ALGORITHM"""
    print(f"Creating text cloud using mask: {mask_path}")
    
    # **STEP 1: Load the mask (created on original image for accuracy)**
    mask = np.array(Image.open(mask_path))
    original_mask_shape = mask.shape
    
    # Convert to grayscale if it's a color image
    if len(mask.shape) > 2:
        mask = cv2.cvtColor(mask, cv2.COLOR_BGR2GRAY)
    
    # Ensure mask is binary (0 or 255)
    _, mask = cv2.threshold(mask, 128, 255, cv2.THRESH_BINARY)
    
    # **STEP 2: Scale BOTH image and mask to standard dimensions**
    use_standard_sizing = os.getenv("USE_STANDARD_SIZING", "true").lower() == "true"
    if use_standard_sizing:
        standard_width = int(os.getenv("STANDARD_WIDTH", 1200))
        standard_height = int(os.getenv("STANDARD_HEIGHT", 800))
        
        print(f"STEP 2: Scaling mask from {mask.shape[1]}x{mask.shape[0]} to {standard_width}x{standard_height}")
        
        # Scale mask to standard size using NEAREST interpolation to preserve binary values
        mask_scaled = cv2.resize(mask, (standard_width, standard_height), interpolation=cv2.INTER_NEAREST)
        
        # Ensure it's still binary after scaling
        _, mask_scaled = cv2.threshold(mask_scaled, 128, 255, cv2.THRESH_BINARY)
        
        # Load and scale the ORIGINAL IMAGE too (this was missing!)
        mask_base_dir = os.path.dirname(mask_path)
        base_name = os.path.basename(mask_path).split('_')[0]
        
        # Try different file extensions and directories
        possible_extensions = ['.webp', '.png', '.jpg', '.jpeg']
        possible_dirs = [mask_base_dir, os.path.dirname(mask_base_dir)]  # Check current and parent dirs
        original_image_path = None
        
        for directory in possible_dirs:
            for ext in possible_extensions:
                test_path = os.path.join(directory, f"{base_name}{ext}")
                if os.path.exists(test_path):
                    original_image_path = test_path
                    break
            if original_image_path:
                break
        
        if original_image_path:
            original_image = cv2.imread(original_image_path)
            if original_image is not None:
                print(f"STEP 2: Found and scaling original image: {original_image_path}")
                print(f"Scaling from {original_image.shape[1]}x{original_image.shape[0]} to {standard_width}x{standard_height}")
                original_image_scaled = cv2.resize(original_image, (standard_width, standard_height))
            else:
                print("Warning: Could not load original image for scaling")
                original_image_scaled = None
        else:
            print(f"Warning: Original image not found. Searched for {base_name} with extensions {possible_extensions} in {possible_dirs}")
            original_image_scaled = None
        
        # Update dimensions for WordCloud
        wc_width, wc_height = standard_width, standard_height
        working_mask = mask_scaled
    else:
        # Use original dimensions (not recommended)
        wc_width, wc_height = mask.shape[1], mask.shape[0]
        working_mask = mask
        original_image_scaled = None
    
    # **CRITICAL FIX: WordCloud places text in BLACK areas (0), not WHITE areas (255)**
    mask_inverted = 255 - working_mask  # Invert: white becomes black, black becomes white
    
    print(f"STEP 2 COMPLETE: Working dimensions: {wc_width}x{wc_height}")
    print(f"Original mask shape: {original_mask_shape}, working mask shape: {working_mask.shape}")
    print(f"Text will be placed in {np.sum(mask_inverted == 0)} pixels (originally white areas)")
    
    # Get text settings from .env
    text = os.getenv("TEXT", "Your text here.")
    text_colors = os.getenv("TEXT_COLORS", "black,white,gray").split(',')
    text_colors = [color.strip() for color in text_colors]  # Remove whitespace
    background_color = os.getenv("BACKGROUND_COLOR", "transparent")
    min_font_size = int(os.getenv("MIN_FONT_SIZE", 4))
    max_font_size = int(os.getenv("MAX_FONT_SIZE", 30))
    max_words = int(os.getenv("MAX_WORDS", 500))  # NEW: Maximum words parameter
    prefer_horizontal = float(os.getenv("PREFER_HORIZONTAL", 0.7))
    random_state = int(os.getenv("RANDOM_STATE", 42))
    repeat_words = int(os.getenv("REPEAT_WORDS", 200))
    
    print(f"STEP 3: Generating WordCloud with {max_words} max words")
    print(f"Text: {text}")
    print(f"Colors: {text_colors}")
    print(f"Font size range: {min_font_size}-{max_font_size}")
    
    # Create a long text by repeating the input text
    long_text = " ".join([text] * repeat_words)
    
    # **FIX #1: Improved color function**
    def color_func(word, font_size, position, orientation, random_state=None, **kwargs):
        if random_state is None:
            return text_colors[0]
        return text_colors[random_state.randint(0, len(text_colors))]
    
    # **STEP 3: Create the word cloud at standard dimensions**
    wc = WordCloud(
        background_color=None if background_color == "transparent" else background_color,
        mask=mask_inverted,  # **CRITICAL FIX: Use inverted mask**
        max_words=max_words,  # **NEW: Use MAX_WORDS from .env**
        min_font_size=min_font_size,
        max_font_size=max_font_size,
        prefer_horizontal=prefer_horizontal,
        mode="RGBA" if background_color == "transparent" else "RGB",
        random_state=random_state,
        width=wc_width,  # **STANDARD DIMENSIONS**
        height=wc_height,
        relative_scaling=0.5,  # **NEW: Better word scaling**
        collocations=False  # **NEW: Avoid word pairs**
    )
    
    # Generate word cloud
    wc.generate_from_text(long_text)
    
    # Apply color function
    if len(text_colors) > 1:
        wc = wc.recolor(color_func=color_func, random_state=random_state)
    
    # **FIX #3: Save to correct output directory**
    base_name = os.path.basename(mask_path).split('_')[0]
    output_path = os.path.join(output_dir, f"{base_name}_text_cloud.png")
    wc.to_file(output_path)
    
    print(f"Text cloud saved to: {output_path}")
    
    # **STEP 4: Create composite image at STANDARD DIMENSIONS (no scaling back!)**
    if original_image_scaled is not None:
        try:
            print(f"STEP 4: Creating composite at standard dimensions {wc_width}x{wc_height}")
            
            # Convert WordCloud to numpy array
            wordcloud_array = np.array(wc.to_image())
            
            # **CRITICAL FIX: NO SCALING BACK! Keep at standard dimensions**
            print(f"WordCloud dimensions: {wordcloud_array.shape[1]}x{wordcloud_array.shape[0]}")
            print(f"Original image scaled dimensions: {original_image_scaled.shape[1]}x{original_image_scaled.shape[0]}")
            
            # Ensure dimensions match (they should already)
            if wordcloud_array.shape[:2] != original_image_scaled.shape[:2]:
                print("Warning: Dimension mismatch, adjusting...")
                wordcloud_array = cv2.resize(wordcloud_array, (original_image_scaled.shape[1], original_image_scaled.shape[0]))
            
            # Create composite image at STANDARD DIMENSIONS
            if wordcloud_array.shape[2] == 4:  # RGBA WordCloud
                # Extract the alpha channel
                alpha = wordcloud_array[:, :, 3] / 255.0
                alpha = np.expand_dims(alpha, axis=2)
                
                # Create RGB version of wordcloud
                wordcloud_rgb = wordcloud_array[:, :, :3]
                wordcloud_bgr = cv2.cvtColor(wordcloud_rgb, cv2.COLOR_RGB2BGR)
                
                # Blend based on alpha channel
                composite = original_image_scaled.astype(float) * (1 - alpha) + wordcloud_bgr.astype(float) * alpha
                composite = composite.astype(np.uint8)
            else:
                # Simple overlay without alpha
                composite = original_image_scaled
            
            composite_path = os.path.join(output_dir, f"{base_name}_composite.png")
            cv2.imwrite(composite_path, composite)
            print(f"STEP 4 COMPLETE: Composite image saved at {wc_width}x{wc_height} to: {composite_path}")
            
        except Exception as e:
            print(f"Error creating composite image: {e}")
            import traceback
            traceback.print_exc()
    else:
        print(f"Cannot create composite: Original image not available")
    
    return output_path

def main():
    parser = argparse.ArgumentParser(description="Image Text Generator - Create text clouds in masked areas of images")
    parser.add_argument("--interactive", action="store_true", help="Run in interactive mode")
    parser.add_argument("--skip-mask", action="store_true", help="Skip mask creation and use existing mask")
    parser.add_argument("--mask-path", type=str, help="Path to existing mask (if --skip-mask is used)")
    args = parser.parse_args()
    
    # Load paths from .env
    input_image = os.getenv("INPUT_IMAGE")
    output_dir = os.getenv("OUTPUT_DIR")
    
    # Ensure output directory exists
    ensure_directory(output_dir)
    
    # Create mask if not skipped
    mask_path = args.mask_path
    if not args.skip_mask or not mask_path:
        mask_path = create_color_mask(input_image, output_dir, args.interactive)
        if not mask_path:
            print("Mask creation failed. Exiting.")
            sys.exit(1)
    else:
        if not os.path.exists(mask_path):
            print(f"Specified mask path does not exist: {mask_path}")
            sys.exit(1)
        print(f"Using existing mask: {mask_path}")
    
    # Create text cloud
    text_cloud_path = create_text_cloud(mask_path, output_dir)
    
    print("Process completed successfully.")
    print(f"Results saved to: {output_dir}")

if __name__ == "__main__":
    main()
