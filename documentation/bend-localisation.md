# Localisation



## initial setup:

install ä:

docker-compose exec python bash

pip install wagtail_localize


the documentation below is relatively stright forward:

    https://github.com/Frojd/Wagtail-Pipit/blob/main/docs/adding-multi-language-support.md


## Exposing the localization from the backend:

the next challange is to serialize the locales in the menu. 

for this we need to modify the 

## backend:

nextjs.api.py:



    from wagtail.models import Locale
    ...
    # Helper function to get the display name from language_code
    def get_language_name(language_code):
        for code, name in settings.WAGTAIL_CONTENT_LANGUAGES:
            if code == language_code:
                return name
        return language_code  # Fallback to language_code if not found
    
    # Updated serializer to use language_name instead of display_name
    class LocaleListSerializer(serializers.Serializer):
        language_code = serializers.CharField()
        language_name = serializers.SerializerMethodField()
    
        def get_language_name(self, obj):
            return get_language_name(obj.language_code)
    
    # API ViewSet to list locales
    class LocaleListAPIViewSet(BaseAPIViewSet):
        model = Locale  # Explicitly set the Locale model
    
        def listing_view(self, request):
            # Fetch locales using the Wagtail Locale model
            locales = Locale.objects.all()
            serializer = LocaleListSerializer(locales, many=True)
            return Response(serializer.data)
    
        @classmethod
        def get_urlpatterns(cls):
            return [
                path("", cls.as_view({"get": "listing_view"}), name="listing"),
            ]
    
    # Register the endpoint
    api_router.register_endpoint("locales", LocaleListAPIViewSet)

at this point it's done. go to the front end it should stream pages with language-code, 

ex: homapage/fr


## set up translation in the admin surface:

**NB - add to middleware:**

    'django.middleware.csrf.CsrfViewMiddleware'


this is necessaery for the admin to save the translations. without this it'll raise an error. 

this sets up the frontend with the language routing with the langugge. 



## Frontend settings:

Frontend Localization with i18next

In projects where content translations are primarily handled by Wagtail but certain static UI elements (e.g., buttons, labels) need localization in the frontend, i18next provides an effective solution. This setup allows the frontend to dynamically display localized UI text based on the user’s selected language or URL path.
Step-by-Step Guide to Frontend Localization with i18next

1. **Setting Up i18next**

Create an i18n directory in your frontend project.
In i18n/index.js, initialize i18next with configurations for each language, specifying available translations and a fallback language.

Example (i18n/index.js):
```

import i18next from 'i18next';
import en from './translations/en.json';
import fr from './translations/fr.json';

// Detect language from URL path
const getLanguageFromPath = () => {
    if (typeof window !== 'undefined') {
        const path = window.location.pathname;
        if (path.startsWith('/fr')) return 'fr';
        if (path.startsWith('/en')) return 'en';
    }
    return 'en'; // default language
};

i18next.init({
    lng: getLanguageFromPath(),
    fallbackLng: ['en'],
    resources: {
        en: { translation: en },
        fr: { translation: fr },
    },
});

export default i18next;
```

**2. Creating Translation Files**

In the i18n/translations directory, create JSON files for each language. These files will store the translation keys and values for UI elements.

Example French translation file (i18n/translations/fr.json):

```
{
    "readMore": "En savoir plus"
}
```

**3. Using i18n in Components**

In your components, import i18n and use i18n.t('key') to fetch the localized text based on the current language. This function will look for the specified key in the active language’s JSON file and return the corresponding text.

Example usage in BaseCard.js:

