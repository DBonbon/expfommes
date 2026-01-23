import cv2
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import os

def create_face_overlap_mask(image_path, output_dir):
    """
    Creates a mask for overlapping faces in an image
    """
    # Load the image
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not load image from {image_path}")
        return
    
    # Convert to RGB for display
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Initialize face detector
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    
    # Convert to grayscale for face detection
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Detect faces
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)
    
    # Create an empty mask
    mask = np.zeros((img.shape[0], img.shape[1]), dtype=np.uint8)
    
    print(f"Found {len(faces)} faces")
    
    # If we have multiple faces, let's check for overlaps
    if len(faces) > 1:
        # For demonstration, let's create a mask for each face
        face_masks = []
        for (x, y, w, h) in faces:
            face_mask = np.zeros_like(mask)
            cv2.rectangle(face_mask, (x, y), (x+w, y+h), 255, -1)
            face_masks.append(face_mask)
        
        # Find overlaps between faces
        overlap_mask = np.zeros_like(mask)
        for i in range(len(face_masks)):
            for j in range(i+1, len(face_masks)):
                # Logical AND to find overlap
                current_overlap = cv2.bitwise_and(face_masks[i], face_masks[j])
                overlap_mask = cv2.bitwise_or(overlap_mask, current_overlap)
        
        # Now we have our overlap mask
        mask = overlap_mask
    else:
        print("Not enough faces detected for overlap analysis")
        # Draw the detected face for reference
        if len(faces) == 1:
            (x, y, w, h) = faces[0]
            cv2.rectangle(img_rgb, (x, y), (x+w, y+h), (255, 0, 0), 2)
    
    # If manual selection is needed (automated detection may not be perfect)
    print("Note: If the automatic detection is not accurate, you may need to manually specify the overlap region.")
    
    # Generate file names
    base_name = os.path.basename(image_path).split('.')[0]
    mask_path = os.path.join(output_dir, f"{base_name}_overlap_mask.png")
    masked_img_path = os.path.join(output_dir, f"{base_name}_masked.png")
    
    # Save the mask
    cv2.imwrite(mask_path, mask)
    
    # Apply mask to original image to highlight the overlap
    masked_img = img_rgb.copy()
    mask_rgb = cv2.cvtColor(mask, cv2.COLOR_GRAY2RGB)
    mask_rgb[mask > 0] = [0, 255, 0]  # Green overlay for the mask
    
    # Blend the images
    alpha = 0.5
    masked_img = cv2.addWeighted(masked_img, 1, mask_rgb, alpha, 0)
    
    # Save the masked image
    masked_img_bgr = cv2.cvtColor(masked_img, cv2.COLOR_RGB2BGR)
    cv2.imwrite(masked_img_path, masked_img_bgr)
    
    # Display results
    plt.figure(figsize=(15, 5))
    
    plt.subplot(1, 3, 1)
    plt.imshow(img_rgb)
    plt.title('Original Image')
    plt.axis('off')
    
    plt.subplot(1, 3, 2)
    plt.imshow(mask, cmap='gray')
    plt.title('Overlap Mask')
    plt.axis('off')
    
    plt.subplot(1, 3, 3)
    plt.imshow(masked_img)
    plt.title('Masked Image')
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()
    
    print(f"Mask saved to: {mask_path}")
    print(f"Masked image saved to: {masked_img_path}")
    
    return mask_path, masked_img_path

def create_manual_mask(image_path, output_dir):
    """
    Creates a blank mask image for manual editing
    """
    # Load the image
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not load image from {image_path}")
        return
    
    # Create a blank mask with the same dimensions as the image
    mask = np.zeros((img.shape[0], img.shape[1]), dtype=np.uint8)
    
    # Generate file names
    base_name = os.path.basename(image_path).split('.')[0]
    mask_path = os.path.join(output_dir, f"{base_name}_manual_mask.png")
    
    # Save the blank mask for manual editing
    cv2.imwrite(mask_path, mask)
    
    print(f"Blank mask created at: {mask_path}")
    print("You can edit this mask manually in an image editor.")
    print("Fill the overlapping faces area with white (255) color.")
    
    return mask_path

if __name__ == "__main__":
    # Define paths
    image_path = r"c:\Users\yrfri\pycharmProjects\fommes\image-text-generator\images\pink-sllouettes.webp"
    output_dir = r"c:\Users\yrfri\pycharmProjects\fommes\image-text-generator\images"
    
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    print("Starting automatic face overlap detection...")
    mask_path, masked_img_path = create_face_overlap_mask(image_path, output_dir)
    
    print("\nCreating a blank mask for manual editing if needed...")
    manual_mask_path = create_manual_mask(image_path, output_dir)
