import cv2
import os
import argparse

# Usage: python select_focal_zone.py --image path/to/image.jpg --output path/to/focal_zone.txt

def select_focal_zone(image_path, output_path=None):
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not load image from {image_path}")
        return None
    clone = img.copy()
    rect = []
    drawing = [False]

    def draw_rectangle(event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            rect.clear()
            rect.append((x, y))
            drawing[0] = True
        elif event == cv2.EVENT_MOUSEMOVE and drawing[0]:
            img_disp = clone.copy()
            cv2.rectangle(img_disp, rect[0], (x, y), (0, 255, 0), 2)
            cv2.imshow("Select Focal Zone", img_disp)
        elif event == cv2.EVENT_LBUTTONUP:
            rect.append((x, y))
            drawing[0] = False
            img_disp = clone.copy()
            cv2.rectangle(img_disp, rect[0], rect[1], (0, 255, 0), 2)
            cv2.imshow("Select Focal Zone", img_disp)

    cv2.namedWindow("Select Focal Zone")
    cv2.setMouseCallback("Select Focal Zone", draw_rectangle)
    print("Draw a rectangle to mark the focal zone, then press 'c' to confirm or 'q' to quit.")
    while True:
        cv2.imshow("Select Focal Zone", clone)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            cv2.destroyAllWindows()
            print("Cancelled.")
            return None
        elif key == ord('c') and len(rect) == 2:
            cv2.destroyAllWindows()
            x1, y1 = rect[0]
            x2, y2 = rect[1]
            x1, x2 = min(x1, x2), max(x1, x2)
            y1, y2 = min(y1, y2), max(y1, y2)
            print(f"Focal zone: ({x1}, {y1}), ({x2}, {y2})")
            if output_path:
                with open(output_path, 'w') as f:
                    f.write(f"{x1},{y1},{x2},{y2}\n")
                print(f"Focal zone saved to {output_path}")
            return (x1, y1, x2, y2)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Select a focal zone (rectangle) on an image.")
    parser.add_argument('--image', required=True, help='Path to the input image')
    parser.add_argument('--output', help='Path to save the focal zone coordinates')
    args = parser.parse_args()
    select_focal_zone(args.image, args.output)
