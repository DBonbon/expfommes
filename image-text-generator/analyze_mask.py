import cv2
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

def analyze_mask(mask_path):
    """Analyze the mask to understand its format and properties"""
    print(f"Analyzing mask: {mask_path}")
    
    # Load with PIL
    mask_pil = np.array(Image.open(mask_path))
    print(f"PIL - Shape: {mask_pil.shape}, dtype: {mask_pil.dtype}")
    print(f"PIL - Min: {mask_pil.min()}, Max: {mask_pil.max()}")
    print(f"PIL - Unique values: {np.unique(mask_pil)}")
    
    # Load with OpenCV
    mask_cv = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    print(f"OpenCV - Shape: {mask_cv.shape}, dtype: {mask_cv.dtype}")
    print(f"OpenCV - Min: {mask_cv.min()}, Max: {mask_cv.max()}")
    print(f"OpenCV - Unique values: {np.unique(mask_cv)}")
    
    # Count white vs black pixels
    if len(mask_cv.shape) == 2:
        white_pixels = np.sum(mask_cv > 128)
        black_pixels = np.sum(mask_cv <= 128)
        total_pixels = mask_cv.shape[0] * mask_cv.shape[1]
        
        print(f"White pixels (>128): {white_pixels} ({white_pixels/total_pixels*100:.1f}%)")
        print(f"Black pixels (<=128): {black_pixels} ({black_pixels/total_pixels*100:.1f}%)")
    
    # Display the mask
    plt.figure(figsize=(10, 5))
    
    plt.subplot(1, 2, 1)
    if len(mask_pil.shape) > 2:
        plt.imshow(mask_pil)
    else:
        plt.imshow(mask_pil, cmap='gray')
    plt.title('Original Mask (PIL)')
    plt.axis('off')
    
    plt.subplot(1, 2, 2)
    plt.imshow(mask_cv, cmap='gray')
    plt.title('Mask (OpenCV Grayscale)')
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    mask_path = "images/pink-sllouettes_color_mask.png"
    analyze_mask(mask_path)
