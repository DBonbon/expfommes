# Working with images

Images in Fommes are managed through Wagtail's **Images** interface and can be reused across pages and content blocks.

Select **Images** from the Sidebar to browse and manage the image library.

## Add an image

Use the Images interface to upload an image to Fommes.

Once uploaded, the image becomes available to image choosers elsewhere in the administration interface.

When editing content, you can therefore select an existing image rather than uploading another copy of the same file.

## Edit an image

Select an image from the Images interface to open its editing screen.

Depending on the available configuration, image information can include its title, tags, file, description and focal area.

Changes made to the image record affect that shared image rather than creating a separate image for the page you are editing.

**Be careful when replacing the image file:** changing the underlying file changes the image everywhere that image is used.

## Remove images

Images can be removed from the Images interface.

Wagtail also supports selecting multiple images and applying available actions to them together.

Before removing an image, consider that the same image may be referenced from more than one place in Fommes.

## Image descriptions and alternative text

Images that communicate information should have an appropriate text description so that their content is accessible to people using screen readers.

Images that are purely decorative should be identified as decorative where the editing interface provides that option.

The exact way alternative text is entered can depend on how the image is used in Fommes.

## Focal area

A **focal area** identifies the most important part of an image.

Fommes may display the same image at different sizes or aspect ratios. When an image needs to be cropped, Wagtail can use the focal area to help keep the important part of the image visible.

To set it, open the image's editing screen, mark the significant area of the image, and save.

Use **Remove focal area** if a previously defined focal area is no longer appropriate.

## Finding and managing images

The Images interface provides grid and list views for browsing the image library.

Where available, use search, sorting, tags and other image metadata to locate existing images before uploading duplicates.

## Images inside Fommes content

The Images interface manages the shared image itself.

How an image is used within a particular Fommes page or block is a separate question. For example, a block may combine an image with text or use an image as part of a gallery.

See the **Block Guide** for the meaning and configuration of individual Fommes image-related blocks.
