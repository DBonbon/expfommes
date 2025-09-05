import cv2
import numpy as np
from PIL import Image
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from dotenv import load_dotenv
import os

load_dotenv()

def diagnose_mask_and_wordcloud():
    """Diagnose the mask and WordCloud generation issues"""
    
    # Load the mask
    mask_path = "images/pink-sllouettes_color_mask.png"
    print(f"Loading mask from: {mask_path}")
    
    mask = np.array(Image.open(mask_path))
    print(f"Original mask shape: {mask.shape}")
    print(f"Original mask unique values: {np.unique(mask)}")
    
    # Show mask info
    plt.figure(figsize=(15, 5))
    
    # Show original mask
    plt.subplot(1, 3, 1)
    plt.imshow(mask, cmap='gray')
    plt.title(f'Original Mask\nShape: {mask.shape}')
    plt.axis('off')
    
    # Convert mask to binary if needed
    if len(mask.shape) > 2:
        mask_gray = cv2.cvtColor(mask, cv2.COLOR_BGR2GRAY)
    else:
        mask_gray = mask
    
    # Ensure binary (0 or 255)
    _, mask_binary = cv2.threshold(mask_gray, 128, 255, cv2.THRESH_BINARY)
    print(f"Binary mask shape: {mask_binary.shape}")
    print(f"Binary mask unique values: {np.unique(mask_binary)}")
    print(f"White pixels (text area): {np.sum(mask_binary == 255)}")
    print(f"Black pixels (background): {np.sum(mask_binary == 0)}")
    
    # Show binary mask
    plt.subplot(1, 3, 2)
    plt.imshow(mask_binary, cmap='gray')
    plt.title(f'Binary Mask\nWhite pixels: {np.sum(mask_binary == 255)}')
    plt.axis('off')
    
    # Test WordCloud with simple text
    text = "test word repeated " * 50
    print(f"Test text length: {len(text.split())} words")
    
    try:
        # Create WordCloud with the mask
        wc = WordCloud(
            background_color=None,
            mask=mask_binary,
            max_words=100,
            min_font_size=4,
            max_font_size=50,
            mode="RGBA",
            random_state=42,
            relative_scaling=0.5,
            colormap='viridis'
        )
        
        # Generate the word cloud
        wc.generate(text)
        
        # Show the result
        plt.subplot(1, 3, 3)
        plt.imshow(wc, interpolation='bilinear')
        plt.title('WordCloud Result')
        plt.axis('off')
        
        print("WordCloud generated successfully")
        
        # Check if WordCloud has any content
        wc_array = np.array(wc)
        non_transparent = np.sum(wc_array[:,:,3] > 0) if wc_array.shape[2] == 4 else np.sum(wc_array > 0)
        print(f"WordCloud non-transparent pixels: {non_transparent}")
        
    except Exception as e:
        print(f"WordCloud generation failed: {e}")
        plt.subplot(1, 3, 3)
        plt.text(0.5, 0.5, f'Error: {str(e)}', ha='center', va='center', transform=plt.gca().transAxes)
        plt.title('WordCloud Error')
    
    plt.tight_layout()
    plt.savefig('images/output/mask_diagnosis.png', dpi=150, bbox_inches='tight')
    plt.show()
    
    # Also save individual images for closer inspection
    cv2.imwrite('images/output/mask_original.png', mask)
    cv2.imwrite('images/output/mask_binary.png', mask_binary)
    
    print("Diagnosis complete. Check images/output/ for detailed images.")

if __name__ == "__main__":
    diagnose_mask_and_wordcloud()
