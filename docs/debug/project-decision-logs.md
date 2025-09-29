## Project Decision Logs

**## Decision #1 - Debugging Blank Admin Pages in Django/Wagtail**
**Date**: 2025-06-02  
**Context**: Encountered blank admin pages in Django/Wagtail application with no visible content or functionality, requiring systematic debugging approach  
**Decision**: Establish standardized debugging checklist for blank admin page issues  
**Rationale**: Blank admin pages are common issues that can stem from multiple sources - static files, missing elements, configuration problems, or template issues. Having a systematic approach saves time and ensures thorough troubleshooting  
**Impact**: Faster resolution of admin interface issues, consistent debugging methodology for team  
**Status**: Completed
**Implementation Details:**
**Debugging Checklist for Blank Admin Pages:**
1. **Static Files Issues**
   - Run `python manage.py collectstatic` to ensure all static files are properly collected
   - Check if CSS/JS files are loading in browser developer tools
   - Verify `STATIC_URL` and `STATIC_ROOT` settings in Django settings

2. **Missing Elements Investigation**
   - Inspect browser developer console for JavaScript errors
   - Check network tab for failed requests (404s, 500s)
   - Look for missing template elements or broken template inheritance

3. **Page-Specific Checks**
   - Verify the specific page/view is properly configured
   - Check URL patterns and view mappings
   - Ensure proper permissions for the admin user

4. **Database/Model Issues**
   - Run `python manage.py migrate` to ensure all migrations are applied
   - Check for model registration issues in admin.py
   - Verify database connectivity

5. **Template and Context Issues**
   - Check template files for syntax errors
   - Verify context data is being passed correctly
   - Look for template extends/includes problems

**Key Insight**: The problem is often a missing element rather than a complete system failure - systematic elimination helps identify the specific missing component.

---

**## Decision #2 - Implementing wagtailmedia Package**
**Date**: 2025-06-02  
**Context**: Needed to add audio/video media management capabilities to Wagtail CMS application  
**Decision**: Integrate wagtailmedia package for comprehensive media file handling  
**Rationale**: wagtailmedia provides native integration with Wagtail admin interface, supports multiple formats, offers template tags, and handles various storage backends - eliminating need for custom media management solution  
**Impact**: Enhanced content management capabilities, standardized media handling, improved editor experience  
**Status**: Completed
**Implementation Details:**
**Setup Process:**
1. **Package Installation**
   - Added `wagtailmedia` to requirements
   - Added to `INSTALLED_APPS` in Django settings

2. **URL Configuration Discovery**
   - Initial attempt to add URL patterns failed with ImportError
   - Found that newer versions of wagtailmedia auto-register URLs
   - Removed manual URL configuration requirement

3. **Final Configuration**
   ```python
   # In settings.py INSTALLED_APPS
   'wagtailmedia',
   
   # No manual URL configuration needed for newer versions
   # URLs auto-registered when app is in INSTALLED_APPS
   ```

4. **Migration**
   - Ran `python manage.py migrate` to create necessary database tables

**Key Learning**: Modern wagtailmedia versions (post-v0.5) automatically handle URL registration, eliminating the need for manual URL configuration that was required in older versions. Always check current package documentation for version-specific setup requirements.

**## Decision #3 - wagtailmedia EmbedBlock Usage in StructBlocks**
**Date**: 2025-06-03  
**Context**: HomePage StreamField with VideoBlock containing both VideoChooserBlock and EmbedBlock was causing 500 errors during save operations. Error: `'str' object has no attribute 'url'` when trying to validate EmbedBlock within a StructBlock structure.  
**Decision**: Separate video upload functionality from embed functionality by using EmbedBlock directly in StreamField rather than nesting it inside VideoBlock StructBlock  
**Rationale**: EmbedBlock is designed to work directly in StreamFields, not nested within StructBlocks. The validation flow differs between these contexts, causing data processing conflicts. Wagtail documentation confirms EmbedBlock should be used as a direct StreamField block type.  
**Impact**: Users now have two distinct content options in StreamField - "Video" block for uploaded files and "Embed" block for external URLs (YouTube, Vimeo, etc.). This follows Wagtail's intended design pattern and eliminates validation conflicts.  
**Status**: Completed  
**Implementation Details:**
- Modified VideoBlock to only handle uploaded videos:
  ```python
  class VideoBlock(blocks.StructBlock):
      heading = blocks.CharBlock(required=False)
      video = VideoChooserBlock(required=True)  # Removed embed field
      class Meta:
          icon = "media"
  ```
- Added EmbedBlock directly to HomePageStoryBlock:
  ```python
  class HomePageStoryBlock(StreamBlock):
      # ... other blocks
      video = VideoBlock(required=False)       # Uploaded videos
      embed = EmbedBlock(required=False)       # External embed URLs
  ```
- Imported EmbedBlock: `from wagtail.embeds.blocks import EmbedBlock`

---

**## Decision #4 - StreamField Migration Default Value Resolution**
**Date**: 2025-06-03  
**Context**: Adding non-nullable StreamField 'body' to existing HomePage model without default value caused Django migration error. Previous attempt used incorrect integer default instead of proper StreamField format.  
**Decision**: Use empty list `[]` as one-off default value for StreamField during migration  
**Rationale**: StreamField stores data as a list of block instances. Empty list `[]` represents a valid StreamField with no blocks, which is the appropriate starting state for existing records. This allows migration to complete while preserving existing data integrity.  
**Impact**: All existing homepage records receive empty body StreamField that can be populated through admin interface. Migration completes successfully without data loss or corruption.  
**Status**: Completed  
**Implementation Details:**
- Django migration prompt: "It is impossible to add a non-nullable field 'body' to homepage without specifying a default"
- Selected option 1: "Provide a one-off default now"
- Entered default value: `[]` (empty list)
- Migration completed successfully
- Verified admin interface can add/edit StreamField blocks post-migration



```markdown
## Decision #5 - homepage content  
**Date**: 20252-09-29  
**Context**: decision and design of the homepage content
**Decision**: structure check "content/homepage-content.md  
**Rationale**: Demonstrates strategic thinking without overwhelming detail 
**Impact**: about page, and writing more details about the how it works and the long game 
**Status**: consider iconbullets vs highlight comp for the blocks after the hero. 

**Implementation Details:**

```




## Decision Template

```markdown
## Decision #XXX - [Title]
**Date**: YYYY-MM-DD  
**Context**: [What situation required this decision]  
**Decision**: [What was decided]  
**Rationale**: [Why this option was chosen]  
**Impact**: [What this affects going forward]  
**Status**: [Planning/In Progress/Completed/Deprecated]

**Implementation Details:**
[Technical details, commands used, files modified, etc.]
```


