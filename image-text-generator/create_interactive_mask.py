import cv2
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import os
import argparse

def create_interactive_mask(image_path, output_dir):
    """
    Creates a mask for the image using interactive drawing
    """
    # Load the image
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not load image from {image_path}")
        return
    
    # Create a copy for drawing
    drawing_img = img.copy()
    mask = np.zeros((img.shape[0], img.shape[1]), dtype=np.uint8)
    
    # Variables for drawing
    drawing = False
    ix, iy = -1, -1
    
    def draw_shape(event, x, y, flags, param):
        nonlocal drawing, ix, iy, drawing_img, mask, img
        
        if event == cv2.EVENT_LBUTTONDOWN:
            drawing = True
            ix, iy = x, y
        
        elif event == cv2.EVENT_MOUSEMOVE:
            if drawing:
                drawing_img = img.copy()
                cv2.circle(drawing_img, (x, y), 5, (0, 255, 0), -1)
                cv2.line(drawing_img, (ix, iy), (x, y), (0, 255, 0), 2)
                cv2.circle(mask, (x, y), 5, 255, -1)
                cv2.line(mask, (ix, iy), (x, y), 255, 2)
                ix, iy = x, y
        
        elif event == cv2.EVENT_LBUTTONUP:
            drawing = False
            cv2.line(drawing_img, (ix, iy), (x, y), (0, 255, 0), 2)
            cv2.line(mask, (ix, iy), (x, y), 255, 2)
    
    # Set up the window and callback
    window_name = "Draw the mask for overlapping faces (press 'q' when done)"
    cv2.namedWindow(window_name)
    cv2.setMouseCallback(window_name, draw_shape)
    
    print("Instructions:")
    print("1. Draw around the overlapping faces area")
    print("2. Press 'q' to save and quit")
    print("3. Press 'r' to reset and start over")
    
    # Main drawing loop
    while True:
        cv2.imshow(window_name, drawing_img)
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q'):
            break
        elif key == ord('r'):
            drawing_img = img.copy()
            mask = np.zeros((img.shape[0], img.shape[1]), dtype=np.uint8)
    
    cv2.destroyAllWindows()
    
    # Fill the mask to ensure it's solid
    # Find contours in the mask
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Fill the contours
    filled_mask = np.zeros_like(mask)
    cv2.drawContours(filled_mask, contours, -1, 255, -1)
    
    # Generate file names
    base_name = os.path.basename(image_path).split('.')[0]
    mask_path = os.path.join(output_dir, f"{base_name}_manual_mask.png")
    masked_img_path = os.path.join(output_dir, f"{base_name}_manually_masked.png")
    
    # Save the mask
    cv2.imwrite(mask_path, filled_mask)
    
    # Convert to RGB for display
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Apply mask to original image
    mask_rgb = np.zeros_like(img)
    mask_rgb[:,:,1] = filled_mask  # Green channel
    
    # Blend the images for visualization
    alpha = 0.5
    masked_img = cv2.addWeighted(img, 1, mask_rgb, alpha, 0)
    
    # Save the masked image
    cv2.imwrite(masked_img_path, masked_img)
    
    # Display results
    plt.figure(figsize=(15, 5))
    
    plt.subplot(1, 3, 1)
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.title('Original Image')
    plt.axis('off')
    
    plt.subplot(1, 3, 2)
    plt.imshow(filled_mask, cmap='gray')
    plt.title('Mask')
    plt.axis('off')
    
    plt.subplot(1, 3, 3)
    plt.imshow(cv2.cvtColor(masked_img, cv2.COLOR_BGR2RGB))
    plt.title('Masked Image')
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()
    
    print(f"Mask saved to: {mask_path}")
    print(f"Masked image saved to: {masked_img_path}")
    
    return mask_path, masked_img_path

def extract_masked_region(image_path, mask_path, output_dir):
    """
    Extracts the region defined by the mask from the image
    """
    # Load the image and mask
    img = cv2.imread(image_path)
    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    
    if img is None or mask is None:
        print(f"Error: Could not load image or mask")
        return
    
    # Apply mask to image
    masked_img = cv2.bitwise_and(img, img, mask=mask)
    
    # Generate file name
    base_name = os.path.basename(image_path).split('.')[0]
    extracted_path = os.path.join(output_dir, f"{base_name}_extracted.png")
    
    # Save the extracted region
    cv2.imwrite(extracted_path, masked_img)
    
    print(f"Extracted region saved to: {extracted_path}")
    
    return extracted_path

def remove_masked_region(image_path, mask_path, output_dir):
    """
    Removes the region defined by the mask from the image
    """
    # Load the image and mask
    img = cv2.imread(image_path)
    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    
    if img is None or mask is None:
        print(f"Error: Could not load image or mask")
        return
    
    # Invert mask to get the area to keep
    inverted_mask = cv2.bitwise_not(mask)
    
    # Apply inverted mask to image
    result = cv2.bitwise_and(img, img, mask=inverted_mask)
    
    # Generate file name
    base_name = os.path.basename(image_path).split('.')[0]
    removed_path = os.path.join(output_dir, f"{base_name}_removed.png")
    
    # Save the result
    cv2.imwrite(removed_path, result)
    
    print(f"Image with region removed saved to: {removed_path}")
    
    return removed_path

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Create and apply masks to images')
    parser.add_argument('--image', default=r"c:\Users\yrfri\pycharmProjects\fommes\image-text-generator\images\pink-sllouettes.webp",
                        help='Path to the input image')
    parser.add_argument('--output', default=r"c:\Users\yrfri\pycharmProjects\fommes\image-text-generator\images",
                        help='Directory to save output files')
    parser.add_argument('--action', choices=['create_mask', 'extract', 'remove'], default='create_mask',
                        help='Action to perform')
    parser.add_argument('--mask', help='Path to existing mask file (for extract/remove actions)')
    
    args = parser.parse_args()
    
    # Ensure output directory exists
    os.makedirs(args.output, exist_ok=True)
    
    if args.action == 'create_mask':
        print("Creating interactive mask...")
        mask_path, masked_img_path = create_interactive_mask(args.image, args.output)
    
    elif args.action == 'extract':
        if not args.mask:
            print("Error: Mask path required for extract action")
        else:
            extract_masked_region(args.image, args.mask, args.output)
    
    elif args.action == 'remove':
        if not args.mask:
            print("Error: Mask path required for remove action")
        else:
            remove_masked_region(args.image, args.mask, args.output)
