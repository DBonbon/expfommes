nb - this was done to the best of my understanding, you should consider if that is correct. 


the backend and fronend files are here. 

the current tool of image-texr-generator is located at: image-text-generator/readme.md

if you have an issue to run wsl command, which i noted with other ai tools, advise and i will run them, you can then run the rest on powershell. 

the wsl command are simply specific commands to run for createing nww pages, components etc'. 
---

# Image Text Generator Feature - FINAL SPECIFICATIONS

## 1. Key Decisions

✅ **Mask Generation**: Frontend-only (fastest, simplest - no extra API calls)  
✅ **Page Location**: Child page under DevIndexPage  
✅ **User History**: No database storage - generate and download only  
✅ **File Limits**: 10MB max, 4000x4000px recommended  
✅ **Color Tolerance UI**: Slider with live preview (simple + user-friendly)

---

## 2. Backend Implementation

### 2.1 Add Required Libraries

**File**: `src/requirements.txt` (or backend requirements file)

```txt
Pillow>=10.0.0
wordcloud>=1.9.0
opencv-python>=4.8.0
numpy>=1.24.0
scikit-image>=0.21.0
```

**Install command** (in WSL):
```bash
docker-compose exec python pip install -r requirements.txt
```

---

### 2.2 Create Django View

**File**: `src/customuser/views.py`

**Add this view**:

```python
from django.http import FileResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from PIL import Image, ImageDraw
from wordcloud import WordCloud
import io
import json
import numpy as np
import cv2

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def generate_image_text(request):
    """
    Generate text cloud on masked area of uploaded image.
    Returns image file directly for download.
    """
    try:
        # 1. Get uploaded image
        image_file = request.FILES.get('image')
        if not image_file:
            return Response({'error': 'No image provided'}, status=400)
        
        # Validate file size (10MB)
        if image_file.size > 10 * 1024 * 1024:
            return Response({'error': 'File too large. Max 10MB.'}, status=400)
        
        # 2. Get parameters
        mask_data = json.loads(request.POST.get('mask_data', '{}'))
        text = request.POST.get('text', '')
        text_colors = request.POST.get('text_colors', 'white,black').split(',')
        background_color = request.POST.get('background_color', 'transparent')
        min_font_size = int(request.POST.get('min_font_size', 8))
        max_font_size = int(request.POST.get('max_font_size', 20))
        text_orientation = request.POST.get('text_orientation', 'horizontal')
        
        if not text or not mask_data:
            return Response({'error': 'Missing required fields'}, status=400)
        
        # 3. Load and process image
        original_image = Image.open(image_file).convert('RGBA')
        img_array = np.array(original_image)
        
        # 4. Create mask from mask_data
        mask = create_color_mask(
            img_array, 
            mask_data['x'], 
            mask_data['y'],
            mask_data['width'], 
            mask_data['height'],
            mask_data['selectedColor'],
            mask_data['tolerance']
        )
        
        # 5. Generate word cloud
        prefer_horizontal = 1.0 if text_orientation == 'horizontal' else 0.7
        
        # Repeat text to fill space
        repeated_text = ' '.join([text] * 200)
        
        wordcloud = WordCloud(
            width=mask.shape[1],
            height=mask.shape[0],
            background_color=background_color,
            min_font_size=min_font_size,
            max_font_size=max_font_size,
            prefer_horizontal=prefer_horizontal,
            color_func=lambda *args, **kwargs: np.random.choice(text_colors),
            mask=mask,
            random_state=42
        ).generate(repeated_text)
        
        # 6. Create composite
        text_cloud_img = wordcloud.to_image().convert('RGBA')
        composite = Image.alpha_composite(original_image, text_cloud_img)
        
        # 7. Return as file
        buffer = io.BytesIO()
        composite.save(buffer, format='PNG')
        buffer.seek(0)
        
        filename = f'text_cloud_{request.user.id}_{int(time.time())}.png'
        return FileResponse(buffer, as_attachment=True, filename=filename)
        
    except Exception as e:
        return Response({'error': str(e)}, status=500)


def create_color_mask(img_array, x, y, width, height, target_color, tolerance):
    """
    Create binary mask based on color selection within bounding box.
    """
    # Create empty mask
    mask = np.zeros((img_array.shape[0], img_array.shape[1]), dtype=np.uint8)
    
    # Extract ROI
    roi = img_array[y:y+height, x:x+width]
    
    # Convert target color to numpy array
    target = np.array(target_color[:3])  # RGB only
    
    # Calculate color distance
    color_diff = np.sqrt(np.sum((roi[:,:,:3] - target)**2, axis=2))
    
    # Create mask where color is within tolerance
    roi_mask = (color_diff <= tolerance).astype(np.uint8) * 255
    
    # Place ROI mask in full mask
    mask[y:y+height, x:x+width] = roi_mask
    
    return mask
```

