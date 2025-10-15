import os
import sys
import subprocess
import time
import argparse
from dotenv import load_dotenv

def run_command(command, description=None):
    """Run a command and display its output in real-time"""
    if description:
        print(f"\n{description}...")
    
    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        shell=True
    )
    
    # Print output in real-time
    while True:
        output = process.stdout.readline()
        if output == '' and process.poll() is not None:
            break
        if output:
            print(output.strip())
    
    return_code = process.poll()
    if return_code != 0:
        print(f"Error: Command failed with return code {return_code}")
        return False
    return True

def main():
    parser = argparse.ArgumentParser(description="Run the image mask and text cloud generation workflow")
    parser.add_argument("--skip-mask", action="store_true", help="Skip the mask creation step")
    parser.add_argument("--mask", help="Use a specific mask file instead of creating a new one")
    parser.add_argument("--env", default=".env", help="Path to the environment file")
    args = parser.parse_args()
    
    # Load environment variables
    env_path = args.env
    if not os.path.exists(env_path):
        print(f"Error: Environment file {env_path} not found")
        return 1
    
    load_dotenv(env_path)
    
    # Get paths from environment
    input_image = os.environ.get("INPUT_IMAGE", "")
    output_dir = os.environ.get("OUTPUT_DIR", "")
    
    if not input_image or not os.path.exists(input_image):
        print(f"Error: Input image {input_image} not found")
        return 1
    
    if not output_dir:
        output_dir = os.path.dirname(input_image)
        os.environ["OUTPUT_DIR"] = output_dir
    
    os.makedirs(output_dir, exist_ok=True)
    
    # Determine the Python executable
    python_exe = sys.executable
    
    # Step 1: Create the mask if needed
    mask_path = args.mask
    if not mask_path and not args.skip_mask:
        print("\nStep 1: Creating color mask for the image")
        
        # Run the color mask script
        mask_script = "create_color_mask.py"
        command = f"{python_exe} {mask_script} --image \"{input_image}\" --output \"{output_dir}\""
        
        if not run_command(command, "Running color mask creation"):
            return 1
        
        # Find the most recently created mask file
        mask_files = [f for f in os.listdir(output_dir) if f.endswith("_mask.png")]
        if not mask_files:
            print("Error: No mask file was created")
            return 1
        
        # Get the most recently created mask
        mask_path = os.path.join(output_dir, max(mask_files, key=lambda f: os.path.getmtime(os.path.join(output_dir, f))))
        print(f"Using mask: {mask_path}")
    elif args.skip_mask and not mask_path:
        # Find the most recently created mask file
        mask_files = [f for f in os.listdir(output_dir) if f.endswith("_mask.png")]
        if not mask_files:
            print("Error: No mask file found and --skip-mask was specified")
            return 1
        
        # Get the most recently created mask
        mask_path = os.path.join(output_dir, max(mask_files, key=lambda f: os.path.getmtime(os.path.join(output_dir, f))))
        print(f"Using existing mask: {mask_path}")
    elif mask_path:
        if not os.path.exists(mask_path):
            print(f"Error: Specified mask {mask_path} not found")
            return 1
        print(f"Using specified mask: {mask_path}")
    
    # Set the mask path in environment for the next script
    os.environ["MASK_PATH"] = mask_path
    
    # Step 2: Generate text cloud
    print("\nStep 2: Generating text cloud")
    
    # Get parameters from environment
    text = os.environ.get("TEXT", "Sample text")
    text_color = os.environ.get("TEXT_COLOR", "#FFFFFF")
    text_sizes = os.environ.get("TEXT_SIZES", "12,16,20,24,30")
    text_angle = os.environ.get("TEXT_ANGLE", "0,45,90,-45")
    bg_color = os.environ.get("BACKGROUND_COLOR", "#000000")
    text_density = os.environ.get("TEXT_DENSITY", "0.8")
    output_prefix = os.environ.get("OUTPUT_PREFIX", "textcloud_")
    
    # Determine output filename
    mask_name = os.path.basename(mask_path).split('_')[0]
    output_file = os.path.join(output_dir, f"{output_prefix}{mask_name}.png")
    
    # Run the text cloud script
    cloud_script = "cloud_text.py"
    command = (f"{python_exe} {cloud_script} "
              f"--mask \"{mask_path}\" "
              f"--text \"{text}\" "
              f"--colors \"{text_color}\" "
              f"--sizes \"{text_sizes}\" "
              f"--angles \"{text_angle}\" "
              f"--bg \"{bg_color}\" "
              f"--density {text_density} "
              f"--output \"{output_file}\"")
    
    if not run_command(command, "Running text cloud generation"):
        return 1
    
    print(f"\nWorkflow completed successfully!")
    print(f"Final text cloud image: {output_file}")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
