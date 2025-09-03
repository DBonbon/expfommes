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
    """Creates a word cloud image based on the mask"""
    print(f"Creating text cloud using mask: {mask_path}")
    
    # Load the mask
    mask = np.array(Image.open(mask_path))
    
    # Get text settings from .env
    text = os.getenv("TEXT", "Your text here.")
    text_colors = os.getenv("TEXT_COLORS", "black,white,gray").split(',')
    background_color = os.getenv("BACKGROUND_COLOR", "transparent")
    min_font_size = int(os.getenv("MIN_FONT_SIZE", 8))
    max_font_size = int(os.getenv("MAX_FONT_SIZE", 20))
    orientation = os.getenv("TEXT_ORIENTATION", "horizontal")
    prefer_horizontal = float(os.getenv("PREFER_HORIZONTAL", 0.9))
    random_state = int(os.getenv("RANDOM_STATE", 42))
    repeat_words = int(os.getenv("REPEAT_WORDS", 200))
    
    # Create a long text by repeating the input text
    long_text = " ".join([text] * repeat_words)
    
    # Create color function for the word cloud
    def color_func(word, font_size, position, orientation, random_state=None, **kwargs):
        return text_colors[random_state.randint(0, len(text_colors))]
    
    # Create the word cloud
    wc = WordCloud(
        background_color=None if background_color == "transparent" else background_color,
        mask=mask,
        max_words=2000,
        min_font_size=min_font_size,
        max_font_size=max_font_size,
        prefer_horizontal=prefer_horizontal,
        mode="RGBA" if background_color == "transparent" else "RGB",
        random_state=random_state
    )
    
    # Generate word cloud
    wc.generate_from_text(long_text)
    
    # Apply color function
    if len(text_colors) > 1:
        wc = wc.recolor(color_func=color_func, random_state=random_state)
    
    # Save the word cloud
    base_name = os.path.basename(mask_path).split('_')[0]
    output_path = os.path.join(output_dir, f"{base_name}_text_cloud.png")
    wc.to_file(output_path)
    
    print(f"Text cloud saved to: {output_path}")
    
    # Create a composite image with the word cloud overlaid on the original image
    mask_base_dir = os.path.dirname(mask_path)
    original_image_path = os.path.join(mask_base_dir, f"{base_name}.webp")
    if not os.path.exists(original_image_path):
        original_image_path = os.path.join(mask_base_dir, f"{base_name}.png")
    
    if os.path.exists(original_image_path):
        try:
            # Load original image and word cloud
            original = cv2.imread(original_image_path)
            wordcloud = cv2.imread(output_path, cv2.IMREAD_UNCHANGED)
            
            # Resize word cloud to match original image dimensions
            wordcloud = cv2.resize(wordcloud, (original.shape[1], original.shape[0]))
            
            # Create composite image
            if wordcloud.shape[2] == 4:  # Check if word cloud has alpha channel
                # Extract the alpha channel
                alpha = wordcloud[:, :, 3] / 255.0
                
                # Create RGB channels
                for c in range(0, 3):
                    original[:, :, c] = original[:, :, c] * (1 - alpha) + wordcloud[:, :, c] * alpha
                
                composite_path = os.path.join(output_dir, f"{base_name}_composite.png")
                cv2.imwrite(composite_path, original)
                print(f"Composite image saved to: {composite_path}")
        except Exception as e:
            print(f"Error creating composite image: {e}")
    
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
