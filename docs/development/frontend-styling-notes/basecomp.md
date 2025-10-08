## Recap: How to Consume BaseIcon and BaseCTA Components

### **BaseIcon Component**
```javascript
// Import
import { BaseIcon as Icon } from '../Base/index.js';

// Usage in JSX
{iconData && (
  <Icon 
    iconName={iconData.iconName}
    library={iconData.library}
    // optional props like className, size, etc.
  />
)}

// Expected data structure (after camelCase conversion)
iconData = {
  iconName: "rocket",    // from API: "icon_name": "rocket"
  library: "fa"          // from API: "library": "fa"
}
```

### **BaseCTA Component**
```javascript
// Import
import { BaseCTA } from '../Base/index.js';

// Usage in JSX
{ctaData?.text && (ctaData?.ctaUrl || ctaData?.ctaPage) && (
  <BaseCTA
    href={ctaData.ctaUrl || ctaData.ctaPage}
    // other props your BaseCTA component accepts
  >
    {ctaData.text}
  </BaseCTA>
)}

// Expected data structure (after camelCase conversion)
ctaData = {
  text: "cta test",                    // from API: "text": "cta test"
  ctaUrl: "https://external.com",      // from API: "cta_url": "https://external.com"
  ctaPage: "/en/fictionary/"           // from API: "cta_page": "/en/fictionary/" (after backend fix)
}
```

### **Key Pattern for Future Components:**
1. **Import** from '../Base/index.js'
2. **Use camelCase** for all prop names (your conversion handles this)
3. **Pass data directly** - no manual conversion needed
4. **Handle conditionals** - check if data exists before rendering
5. **Backend provides URLs** - not IDs that need conversion

This pattern works for any Wagtail block that gets snake_case → camelCase conversion in your frontend.