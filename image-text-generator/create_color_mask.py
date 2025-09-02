import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
import argparse

def create_color_based_mask(image_path, output_dir):
    """
    Creates a mask based on color selection within a rectangle
    """
    # Load the image
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not load image from {image_path}")
        return
    
    # Convert to RGB for display and selection
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Variables for rectangle selection
    x_start, y_start = -1, -1
    x_end, y_end = -1, -1
    selecting = False
    selection_complete = False
    
    # Variables for color selection
    selected_color = None
    color_tolerance = 30  # Default color tolerance
    mask = None
    
    # Make a copy for drawing
    display_img = img_rgb.copy()
    
    def draw_rectangle(event, x, y, flags, param):
        nonlocal x_start, y_start, x_end, y_end, selecting, selection_complete, display_img, img_rgb, selected_color, mask
        
        # Handle rectangle selection
        if not selection_complete:
            if event == cv2.EVENT_LBUTTONDOWN:
                selecting = True
                x_start, y_start = x, y
                x_end, y_end = x, y
            
            elif event == cv2.EVENT_MOUSEMOVE and selecting:
                display_img = img_rgb.copy()
                x_end, y_end = x, y
                cv2.rectangle(display_img, (x_start, y_start), (x_end, y_end), (0, 255, 0), 2)
            
            elif event == cv2.EVENT_LBUTTONUP:
                selecting = False
                x_end, y_end = x, y
                # Ensure rectangle coordinates are properly ordered
                x_start, x_end = min(x_start, x_end), max(x_start, x_end)
                y_start, y_end = min(y_start, y_end), max(y_start, y_end)
                
                if x_end - x_start > 10 and y_end - y_start > 10:  # Ensure reasonable rectangle size
                    selection_complete = True
                    cv2.rectangle(display_img, (x_start, y_start), (x_end, y_end), (0, 255, 0), 2)
                    print("Rectangle selected. Click inside the rectangle to pick a color.")
        
        # Handle color selection after rectangle is drawn
        elif selection_complete and selected_color is None:
            if event == cv2.EVENT_LBUTTONDOWN:
                # Check if click is inside rectangle
                if x_start <= x <= x_end and y_start <= y <= y_end:
                    # Get the color at the clicked point
                    selected_color = img_rgb[y, x]
                    print(f"Selected color RGB: {selected_color}")
                    
                    # Create mask based on color similarity
                    lower_bound = np.array([max(0, c - color_tolerance) for c in selected_color])
                    upper_bound = np.array([min(255, c + color_tolerance) for c in selected_color])
                    
                    # Create mask initially within the selected rectangle only
                    mask = np.zeros(img_rgb.shape[:2], dtype=np.uint8)
                    roi = img_rgb[y_start:y_end, x_start:x_end]
                    roi_mask = cv2.inRange(roi, lower_bound, upper_bound)
                    mask[y_start:y_end, x_start:x_end] = roi_mask
                    
                    # Apply mask to display image for preview
                    display_img = img_rgb.copy()
                    display_img[mask == 255] = [0, 255, 0]  # Highlight in green
                    
                    print(f"Color mask created with tolerance {color_tolerance}")
                    print("Press '+' to increase color tolerance, '-' to decrease, 'c' to confirm")
    
    # Set up the window and callback
    window_name = "Select Rectangle & Color (Press 'q' to cancel)"
    cv2.namedWindow(window_name)
    cv2.setMouseCallback(window_name, draw_rectangle)
    
    print("Instructions:")
    print("1. Draw a rectangle around the area with overlapping faces")
    print("2. Click on the color you want to mask within that rectangle")
    print("3. Adjust tolerance with '+' and '-' keys")
    print("4. Press 'c' to confirm and save the mask")
    print("5. Press 'r' to reset")
    print("6. Press 'q' to quit without saving")
    
    # Main loop
    while True:
        cv2.imshow(window_name, cv2.cvtColor(display_img, cv2.COLOR_RGB2BGR))
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q'):
            cv2.destroyAllWindows()
            return None, None, None, None
        
        elif key == ord('r'):
            # Reset everything
            x_start, y_start = -1, -1
            x_end, y_end = -1, -1
            selecting = False
            selection_complete = False
            selected_color = None
            display_img = img_rgb.copy()
            mask = None
            print("Reset. Please draw a new rectangle.")
        
        elif key == ord('c') and mask is not None:
            # Confirm the current mask
            break
        
        elif key == ord('+') and selected_color is not None:
            # Increase color tolerance
            color_tolerance = min(255, color_tolerance + 5)
            print(f"Increased tolerance to {color_tolerance}")
            
            # Update mask with new tolerance
            lower_bound = np.array([max(0, c - color_tolerance) for c in selected_color])
            upper_bound = np.array([min(255, c + color_tolerance) for c in selected_color])
            
            # Apply within the rectangle first
            mask = np.zeros(img_rgb.shape[:2], dtype=np.uint8)
            roi = img_rgb[y_start:y_end, x_start:x_end]
            roi_mask = cv2.inRange(roi, lower_bound, upper_bound)
            mask[y_start:y_end, x_start:x_end] = roi_mask
            
            # Update display
            display_img = img_rgb.copy()
            display_img[mask == 255] = [0, 255, 0]  # Highlight in green
        
        elif key == ord('-') and selected_color is not None:
            # Decrease color tolerance
            color_tolerance = max(0, color_tolerance - 5)
            print(f"Decreased tolerance to {color_tolerance}")
            
            # Update mask with new tolerance
            lower_bound = np.array([max(0, c - color_tolerance) for c in selected_color])
            upper_bound = np.array([min(255, c + color_tolerance) for c in selected_color])
            
            # Apply within the rectangle first
            mask = np.zeros(img_rgb.shape[:2], dtype=np.uint8)
            roi = img_rgb[y_start:y_end, x_start:x_end]
            roi_mask = cv2.inRange(roi, lower_bound, upper_bound)
            mask[y_start:y_end, x_start:x_end] = roi_mask
            
            # Update display
            display_img = img_rgb.copy()
            display_img[mask == 255] = [0, 255, 0]  # Highlight in green
            
        elif key == ord('a') and selected_color is not None:
            # Apply color selection to the entire image (not just rectangle)
            lower_bound = np.array([max(0, c - color_tolerance) for c in selected_color])
            upper_bound = np.array([min(255, c + color_tolerance) for c in selected_color])
            mask = cv2.inRange(img_rgb, lower_bound, upper_bound)
            
            # Update display
            display_img = img_rgb.copy()
            display_img[mask == 255] = [0, 255, 0]  # Highlight in green
            print("Applied color mask to the entire image (press 'b' to go back to rectangle only)")
        
        elif key == ord('b') and selected_color is not None:
            # Go back to rectangle-only selection
            lower_bound = np.array([max(0, c - color_tolerance) for c in selected_color])
            upper_bound = np.array([min(255, c + color_tolerance) for c in selected_color])
            
            # Apply within the rectangle only
            mask = np.zeros(img_rgb.shape[:2], dtype=np.uint8)
            roi = img_rgb[y_start:y_end, x_start:x_end]
            roi_mask = cv2.inRange(roi, lower_bound, upper_bound)
            mask[y_start:y_end, x_start:x_end] = roi_mask
            
            # Update display
            display_img = img_rgb.copy()
            display_img[mask == 255] = [0, 255, 0]  # Highlight in green
            print("Restricted color mask to the rectangle area only")
    
    cv2.destroyAllWindows()
    
    # If we have a mask, save results
    if mask is not None:
        # Generate file names
        base_name = os.path.basename(image_path).split('.')[0]
        mask_path = os.path.join(output_dir, f"{base_name}_color_mask.png")
        masked_img_path = os.path.join(output_dir, f"{base_name}_color_masked.png")
        extracted_path = os.path.join(output_dir, f"{base_name}_color_extracted.png")
        removed_path = os.path.join(output_dir, f"{base_name}_color_removed.png")
        
        # Save the mask
        cv2.imwrite(mask_path, mask)
        
        # Save the masked image (with green overlay)
        masked_img = img.copy()  # Use BGR for saving
        mask_bgr = np.zeros_like(masked_img)
        mask_bgr[:,:,1] = mask  # Green channel
        masked_img = cv2.addWeighted(masked_img, 1, mask_bgr, 0.5, 0)
        cv2.imwrite(masked_img_path, masked_img)
        
        # Save the extracted region
        extracted = img.copy()
        extracted[mask == 0] = [0, 0, 0]  # Black out non-masked areas
        cv2.imwrite(extracted_path, extracted)
        
        # Save the image with masked region removed
        removed = img.copy()
        removed[mask == 255] = [0, 0, 0]  # Black out masked area
        cv2.imwrite(removed_path, removed)
        
        print(f"Mask saved to: {mask_path}")
        print(f"Masked image saved to: {masked_img_path}")
        print(f"Extracted region saved to: {extracted_path}")
        print(f"Image with region removed saved to: {removed_path}")
        
        return mask_path, masked_img_path, extracted_path, removed_path
    
    return None, None, None, None

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Create color-based mask for image')
    parser.add_argument('--image', default=r"c:\Users\yrfri\pycharmProjects\fommes\image-text-generator\images\pink-sllouettes.webp",
                        help='Path to the input image')
    parser.add_argument('--output', default=r"c:\Users\yrfri\pycharmProjects\fommes\image-text-generator\images",
                        help='Directory to save output files')
    
    args = parser.parse_args()
    
    # Ensure output directory exists
    os.makedirs(args.output, exist_ok=True)
    
    print("Creating color-based mask...")
    create_color_based_mask(args.image, args.output)
