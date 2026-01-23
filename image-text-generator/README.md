# Image Text Generator

A tool for creating text clouds within specific areas of images. This project provides scripts for:

1. Creating masks for specific areas of an image using different methods:
   - Color-based masking
   - Polygon selection masking
   - Face detection and overlap masking
2. Generating word clouds that fill the masked areas with customizable text

## Setup

### Windows

1. Open a PowerShell terminal and navigate to the project directory
2. Run the setup script:
   ```powershell
   .\setup.ps1
   ```

### Linux/Mac

1. Open a terminal and navigate to the project directory
2. Run the setup script:
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

## Configuration

All settings can be configured in the `.env` file:

```
# Image paths
INPUT_IMAGE=images/pink-sllouettes.webp
OUTPUT_DIR=images/output

# Color mask settings
COLOR_TOLERANCE=30

# Text cloud settings
TEXT="Your custom text goes here. This text will be repeated multiple times to fill the mask."
TEXT_COLORS="black,white,gray"
BACKGROUND_COLOR="transparent"
MIN_FONT_SIZE=8
MAX_FONT_SIZE=20
TEXT_ORIENTATION="horizontal"
REPEAT_WORDS=200

# Advanced settings
RANDOM_STATE=42
PREFER_HORIZONTAL=0.9
```

## Usage

### Complete Process

Run the main script to perform both masking and text cloud generation:

```bash
python run_image_text_generator.py
```

For interactive mode (recommended for first-time users):

```bash
python run_image_text_generator.py --interactive
```

### Individual Steps

#### 1. Creating a Mask

There are three different masking tools available:

**Color-based Masking** (recommended for illustrated images):
```bash
python create_color_mask.py
```

**Polygon Selection Masking**:
```bash
python create_polygon_mask.py
```

**Face Detection Masking**:
```bash
python create_face_overlap_mask.py
```

#### 2. Generating Text Cloud

Once you have a mask, you can generate a text cloud:

```bash
python create_text_cloud.py --mask "images/your_mask.png" --output "images/output" --show
```

For interactive mode:

```bash
python create_text_cloud.py --mask "images/your_mask.png" --output "images/output" --interactive
```

## Examples

1. Create a mask for an image and generate a text cloud in one step:
   ```bash
   python run_image_text_generator.py --interactive
   ```

2. Use an existing mask to create a text cloud:
   ```bash
   python run_image_text_generator.py --skip-mask --mask-path "images/your_mask.png"
   ```

3. Create a color-based mask interactively:
   ```bash
   python create_color_mask.py
   ```

## Output Files

The scripts generate several output files:

- `*_mask.png`: The binary mask showing the selected area
- `*_text_cloud.png`: The generated word cloud image
- `*_composite.png`: The original image with the text cloud overlaid

## Requirements

- Python 3.6+
- OpenCV
- NumPy
- Matplotlib
- Pillow
- WordCloud
- python-dotenv
- scikit-image

All requirements can be installed via the setup scripts.
