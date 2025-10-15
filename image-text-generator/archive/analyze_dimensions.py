import cv2
import numpy as np
from PIL import Image
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from dotenv import load_dotenv
import os

load_dotenv()

def analyze_wordcloud_dimensions():
    """Analyze what dimensions WordCloud actually uses vs our image dimensions"""
    
    # Load our mask
    mask = np.array(Image.open('images/pink-sllouettes_color_mask.png'))
    mask_inverted = 255 - mask  # Invert for WordCloud
    
    print("=== IMAGE DIMENSION ANALYSIS ===")
    print(f"Original image dimensions: {mask.shape} (H x W)")
    print(f"Mask area (white pixels): {np.sum(mask == 255)} pixels")
    
    # Create WordCloud with our current settings
    text = os.getenv("TEXT", "test word") * 50
    
    # Test different WordCloud configurations
    configs = [
        {"name": "Current Config", "width": mask.shape[1], "height": mask.shape[0], "max_font_size": 20},
        {"name": "Default WordCloud", "width": 400, "height": 200, "max_font_size": 100},
        {"name": "Large Standard", "width": 1920, "height": 1080, "max_font_size": 80},
        {"name": "Medium Standard", "width": 1200, "height": 800, "max_font_size": 60},
        {"name": "Small Standard", "width": 800, "height": 600, "max_font_size": 40},
    ]
    
    results = []
    
    for config in configs:
        print(f"\n--- {config['name']} ---")
        print(f"WordCloud size: {config['width']} x {config['height']}")
        print(f"Max font size: {config['max_font_size']}")
        
        try:
            # Scale mask to match WordCloud dimensions if different
            if config['width'] != mask.shape[1] or config['height'] != mask.shape[0]:
                mask_scaled = cv2.resize(mask_inverted, (config['width'], config['height']))
            else:
                mask_scaled = mask_inverted
            
            wc = WordCloud(
                width=config['width'],
                height=config['height'],
                background_color=None,
                mask=mask_scaled,
                max_words=100,
                min_font_size=4,
                max_font_size=config['max_font_size'],
                mode="RGBA",
                random_state=42
            ).generate(text)
            
            # Analyze the result
            wc_array = np.array(wc)
            text_pixels = np.sum(wc_array[:,:,3] > 0)
            
            # Count words/text elements
            # Simple heuristic: count connected components of text
            alpha = wc_array[:,:,3]
            alpha_binary = (alpha > 0).astype(np.uint8)
            contours, _ = cv2.findContours(alpha_binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            word_count_estimate = len(contours)
            
            print(f"Text pixels: {text_pixels}")
            print(f"Estimated word/text elements: {word_count_estimate}")
            
            # Calculate text density
            mask_area = np.sum(mask_scaled == 0)  # Black areas where text can go
            text_density = text_pixels / mask_area if mask_area > 0 else 0
            print(f"Text density: {text_density:.3f}")
            
            results.append({
                'name': config['name'],
                'dimensions': f"{config['width']}x{config['height']}",
                'text_pixels': text_pixels,
                'word_count': word_count_estimate,
                'text_density': text_density,
                'wordcloud': wc
            })
            
        except Exception as e:
            print(f"Error: {e}")
            results.append({
                'name': config['name'],
                'error': str(e)
            })
    
    # Visual comparison
    valid_results = [r for r in results if 'wordcloud' in r]
    if valid_results:
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        axes = axes.flatten()
        
        for i, result in enumerate(valid_results[:6]):
            if i < len(axes):
                axes[i].imshow(result['wordcloud'], interpolation='bilinear')
                axes[i].set_title(f"{result['name']}\n{result['dimensions']}\n{result['word_count']} elements")
                axes[i].axis('off')
        
        # Hide unused subplots
        for i in range(len(valid_results), len(axes)):
            axes[i].axis('off')
        
        plt.tight_layout()
        plt.savefig('images/output/wordcloud_dimension_analysis.png', dpi=150, bbox_inches='tight')
        plt.show()
    
    print("\n=== SUMMARY ===")
    for result in results:
        if 'wordcloud' in result:
            print(f"{result['name']}: {result['word_count']} elements, density {result['text_density']:.3f}")
    
    print("\n=== RECOMMENDATIONS ===")
    print("1. Larger WordCloud dimensions = more words fit")
    print("2. Lower max_font_size = more words fit")
    print("3. Consider scaling input image to standard size before processing")
    
    return results

def propose_standard_sizing():
    """Propose a standard sizing approach"""
    
    print("\n=== PROPOSED STANDARD SIZING SOLUTION ===")
    
    # Common web/display standards
    standards = {
        "HD": (1280, 720),
        "Full HD": (1920, 1080), 
        "4K": (3840, 2160),
        "Instagram Square": (1080, 1080),
        "Instagram Story": (1080, 1920),
        "Web Standard": (1200, 800)
    }
    
    current_size = (480, 253)  # W x H
    
    print(f"Current image size: {current_size[0]} x {current_size[1]}")
    print("\nStandard sizes to consider:")
    
    for name, (w, h) in standards.items():
        scale_factor = min(w/current_size[0], h/current_size[1])
        new_w = int(current_size[0] * scale_factor)
        new_h = int(current_size[1] * scale_factor)
        print(f"{name}: {w}x{h} -> scaled to {new_w}x{new_h} (scale: {scale_factor:.2f}x)")
    
    print("\nRecommendation: Use 'Web Standard' (1200x800) as default")
    print("- Good balance between quality and performance")
    print("- Suitable for web display")
    print("- Allows for detailed text without being too large")

if __name__ == "__main__":
    results = analyze_wordcloud_dimensions()
    propose_standard_sizing()