---

### 2.3 Add URL Route

**File**: `src/customuser/urls.py`

**Add to urlpatterns**:
```python
path('api/image-text-generator/generate/', views.generate_image_text, name='generate_image_text'),
```

**Full endpoint**: `http://localhost:8081/wt/api/image-text-generator/generate/`

---

## 3. Wagtail Page Setup

### 3.1 Create Page Model

**Command** (in WSL):
```bash
docker-compose exec python ./manage.py new_page --name=ImageTextGenerator
```

**This creates**:
- `src/main/pages/image_text_generator_page.py`
- `src/main/serializers/image_text_generator_page_serializer.py`

---

### 3.2 Configure in Wagtail Admin

1. Login to Wagtail admin: `http://localhost:8081/cms/`
2. Navigate to Pages → DevIndexPage
3. Add child page → Image Text Generator
4. Fill in:
   - **Title**: "Image Text Generator"
   - **Intro**: "Upload an image, select a color zone, and generate a custom text cloud overlay."
5. **Publish**

**Expected URL**: `http://localhost:3000/dev/image-text-generator/`

---

## 4. Frontend Implementation

### 4.1 Create Container

**Command** (in frontend directory):
```bash
cd frontend
npm run new:container ImageTextGeneratorPage
```

**File created**: `frontend/containers/ImageTextGeneratorPage/ImageTextGeneratorPage.js`

---

### 4.2 Page Component Structure

**File**: `frontend/containers/ImageTextGeneratorPage/ImageTextGeneratorPage.js`