```
import React from 'react';
import i18n from '../i18n'; // Adjust the path if necessary
import Link from 'next/link';

const BaseCard = () => {
    return (
        <div className="card">
            {/* Localized "Read More" text */}
            <Link href='https://www.google.com' className="px-4 py-3 text-black hover:text-blue-600">
                {i18n.t('readMore', 'Read more')} →
            </Link>
        </div>
    );
};

export default BaseCard;
````

**Why This Setup is Useful**

By using i18next on the frontend, you allow for consistent, flexible UI translations that dynamically match the page’s language without duplicating Wagtail's content translations. This approach is helpful for static interface elements that Wagtail doesn’t manage, ensuring the frontend reflects the language settings seamlessly.


## frontend:

api/wagtail.js:

    // function to fetch locales:
    export async function getLocales() {
        // Correct URL based on your API structure
        const url = `${API_URL}/v1/locales/`;  // Ensure consistency with the actual API endpoint
        const res = await getRequest(url);  // Fetch using the corrected API path
    
        return res.json;  // Return the response as expected
    }


[...path].js

    import { getPage, getRedirect, getPrimaryPages, getSecondaryPages, getLocales, WagtailApiResponseError } from '../api/wagtail';
    
    export default function CatchAllPage({ componentName, componentProps, primaryPages, locales }) {
        const Component = LazyContainers[componentName];
        if (!Component) {
            return <h1>Component {componentName} not found</h1>;
        }
        return (
            <>
                {/* Pass locales to Header */}
                {<Header primaryPages={primaryPages} locales={locales} />}  {/* locales passed here */}
                <Component {...componentProps} />
            </>
        );
    }
    
    ...
    
    // Initialize arrays for primary pages and locales
        let primaryPages = [];
        let locales = [];
    
    
    } catch (err) {
            console.error('Error fetching primary pages:', err);
        }
    
        // Fetch locales after primary pages are fetched
        try {
            console.log('Fetching locales...');
            locales = await getLocales();  // Fetch locales
            console.log('Fetched locales:', locales);  // Log the fetched locales
        } catch (err) {
            console.error('Error fetching locales:', err);
        }
    
    ...
    
    // Pass both primaryPages and locales as props
            return { props: { componentName, componentProps, primaryPages, locales } };
        } catch (err) {
            if (!(err instanceof WagtailApiResponseError)) {
                console.error('Error fetching page:', err);
                throw err;
            }
            return { props: {} };
        }


The header.js:

    const Header = ({ primaryPages = [], locales = [] }) => {  // Add locales here
        if (primaryPages.length === 0) {
            return (
                <header>
                    <Navbar locales={locales} />  {/* Pass locales here */}
                </header>
            );
        }


Navbar.js

     </li>
                    ))}
                    {/* Pass locales to LanguageSwitcher */}
                    <li className={styles.LanguageSwitcher}>
                        <LanguageSwitcher locales={locales} />
                    </li>
                </ul>
    


LanguageSwitcher.js;

    import React from 'react';
    import PropTypes from 'prop-types';
    import s from './LanguageSwitcher.module.css'; // Assuming you have a CSS module for styling
    import { useRouter } from 'next/router';
    
    const LanguageSwitcher = ({ locales = [] }) => {
        const router = useRouter();  // Use Next.js router to get the current route
        const currentPath = router.asPath;  // Get the current path (e.g., /en/my-authors)
    
        // Function to construct a URL with the selected language
        const getLocalizedPath = (localeCode) => {
            // Strip the existing language code from the current path
            const pathWithoutLang = currentPath.replace(/^\/[a-z]{2}/, '');
            // Return the new path with the selected language code prepended
            return `/${localeCode}${pathWithoutLang}`;
        };
    
        return (
            <div className={s.Root}>
                {/* Language toggle */}
                <ul className={s.LanguageList}>
                    {locales.map((locale) => (
                        <li key={locale.languageCode} className={s.LanguageItem}>
                            {/* Use getLocalizedPath to create the correct URL */}
                            <a href={getLocalizedPath(locale.languageCode)} className={s.LanguageLink}>
                                {locale.languageName}
                            </a>
                        </li>
                    ))}
                </ul>
            </div>
        );
    };
    
    LanguageSwitcher.propTypes = {
        locales: PropTypes.arrayOf(
            PropTypes.shape({
                languageCode: PropTypes.string.isRequired,
                languageName: PropTypes.string.isRequired,
            })
        ),
    };
    
    export default LanguageSwitcher;


NB - styling should be added to this, i.e. flags dropdown menu etc'


