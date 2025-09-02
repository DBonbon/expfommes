import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
import argparse

def create_polygon_mask(image_path, output_dir):
    """
    Creates a mask by placing points to form a polygon
    """
    # Load the image
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not load image from {image_path}")
        return
    
    # Create a copy for drawing
    drawing_img = img.copy()
    height, width = img.shape[:2]
    mask = np.zeros((height, width), dtype=np.uint8)
    
    # Points for the polygon
    points = []
    
    def click_event(event, x, y, flags, param):
        nonlocal points, drawing_img
        
        if event == cv2.EVENT_LBUTTONDOWN:
            # Add point to list
            points.append((x, y))
            
            # Draw the point
            cv2.circle(drawing_img, (x, y), 5, (0, 255, 0), -1)
            
            # If we have more than one point, draw a line connecting the last two points
            if len(points) > 1:
                cv2.line(drawing_img, points[-2], points[-1], (0, 255, 0), 2)
            
            # If we have more than two points, also show a preview line to the first point
            if len(points) > 2:
                preview_img = drawing_img.copy()
                cv2.line(preview_img, points[-1], points[0], (0, 255, 0), 2, cv2.LINE_AA)
                cv2.imshow(window_name, preview_img)
            else:
                cv2.imshow(window_name, drawing_img)
    
    # Set up the window and callback
    window_name = "Click to place points for mask polygon (press 'c' to complete, 'r' to reset)"
    cv2.namedWindow(window_name)
    cv2.setMouseCallback(window_name, click_event)
    
    print("Instructions:")
    print("1. Click to place points around the overlapping faces")
    print("2. Press 'c' to complete the polygon and create mask")
    print("3. Press 'r' to reset and start over")
    print("4. Press 'q' to quit without saving")
    
    # Main drawing loop
    while True:
        # Show the current state
        cv2.imshow(window_name, drawing_img)
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('c') and len(points) > 2:
            # Complete the polygon
            points_array = np.array(points, dtype=np.int32)
            
            # Draw the final polygon on the mask
            cv2.fillPoly(mask, [points_array], 255)
            
            # Show the completed mask
            mask_display = drawing_img.copy()
            mask_overlay = np.zeros_like(mask_display)
            mask_overlay[mask == 255] = [0, 255, 0]  # Green color
            mask_display = cv2.addWeighted(mask_display, 1, mask_overlay, 0.5, 0)
            
            cv2.imshow("Completed Mask (press any key to save)", mask_display)
            cv2.waitKey(0)
            break
            
        elif key == ord('r'):
            # Reset
            drawing_img = img.copy()
            mask = np.zeros((height, width), dtype=np.uint8)
            points = []
            
        elif key == ord('q'):
            # Quit without saving
            cv2.destroyAllWindows()
            return None, None
    
    cv2.destroyAllWindows()
    
    # Generate file names
    base_name = os.path.basename(image_path).split('.')[0]
    mask_path = os.path.join(output_dir, f"{base_name}_polygon_mask.png")
    masked_img_path = os.path.join(output_dir, f"{base_name}_masked.png")
    extracted_path = os.path.join(output_dir, f"{base_name}_extracted.png")
    removed_path = os.path.join(output_dir, f"{base_name}_removed.png")
    
    # Save the mask
    cv2.imwrite(mask_path, mask)
    
    # Apply mask to original image to highlight the selection
    masked_img = img.copy()
    mask_overlay = np.zeros_like(masked_img)
    mask_overlay[mask == 255] = [0, 255, 0]  # Green color
    masked_img = cv2.addWeighted(masked_img, 1, mask_overlay, 0.5, 0)
    cv2.imwrite(masked_img_path, masked_img)
    
    # Create extracted version (just the mask area)
    extracted = img.copy()
    extracted[mask == 0] = [0, 0, 0]  # Black out non-mask areas
    cv2.imwrite(extracted_path, extracted)
    
    # Create removed version (without the mask area)
    removed = img.copy()
    removed[mask == 255] = [0, 0, 0]  # Black out mask area
    cv2.imwrite(removed_path, removed)
    
    print(f"Mask saved to: {mask_path}")
    print(f"Masked image (with overlay) saved to: {masked_img_path}")
    print(f"Extracted region saved to: {extracted_path}")
    print(f"Image with region removed saved to: {removed_path}")
    
    return mask_path, masked_img_path, extracted_path, removed_path

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Create polygon mask for image')
    parser.add_argument('--image', default=r"c:\Users\yrfri\pycharmProjects\fommes\image-text-generator\images\pink-sllouettes.webp",
                        help='Path to the input image')
    parser.add_argument('--output', default=r"c:\Users\yrfri\pycharmProjects\fommes\image-text-generator\images",
                        help='Directory to save output files')
    
    args = parser.parse_args()
    
    # Ensure output directory exists
    os.makedirs(args.output, exist_ok=True)
    
    print("Creating polygon mask...")
    mask_path, masked_img_path, extracted_path, removed_path = create_polygon_mask(args.image, args.output)