```jsx
import React, { useState, useContext } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import { PageContent } from '../../components/Layout';
import { AuthContext } from '../../context/AuthContext';
import ImageUploader from '../../components/Domain/ImageUploader';
import ColorMaskSelector from '../../components/Domain/ColorMaskSelector';
import TextCloudSettings from '../../components/Domain/TextCloudSettings';
import ImagePreview from '../../components/Domain/ImagePreview';
import styles from './ImageTextGeneratorPage.module.css';

const ImageTextGeneratorPage = ({ title, intro }) => {
  const { user } = useContext(AuthContext);
  
  // State management
  const [imageFile, setImageFile] = useState(null);
  const [maskData, setMaskData] = useState(null);
  const [textSettings, setTextSettings] = useState({
    text: '',
    colors: ['white', 'orange', 'beige'],
    minFontSize: 8,
    maxFontSize: 20,
    orientation: 'horizontal'
  });
  const [generatedImage, setGeneratedImage] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  // Handle image upload
  const handleImageSelect = (file) => {
    setImageFile(file);
    setMaskData(null); // Reset mask when new image uploaded
    setGeneratedImage(null); // Reset result
    setError('');
  };

  // Handle mask selection
  const handleMaskComplete = (data) => {
    setMaskData(data);
  };

  // Handle text settings change
  const handleSettingsChange = (settings) => {
    setTextSettings(settings);
  };

  // Generate image
  const handleGenerate = async () => {
    if (!imageFile || !maskData || !textSettings.text) {
      setError('Please complete all steps: upload image, select mask, and enter text.');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const formData = new FormData();
      formData.append('image', imageFile);
      formData.append('mask_data', JSON.stringify(maskData));
      formData.append('text', textSettings.text);
      formData.append('text_colors', textSettings.colors.join(','));
      formData.append('background_color', 'transparent');
      formData.append('min_font_size', textSettings.minFontSize);
      formData.append('max_font_size', textSettings.maxFontSize);
      formData.append('text_orientation', textSettings.orientation);

      const response = await fetch('/wt/api/image-text-generator/generate/', {
        method: 'POST',
        credentials: 'include',
        body: formData,
      });

      if (!response.ok) {
        throw new Error('Generation failed');
      }

      const blob = await response.blob();
      const url = URL.createObjectURL(blob);
      setGeneratedImage(url);
    } catch (err) {
      setError(err.message || 'Failed to generate image');
    } finally {
      setLoading(false);
    }
  };

  // Reset everything
  const handleReset = () => {
    setImageFile(null);
    setMaskData(null);
    setTextSettings({
      text: '',
      colors: ['white', 'orange', 'beige'],
      minFontSize: 8,
      maxFontSize: 20,
      orientation: 'horizontal'
    });
    setGeneratedImage(null);
    setError('');
  };

  // Not logged in
  if (!user) {
    return (
      <PageContent title={title} intro={intro}>
        <div className={styles.authRequired}>
          <p>Please log in to use the Image Text Generator.</p>
          <a href="/login" className="btn btn-primary">Login</a>
        </div>
      </PageContent>
    );
  }

  return (
    <PageContent title={title} intro={intro}>
      <div className={styles.container}>
        
        {/* Step 1: Upload Image */}
        <section className={styles.section}>
          <h2 className={styles.stepTitle}>1. Upload Image</h2>
          <ImageUploader onImageSelect={handleImageSelect} currentFile={imageFile} />
        </section>

        {/* Step 2: Select Mask (only if image uploaded) */}
        {imageFile && (
          <section className={styles.section}>
            <h2 className={styles.stepTitle}>2. Select Color Mask</h2>
            <p className={styles.instructions}>
              Draw a rectangle around the area, click a color to select it, 
              then adjust tolerance with the slider.
            </p>
            <ColorMaskSelector 
              imageFile={imageFile} 
              onMaskComplete={handleMaskComplete}
              currentMask={maskData}
            />
          </section>
        )}

        {/* Step 3: Text Settings (only if mask selected) */}
        {maskData && (
          <section className={styles.section}>
            <h2 className={styles.stepTitle}>3. Text Cloud Settings</h2>
            <TextCloudSettings 
              settings={textSettings}
              onChange={handleSettingsChange}
            />
          </section>
        )}

        {/* Step 4: Generate */}
        {maskData && textSettings.text && (
          <section className={styles.section}>
            <div className={styles.actions}>
              <button 
                onClick={handleGenerate} 
                disabled={loading}
                className="btn btn-primary"
              >
                {loading ? 'Generating...' : 'Generate Text Cloud'}
              </button>
              <button 
                onClick={handleReset}
                className="btn btn-secondary"
              >
                Reset
              </button>
            </div>
            {error && <p className={styles.error}>{error}</p>}
          </section>
        )}

        {/* Step 5: Preview & Download */}
        {generatedImage && (
          <section className={styles.section}>
            <h2 className={styles.stepTitle}>4. Download Result</h2>
            <ImagePreview imageUrl={generatedImage} />
          </section>
        )}
      </div>
    </PageContent>
  );
};

ImageTextGeneratorPage.propTypes = {
  title: PropTypes.string.isRequired,
  intro: PropTypes.string,
};

export default basePageWrap(ImageTextGeneratorPage);
```

---

### 4.3 Create Components

**Commands**:
```bash
npm run new:component ImageUploader
npm run new:component ColorMaskSelector
npm run new:component TextCloudSettings
npm run new:component ImagePreview
```

---

#### **ImageUploader Component**

**File**: `frontend/components/Domain/ImageUploader/ImageUploader.js`

```jsx
import React, { useRef } from 'react';
import PropTypes from 'prop-types';
import styles from './ImageUploader.module.css';

const ImageUploader = ({ onImageSelect, currentFile }) => {
  const fileInputRef = useRef(null);

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      // Validate file type
      if (!file.type.startsWith('image/')) {
        alert('Please select an image file');
        return;
      }
      // Validate file size (10MB)
      if (file.size > 10 * 1024 * 1024) {
        alert('File too large. Maximum size is 10MB.');
        return;
      }
      onImageSelect(file);
    }
  };

  const handleClick = () => {
    fileInputRef.current?.click();
  };

  return (
    <div className={styles.container}>
      <input
        ref={fileInputRef}
        type="file"
        accept="image/*"
        onChange={handleFileChange}
        style={{ display: 'none' }}
      />
      
      {!currentFile ? (
        <div className={styles.dropZone} onClick={handleClick}>
          <p>Click to upload or drag and drop</p>
          <p className={styles.hint}>PNG, JPG, WEBP (max 10MB)</p>
        </div>
      ) : (
        <div className={styles.preview}>
          <p className={styles.filename}>{currentFile.name}</p>
          <button onClick={handleClick} className="btn btn-secondary btn-sm">
            Change Image
          </button>
        </div>
      )}
    </div>
  );
};

ImageUploader.propTypes = {
  onImageSelect: PropTypes.func.isRequired,
  currentFile: PropTypes.object,
};

export default ImageUploader;
```

