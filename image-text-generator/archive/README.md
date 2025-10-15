# Archive - Experimental and Diagnostic Scripts

This folder contains scripts that were used during the development and testing phase of the image-text-generator project but are not part of the main production workflow.

## Diagnostic Scripts
- **`analyze_dimensions.py`** - Analyzes WordCloud dimension behavior and scaling
- **`analyze_mask.py`** - Mask analysis and debugging tool  
- **`diagnose_wordcloud.py`** - WordCloud generation diagnosis and troubleshooting
- **`test_mask_behavior.py`** - Tests how WordCloud interprets mask values (black vs white)

## Experimental Scripts  
- **`create_face_overlap_mask.py`** - Face detection approach (limited success)
- **`run_mask_text_workflow.py`** - Alternative workflow runner implementation
- **`convert_svg.py`** - SVG conversion utility
- **`cloud_text.py`** - Alternative text cloud implementation

## Notes
- These scripts may have dependencies that are no longer maintained
- Some scripts were experimental approaches that didn't work as well as the main color-masking method
- Keep for reference but not recommended for production use
- The face detection approach never progressed beyond basic face detection
- The main production workflow uses color-based masking which proved most effective for 2D graphics

## Main Production Scripts
The main production scripts are in the parent directory:
- `run_image_text_generator.py` (main orchestrator)
- `create_color_mask.py` (interactive color masking)
- `create_text_cloud.py` (text cloud generation)