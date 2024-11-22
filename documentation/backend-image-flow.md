# Backend Image Flow and API Integration:
 ## 1. Image Model Setup:

In your project, Wagtail’s image model has been customized through CustomImage and CustomRendition models.

The setting WAGTAILIMAGES_IMAGE_MODEL = "customimage.CustomImage" in your base.py configuration ensures that all image-related functionality in the project uses this custom model.

    CustomImage (models.py):
        Extends Wagtail’s AbstractImage and can include additional fields (e.g., captions, tags).
        Linked with a CustomRendition model that generates specific renditions (e.g., different image sizes or formats).


    CustomRendition:
        Handles the creation and storage of image renditions, which are resized or cropped versions of the original image.


## 2. Image Serialization in API:

Image Rendition Field (fields.py):

        The ImageRenditionField class is responsible for serializing image renditions in the API response. This includes various sizes of the image (e.g., srcset, srcset_webp) for responsive design.
        Focal point data (x, y, width, height) is now exposed to the API, allowing front-end clients to use the focal point for proper image cropping or focus.


Modifications:
The focal_point field was added to the ImageRenditionField to ensure that the focal point is included in the API response if set.


## 3. Exposing Focal Point in Custom Block:

    CustomImageChooserBlock (blocks.py):
        This custom block extends the ImageChooserBlock to customize how image data is exposed in the API.
        The get_api_representation method was modified to include the image focal point data in addition to the image id, title, original, and thumbnail.


Modifications:
We added the focal point (x, y, width, height) to the API representation, ensuring that it is included in the JSON output whenever the image is serialized.

4. 
5. ## API Response:

When an API endpoint (e.g., ArticlePage) includes an image, the following fields are now exposed:

    json
    
    {
      "id": 8,
      "title": "shark-jaws_38120",
      "original": {
        "src": "/wt/media/images/shark-jaws_38120.original.jpg",
        "width": 512,
        "height": 512,
        "alt": "shark-jaws_38120"
      },
      "thumbnail": {
        "src": "/wt/media/images/shark-jaws_38120.2315979f.fill-120x120.jpg",
        "width": 120,
        "height": 120,
        "alt": "shark-jaws_38120"
      },
      "focal_point": {
        "x": 100,
        "y": 200,
        "width": 50,
        "height": 50
      }
    }

The focal_point data allows frontend clients to adjust how images are cropped or focused when displayed.

## 5. Overall Flow:

Image Upload: Admin users upload images through the Wagtail admin, and they can specify focal points for each image.
Rendition Creation: Different renditions of images are automatically generated, including thumbnails and custom dimensions.
API Serialization: When images are included in a StreamField (e.g., ImageText, image_carousel), the image data is serialized using the custom logic in CustomImageChooserBlock and ImageRenditionField.
Focal Point Exposure: The API response now includes focal point information, ensuring the frontend can use this data for proper image presentation.