---

#### **ColorMaskSelector Component**

**File**: `frontend/components/Domain/ColorMaskSelector/ColorMaskSelector.js`

```jsx
import React, { useRef, useEffect, useState } from 'react';
import PropTypes from 'prop-types';
import styles from './ColorMaskSelector.module.css';

const ColorMaskSelector = ({ imageFile, onMaskComplete, currentMask }) => {
  const canvasRef = useRef(null);
  const [imageLoaded, setImageLoaded] = useState(false);
  const [isDrawing, setIsDrawing] = useState(false);
  const [rect, setRect] = useState(null);
  const [selectedColor, setSelectedColor] = useState(null);
  const [tolerance, setTolerance] = useState(30);
  const [maskPreview, setMaskPreview] = useState(false);

  // Load image onto canvas
  useEffect(() => {
    if (!imageFile) return;

    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d');
    const img = new Image();

    img.onload = () => {
      // Scale image to fit canvas
      const maxWidth = 800;
      const scale = Math.min(1, maxWidth / img.width);
      canvas.width = img.width * scale;
      canvas.height = img.height * scale;
      
      ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
      setImageLoaded(true);
    };

    img.src = URL.createObjectURL(imageFile);
  }, [imageFile]);

  // Draw rectangle
  const handleMouseDown = (e) => {
    if (selectedColor) return; // Don't draw if color already selected
    const canvas = canvasRef.current;
    const rectBounds = canvas.getBoundingClientRect();
    const x = e.clientX - rectBounds.left;
    const y = e.clientY - rectBounds.top;
    
    setIsDrawing(true);
    setRect({ startX: x, startY: y, x, y, width: 0, height: 0 });
  };

  const handleMouseMove = (e) => {
    if (!isDrawing) return;
    
    const canvas = canvasRef.current;
    const rectBounds = canvas.getBoundingClientRect();
    const currentX = e.clientX - rectBounds.left;
    const currentY = e.clientY - rectBounds.top;
    
    const width = currentX - rect.startX;
    const height = currentY - rect.startY;
    
    setRect({
      ...rect,
      x: Math.min(rect.startX, currentX),
      y: Math.min(rect.startY, currentY),
      width: Math.abs(width),
      height: Math.abs(height)
    });
  };

  const handleMouseUp = () => {
    setIsDrawing(false);
  };

  // Select color on click
  const handleCanvasClick = (e) => {
    if (!rect || isDrawing) return;
    
    const canvas = canvasRef.current;
    const rectBounds = canvas.getBoundingClientRect();
    const x = e.clientX - rectBounds.left;
    const y = e.clientY - rectBounds.top;
    
    // Check if click is inside rectangle
    if (x >= rect.x && x <= rect.x + rect.width &&
        y >= rect.y && y <= rect.y + rect.height) {
      
      const ctx = canvas.getContext('2d');
      const imageData = ctx.getImageData(x, y, 1, 1);
      const color = Array.from(imageData.data.slice(0, 3)); // RGB only
      
      setSelectedColor(color);
    }
  };

  // Confirm mask
  const handleConfirm = () => {
    if (!rect || !selectedColor) return;
    
    const maskData = {
      x: Math.round(rect.x),
      y: Math.round(rect.y),
      width: Math.round(rect.width),
      height: Math.round(rect.height),
      selectedColor,
      tolerance
    };
    
    onMaskComplete(maskData);
  };

  // Render canvas with overlays
  useEffect(() => {
    if (!imageLoaded) return;
    
    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d');
    
    // Redraw image
    const img = new Image();
    img.src = canvas.toDataURL();
    
    // Draw rectangle
    if (rect && rect.width > 0 && rect.height > 0) {
      ctx.strokeStyle = 'yellow';
      ctx.lineWidth = 2;
      ctx.strokeRect(rect.x, rect.y, rect.width, rect.height);
    }
    
    // Show selected color
    if (selectedColor) {
      ctx.fillStyle = `rgb(${selectedColor[0]}, ${selectedColor[1]}, ${selectedColor[2]})`;
      ctx.fillRect(10, 10, 40, 40);
      ctx.strokeStyle = 'black';
      ctx.strokeRect(10, 10, 40, 40);
    }
  }, [rect, selectedColor, imageLoaded]);

  return (
    <div className={styles.container}>
      <canvas
        ref={canvasRef}
        className={styles.canvas}
        onMouseDown={handleMouseDown}
        onMouseMove={handleMouseMove}
        onMouseUp={handleMouseUp}
        onClick={handleCanvasClick}
      />
      
      {selectedColor && (
        <div className={styles.controls}>
          <label>
            Color Tolerance: {tolerance}
            <input
              type="range"
              min="0"
              max="100"
              value={tolerance}
              onChange={(e) => setTolerance(parseInt(e.target.value))}
              className={styles.slider}
            />
          </label>
          
          <button onClick={handleConfirm} className="btn btn-primary">
            Confirm Mask
          </button>
          
          <button 
            onClick={() => { setRect(null); setSelectedColor(null); }}
            className="btn btn-secondary"
          >
            Reset
          </button>
        </div>
      )}
      
      {!rect && (
        <p className={styles.hint}>Draw a rectangle around the area you want to mask</p>
      )}
      {rect && !selectedColor && (
        <p className={styles.hint}>Click on a color inside the rectangle to select it</p>
      )}
    </div>
  );
};

ColorMaskSelector.propTypes = {
  imageFile: PropTypes.object.isRequired,
  onMaskComplete: PropTypes.func.isRequired,
  currentMask: PropTypes.object,
};

export default ColorMaskSelector;
```

