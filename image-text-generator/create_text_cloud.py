import os
import numpy as np
import cv2
from PIL import Image
from wordcloud import WordCloud, ImageColorGenerator
import matplotlib.pyplot as plt
from dotenv import load_dotenv
import argparse
import colorsys

# Load environment variables
load_dotenv()

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def get_color_function(colors_list, random_state=None):
    """Create a color function for the word cloud"""
    if not random_state:
        random_state = np.random.RandomState(42)
    
    # Convert hex colors to RGB if needed
    rgb_colors = []
    for color in colors_list:
        if color.startswith('#'):
            rgb_colors.append(hex_to_rgb(color))
        else:
            # Handle color names - this is very basic
            color_map = {
                'black': (0, 0, 0),
                'white': (255, 255, 255),
                'red': (255, 0, 0),
                'green': (0, 255, 0),
                'blue': (0, 0, 255),
                'yellow': (255, 255, 0),
                'cyan': (0, 255, 255),
                'magenta': (255, 0, 255),
                'gray': (128, 128, 128)
            }
            rgb_colors.append(color_map.get(color.lower(), (0, 0, 0)))
    
    def color_func(word, font_size, position, orientation, **kwargs):
        return rgb_colors[random_state.randint(0, len(rgb_colors))]
    
    return color_func

def create_text_cloud(mask_path, output_dir=None, show=False, interactive=False):
    """
    Create a word cloud based on a mask image
    
    Parameters:
    -----------
    mask_path : str
        Path to the mask image
    output_dir : str
        Directory to save the output image
    show : bool
        Whether to display the word cloud
    interactive : bool
        Whether to prompt for text cloud parameters
    """
    # Load the mask image
    mask = np.array(Image.open(mask_path))
    
    # Make mask binary if it's not already
    if len(mask.shape) > 2:
        # Convert to grayscale if it's a color image
        mask = cv2.cvtColor(mask, cv2.COLOR_BGR2GRAY)
    
    # Ensure mask is binary (0 or 255)
    _, mask = cv2.threshold(mask, 128, 255, cv2.THRESH_BINARY)
    
    # Get parameters from environment or interactively
    if interactive:
        print("\nText Cloud Generator - Interactive Mode")
        print("-" * 40)
        text = input("Enter text to use (will be repeated to fill the cloud): ")
        text_colors = input("Enter comma-separated colors (e.g., red,blue,#FFFFFF): ").split(',')
        bg_color = input("Enter background color (or 'transparent'): ")
        min_font = int(input("Enter minimum font size (e.g., 8): "))
        max_font = int(input("Enter maximum font size (e.g., 40): "))
        repeat = int(input("How many times to repeat the text (e.g., 200): "))
    else:
        # Get from environment variables
        text = os.getenv("TEXT", "Your text here.")
        text_colors = os.getenv("TEXT_COLORS", "black,white,gray").split(',')
        bg_color = os.getenv("BACKGROUND_COLOR", "transparent")
        min_font = int(os.getenv("MIN_FONT_SIZE", 8))
        max_font = int(os.getenv("MAX_FONT_SIZE", 20))
        repeat = int(os.getenv("REPEAT_WORDS", 200))
    
    # Create a long text by repeating
    long_text = " ".join([text] * repeat)
    
    # Create the word cloud
    wc = WordCloud(
        background_color=None if bg_color == "transparent" else bg_color,
        mask=mask,
        max_words=2000,
        min_font_size=min_font,
        max_font_size=max_font,
        prefer_horizontal=float(os.getenv("PREFER_HORIZONTAL", 0.9)),
        mode="RGBA" if bg_color == "transparent" else "RGB",
        random_state=int(os.getenv("RANDOM_STATE", 42))
    )
    
    # Generate the word cloud
    wc.generate_from_text(long_text)
    
    # Apply color function if multiple colors are specified
    if len(text_colors) > 1:
        color_func = get_color_function(text_colors, np.random.RandomState(int(os.getenv("RANDOM_STATE", 42))))
        wc = wc.recolor(color_func=color_func, random_state=int(os.getenv("RANDOM_STATE", 42)))
    
    # Create output path
    if output_dir:
        base_name = os.path.basename(mask_path).split('_')[0]
        output_path = os.path.join(output_dir, f"{base_name}_text_cloud.png")
        wc.to_file(output_path)
        print(f"Text cloud saved to: {output_path}")
    
    # Show the word cloud if requested
    if show:
        plt.figure(figsize=(10, 8))
        plt.imshow(wc, interpolation='bilinear')
        plt.axis("off")
        plt.title("Word Cloud")
        plt.show()
    
    return wc

def create_composite_image(original_image_path, text_cloud, output_path):
    """Create a composite image with the text cloud overlaid on the original image"""
    # Load original image
    original = cv2.imread(original_image_path)
    
    # Convert word cloud to numpy array with proper dimensions
    wordcloud_array = np.array(text_cloud)
    
    # Resize word cloud to match original image dimensions
    wordcloud_resized = cv2.resize(wordcloud_array, (original.shape[1], original.shape[0]))
    
    # Create composite image
    if wordcloud_resized.shape[2] == 4:  # Check if word cloud has alpha channel
        # Extract the alpha channel
        alpha = wordcloud_resized[:, :, 3] / 255.0
        
        # Create a new image with the same shape as the original
        composite = np.zeros_like(original)
        
        # Blend based on alpha channel
        for c in range(0, 3):
            composite[:, :, c] = original[:, :, c] * (1 - alpha) + wordcloud_resized[:, :, c] * alpha
        
        cv2.imwrite(output_path, composite)
        print(f"Composite image saved to: {output_path}")
    else:
        print("Error: Word cloud image doesn't have an alpha channel for proper compositing.")
    
    return output_path

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate text clouds from mask images")
    parser.add_argument("--mask", required=True, help="Path to the mask image")
    parser.add_argument("--output", help="Directory to save the output")
    parser.add_argument("--show", action="store_true", help="Show the word cloud")
    parser.add_argument("--interactive", action="store_true", help="Run in interactive mode")
    parser.add_argument("--composite", action="store_true", help="Create composite with original image")
    parser.add_argument("--original", help="Path to the original image (for composite)")
    args = parser.parse_args()
    
    # Create the text cloud
    text_cloud = create_text_cloud(args.mask, args.output, args.show, args.interactive)
    
    # Create composite if requested
    if args.composite and args.original and args.output:
        base_name = os.path.basename(args.mask).split('_')[0]
        composite_path = os.path.join(args.output, f"{base_name}_composite.png")
        create_composite_image(args.original, text_cloud, composite_path)
