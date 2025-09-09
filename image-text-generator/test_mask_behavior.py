import numpy as np
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from PIL import Image

def test_wordcloud_mask_behavior():
    """Test how WordCloud interprets mask values - white vs black for text placement"""
    
    # Create a simple test mask - small image for clear results
    test_size = (100, 200)  # height, width
    
    # Test 1: White center, black border
    mask_white_center = np.zeros(test_size, dtype=np.uint8)
    mask_white_center[25:75, 50:150] = 255  # White rectangle in center
    
    # Test 2: Black center, white border  
    mask_black_center = np.ones(test_size, dtype=np.uint8) * 255
    mask_black_center[25:75, 50:150] = 0  # Black rectangle in center
    
    # Simple test text
    text = "TEST WORD " * 20
    
    print("Testing WordCloud mask behavior...")
    print("=" * 50)
    
    # Test with white center mask
    print("Test 1: White center (255), black border (0)")
    try:
        wc1 = WordCloud(
            width=200, height=100,
            background_color=None,
            mask=mask_white_center,
            max_words=50,
            min_font_size=8,
            max_font_size=20,
            mode="RGBA",
            random_state=42
        ).generate(text)
        
        wc1_array = np.array(wc1)
        non_transparent_pixels = np.sum(wc1_array[:,:,3] > 0)
        print(f"   Generated {non_transparent_pixels} non-transparent pixels")
        
        # Check where text appeared
        text_locations = np.where(wc1_array[:,:,3] > 0)
        if len(text_locations[0]) > 0:
            min_y, max_y = np.min(text_locations[0]), np.max(text_locations[0])
            min_x, max_x = np.min(text_locations[1]), np.max(text_locations[1])
            print(f"   Text appeared in area: y={min_y}-{max_y}, x={min_x}-{max_x}")
            
            # Check if text is in the white area (25:75, 50:150)
            in_white_area = np.any((text_locations[0] >= 25) & (text_locations[0] <= 75) & 
                                 (text_locations[1] >= 50) & (text_locations[1] <= 150))
            print(f"   Text in WHITE area: {in_white_area}")
        
    except Exception as e:
        print(f"   ERROR: {e}")
    
    print()
    
    # Test with black center mask
    print("Test 2: Black center (0), white border (255)")
    try:
        wc2 = WordCloud(
            width=200, height=100,
            background_color=None,
            mask=mask_black_center,
            max_words=50,
            min_font_size=8,
            max_font_size=20,
            mode="RGBA",
            random_state=42
        ).generate(text)
        
        wc2_array = np.array(wc2)
        non_transparent_pixels = np.sum(wc2_array[:,:,3] > 0)
        print(f"   Generated {non_transparent_pixels} non-transparent pixels")
        
        # Check where text appeared
        text_locations = np.where(wc2_array[:,:,3] > 0)
        if len(text_locations[0]) > 0:
            min_y, max_y = np.min(text_locations[0]), np.max(text_locations[0])
            min_x, max_x = np.min(text_locations[1]), np.max(text_locations[1])
            print(f"   Text appeared in area: y={min_y}-{max_y}, x={min_x}-{max_x}")
            
            # Check if text is in the black area (25:75, 50:150)
            in_black_area = np.any((text_locations[0] >= 25) & (text_locations[0] <= 75) & 
                                 (text_locations[1] >= 50) & (text_locations[1] <= 150))
            print(f"   Text in BLACK area: {in_black_area}")
            
            # Check if text is in the white border area
            in_white_border = np.any(((text_locations[0] < 25) | (text_locations[0] > 75) | 
                                    (text_locations[1] < 50) | (text_locations[1] > 150)))
            print(f"   Text in WHITE border: {in_white_border}")
        
    except Exception as e:
        print(f"   ERROR: {e}")
    
    print()
    print("=" * 50)
    
    # Visual comparison
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    # Row 1: White center test
    axes[0,0].imshow(mask_white_center, cmap='gray')
    axes[0,0].set_title('Mask: White Center')
    axes[0,0].axis('off')
    
    if 'wc1' in locals():
        axes[0,1].imshow(wc1, interpolation='bilinear')
        axes[0,1].set_title('WordCloud Result')
        axes[0,1].axis('off')
        
        # Overlay to show relationship
        overlay1 = np.zeros((100, 200, 3), dtype=np.uint8)
        overlay1[:,:,0] = mask_white_center  # Red for mask
        wc1_gray = np.mean(np.array(wc1)[:,:,:3], axis=2)
        overlay1[:,:,1] = (wc1_gray > 0).astype(np.uint8) * 255  # Green for text
        axes[0,2].imshow(overlay1)
        axes[0,2].set_title('Overlay: Red=Mask, Green=Text')
        axes[0,2].axis('off')
    
    # Row 2: Black center test
    axes[1,0].imshow(mask_black_center, cmap='gray')
    axes[1,0].set_title('Mask: Black Center')
    axes[1,0].axis('off')
    
    if 'wc2' in locals():
        axes[1,1].imshow(wc2, interpolation='bilinear')
        axes[1,1].set_title('WordCloud Result')
        axes[1,1].axis('off')
        
        # Overlay to show relationship
        overlay2 = np.zeros((100, 200, 3), dtype=np.uint8)
        overlay2[:,:,0] = mask_black_center  # Red for mask
        wc2_gray = np.mean(np.array(wc2)[:,:,:3], axis=2)
        overlay2[:,:,1] = (wc2_gray > 0).astype(np.uint8) * 255  # Green for text
        axes[1,2].imshow(overlay2)
        axes[1,2].set_title('Overlay: Red=Mask, Green=Text')
        axes[1,2].axis('off')
    
    plt.tight_layout()
    plt.savefig('images/output/wordcloud_mask_test.png', dpi=150, bbox_inches='tight')
    plt.show()
    
    print("CONCLUSION:")
    print("If text appears in WHITE areas (255), WordCloud uses white for text placement")
    print("If text appears in BLACK areas (0), WordCloud uses black for text placement")
    print("Check the visual results in images/output/wordcloud_mask_test.png")

if __name__ == "__main__":
    test_wordcloud_mask_behavior()