---

#### **TextCloudSettings Component**

**File**: `frontend/components/Domain/TextCloudSettings/TextCloudSettings.js`

```jsx
import React from 'react';
import PropTypes from 'prop-types';
import styles from './TextCloudSettings.module.css';

const COLOR_OPTIONS = [
  'white', 'black', 'gray', 'red', 'orange', 
  'yellow', 'green', 'blue', 'purple', 'pink', 'beige'
];

const TextCloudSettings = ({ settings, onChange }) => {
  const handleTextChange = (e) => {
    onChange({ ...settings, text: e.target.value });
  };

  const handleColorToggle = (color) => {
    const colors = settings.colors.includes(color)
      ? settings.colors.filter(c => c !== color)
      : [...settings.colors, color];
    onChange({ ...settings, colors });
  };

  const handleFontSizeChange = (key, value) => {
    onChange({ ...settings, [key]: parseInt(value) });
  };

  const handleOrientationChange = (e) => {
    onChange({ ...settings, orientation: e.target.value });
  };

  return (
    <div className={styles.container}>
      {/* Text input */}
      <div className={styles.field}>
        <label>Text to Render:</label>
        <textarea
          value={settings.text}
          onChange={handleTextChange}
          placeholder="Enter your text here..."
          rows={4}
          className={styles.textarea}
        />
      </div>

      {/* Color selection */}
      <div className={styles.field}>
        <label>Text Colors:</label>
        <div className={styles.colorGrid}>
          {COLOR_OPTIONS.map(color => (
            <button
              key={color}
              onClick={() => handleColorToggle(color)}
              className={`${styles.colorOption} ${
                settings.colors.includes(color) ? styles.selected : ''
              }`}
              style={{ backgroundColor: color }}
              title={color}
            >
              {settings.colors.includes(color) && '✓'}
            </button>
          ))}
        </div>
      </div>

      {/* Font size range */}
      <div className={styles.field}>
        <label>Font Size Range:</label>
        <div className={styles.rangeInputs}>
          <input
            type="number"
            min="4"
            max="50"
            value={settings.minFontSize}
            onChange={(e) => handleFontSizeChange('minFontSize', e.target.value)}
          />
          <span>to</span>
          <input
            type="number"
            min="4"
            max="50"
            value={settings.maxFontSize}
            onChange={(e) => handleFontSizeChange('maxFontSize', e.target.value)}
          />
        </div>
      </div>

      {/* Orientation */}
      <div className={styles.field}>
        <label>Text Orientation:</label>
        <div className={styles.radioGroup}>
          <label>
            <input
              type="radio"
              value="horizontal"
              checked={settings.orientation === 'horizontal'}
              onChange={handleOrientationChange}
            />
            Horizontal
          </label>
          <label>
            <input
              type="radio"
              value="mixed"
              checked={settings.orientation === 'mixed'}
              onChange={handleOrientationChange}
            />
            Mixed
          </label>
        </div>
      </div>
    </div>
  );
};

TextCloudSettings.propTypes = {
  settings: PropTypes.shape({
    text: PropTypes.string.isRequired,
    colors: PropTypes.arrayOf(PropTypes.string).isRequired,
    minFontSize: PropTypes.number.isRequired,
    maxFontSize: PropTypes.number.isRequired,
    orientation: PropTypes.string.isRequired,
  }).isRequired,
  onChange: PropTypes.func.isRequired,
};

export default TextCloudSettings;
```

---

#### **ImagePreview Component**

**File**: `frontend/components/Domain/ImagePreview/ImagePreview.js`

```jsx
import React from 'react';
import PropTypes from 'prop-types';
import styles from './ImagePreview.module.css';

const ImagePreview = ({ imageUrl }) => {
  const handleDownload = () => {
    const link = document.createElement('a');
    link.href = imageUrl;
    link.download = `text-cloud-${Date.now()}.png`;
    link.click();
  };

  return (
    <div className={styles.container}>
      <div className={styles.imageWrapper}>
        <img src={imageUrl} alt="Generated text cloud" className={styles.image} />
      </div>
      
      <div className={styles.actions}>
        <button onClick={handleDownload} className="btn btn-primary btn-lg">
          Download Image
        </button>
        <p className={styles.success}>✓ Image generated successfully!</p>
      </div>
    </div>
  );
};

ImagePreview.propTypes = {
  imageUrl: PropTypes.string.isRequired,
};

export default ImagePreview;
```

---

## 5. Implementation Checklist

### **Backend Setup**
- [ ] Add Python libraries to `requirements.txt`
- [ ] Run: `docker-compose exec python pip install -r requirements.txt`
- [ ] Add `generate_image_text` view to `src/customuser/views.py`
- [ ] Add `create_color_mask` helper function
- [ ] Add URL route in `src/customuser/urls.py`
- [ ] Test endpoint with Postman/curl

### **Wagtail Page**
- [ ] Run: `docker-compose exec python ./manage.py new_page --name=ImageTextGenerator`
- [ ] Login to Wagtail admin
- [ ] Create page under DevIndexPage
- [ ] Set title: "Image Text Generator"
- [ ] Set intro
- [ ] Publish page
- [ ] Verify URL: `/dev/image-text-generator/`

### **Frontend Implementation**
- [ ] Run: `cd frontend && npm run new:container ImageTextGeneratorPage`
- [ ] Create `ImageUploader` component
- [ ] Create `ColorMaskSelector` component
- [ ] Create `TextCloudSettings` component
- [ ] Create `ImagePreview` component
- [ ] Build main page logic in `ImageTextGeneratorPage.js`
- [ ] Add CSS styling for all components
- [ ] Test authentication check (logged in vs logged out)

### **Integration Testing**
- [ ] Upload valid image (< 10MB)
- [ ] Draw rectangle and select color
- [ ] Adjust tolerance slider
- [ ] Confirm mask
- [ ] Enter text and configure settings
- [ ] Click "Generate"
- [ ] Verify generated image appears
- [ ] Download image
- [ ] Test error cases (no image, no mask, no text)
- [ ] Test file size limit (> 10MB)
- [ ] Test invalid file types

---

## 6. What You Need to Implement

**Now that specs are finalized, here's what to do**:

1. **Backend first**: Add the Django view and URL route (easiest part)
2. **Create Wagtail page**: Run the command, configure in admin
3. **Frontend container**: Create the main page component
4. **Build components**: Start with ImageUploader (simplest), then ColorMaskSelector (most complex), then Settings and Preview
5. **Test end-to-end**: Upload → Mask → Settings → Generate → Download

The **ColorMaskSelector** is the most complex component (Canvas manipulation), so budget extra time for that.

Let me know when you're ready to start implementing, or if you need any clarification!