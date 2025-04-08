// ./pages/[...path].js - DIAGNOSTIC VERSION
import querystring from 'querystring';
import { getPage, getRedirect, getPrimaryPages, getSecondaryPages, getLocales, WagtailApiResponseError } from '../api/wagtail';
import { PageContextProvider } from '../api/PageContext';
import LazyContainers from '../containers/LazyContainers';
import Layout from '../components/Layout';

// This will run on both client and server
console.log('+++++ [PATH].JS MODULE LOADED +++++');

const isProd = process.env.NODE_ENV === 'production';

export default function CatchAllPage(props) {
    // This will run on the client
    console.log('+++++ CATCHALLPAGE COMPONENT RENDERING WITH PROPS:', props);
    
    const { componentName, componentProps, primaryPages, locales } = props;
    
    console.log('+++++ COMPONENT NAME:', componentName);
    console.log('+++++ LAZY CONTAINERS KEYS:', Object.keys(LazyContainers));
    
    const Component = LazyContainers[componentName];
    
    // Use the correct data structure
    const localeData = {
        available_locales: locales || [],
        current_locale: componentProps?.currentLocale || {
            language_code: "en", 
            language_name: "English"
        },
        translations: componentProps?.translations || []
    };

    if (!Component) {
        console.log('+++++ COMPONENT NOT FOUND FOR NAME:', componentName);
        return <h1>Component {componentName} not found</h1>;
    }

    return (
        <PageContextProvider value={localeData}>
            <Layout 
                primaryPages={primaryPages} 
                locales={locales}
            >
                <Component {...componentProps} />
            </Layout>
        </PageContextProvider>
    );
}

// For SSR - This only runs on the server
export async function getServerSideProps(context) {
    // CRITICAL DIAGNOSTICS
    console.log('===== GETSERVERPROPS CALLED =====');
    console.log('URL:', context.req.url);
    console.log('METHOD:', context.req.method);
    console.log('PATH PARAMS:', context.params);
    
    let path = context.params?.path || [];
    console.log('PATH ARRAY:', path);
    
    // Add explicit handling for login
    if (path[0] === 'login') {
        console.log('===== HANDLING LOGIN ROUTE =====');
        return { 
            props: { 
                componentName: 'LoginPage', 
                componentProps: {},
                primaryPages: [],
                locales: []
            } 
        };
    }
    
    if (path[0] === 'register') {
        console.log('===== HANDLING REGISTER ROUTE =====');
        return { 
            props: { 
                componentName: 'RegisterPage', 
                componentProps: {},
                primaryPages: [],
                locales: []
            } 
        };
    }
    
    if (path[0] === 'profile') {
        console.log('===== HANDLING PROFILE ROUTE =====');
        return { 
            props: { 
                componentName: 'ProfilePage', 
                componentProps: {},
                primaryPages: [],
                locales: []
            } 
        };
    }
    
    // This needs to come BEFORE joining the path
    if (path[0] === 'password-reset') {
        console.log('===== HANDLING PASSWORD RESET ROUTE =====');
        if (path.length === 1) {
            // Simple password reset request page
            return { props: { componentName: 'PasswordResetPage', componentProps: {}, primaryPages: [], locales: [] } };
        } else if (path.length === 3 && path[1] && path[2]) {
            // Password reset confirmation page with uid and token
            return { 
                props: { 
                    componentName: 'PasswordResetConfirmPage', 
                    componentProps: { uid: path[1], token: path[2] },
                    primaryPages: [],
                    locales: []
                } 
            };
        }
    }

    if (path[0] === 'email-verification' && path.length === 2) {
        console.log('===== HANDLING EMAIL VERIFICATION ROUTE =====');
        return { 
            props: { 
                componentName: 'EmailVerificationPage', 
                componentProps: { key: path[1] },
                primaryPages: [],
                locales: []
            } 
        };
    }

    if (path[0] === 'verification-sent') {
        console.log('===== HANDLING VERIFICATION SENT ROUTE =====');
        return { 
            props: { 
                componentName: 'VerificationSentPage', 
                componentProps: {},
                primaryPages: [],
                locales: []
            } 
        };
    }
    
    path = path.join('/');
    console.log('JOINED PATH:', path);

    const { host } = context.req.headers;
    let queryParams = new URL(context.req.url, `https://${host}`).search;
    if (queryParams.indexOf('?') === 0) {
        queryParams = queryParams.substr(1);
    }
    queryParams = querystring.parse(queryParams);
    console.log('QUERY PARAMS:', queryParams);

    // Initialize arrays for primary pages and locales
    let primaryPages = [];
    let locales = [];

    // Fetch primary pages first
    try {
        console.log('FETCHING PRIMARY PAGES...');
        primaryPages = await getPrimaryPages();
        console.log('PRIMARY PAGES FETCHED:', primaryPages.length);

        // Fetch secondary pages for each primary page
        for (const primaryPage of primaryPages) {
            if (primaryPage.url) {
                try {
                    const secondaryPages = await getSecondaryPages(primaryPage.url);
                    primaryPage.secondaryPages = secondaryPages;
                } catch (err) {
                    console.error(`Error fetching secondary pages for ${primaryPage.url}:`, err);
                }
            }
        }
    } catch (err) {
        console.error('Error fetching primary pages:', err);
    }

    // Fetch locales after primary pages are fetched
    try {
        console.log('FETCHING LOCALES...');
        locales = await getLocales();
        console.log('LOCALES FETCHED:', locales.length);
    } catch (err) {
        console.error('Error fetching locales:', err);
    }

    // Try to serve the page
    try {
        console.log('CALLING GETPAGE WITH PATH:', path);
        const {
            json: { componentName, componentProps, redirect, customResponse },
            headers,
        } = await getPage(path, queryParams, {
            headers: {
                cookie: context.req.headers.cookie,
                host,
            },
        });
        
        console.log('GETPAGE SUCCEEDED, COMPONENT NAME:', componentName);

        // Forward any cookie we encounter
        const cookies = headers.get('set-cookie');
        if (cookies) {
            context.res.setHeader('Set-Cookie', cookies);
        }

        // Serve custom response if available
        if (customResponse) {
            console.log('SERVING CUSTOM RESPONSE');
            const { body, body64, contentType } = customResponse;
            context.res.setHeader('Content-Type', contentType);
            context.res.statusCode = 200;
            context.res.write(body64 ? Buffer.from(body64, 'base64') : body);
            context.res.end();
            return { props: {} };
        }

        // Handle redirection if necessary
        if (redirect) {
            console.log('HANDLING REDIRECT TO:', redirect.destination);
            const { destination, isPermanent } = redirect;
            return {
                redirect: {
                    destination: destination,
                    permanent: isPermanent,
                },
            };
        }

        // Pass both primaryPages and locales as props
        console.log('RETURNING PROPS WITH COMPONENT NAME:', componentName);
        return { props: { componentName, componentProps, primaryPages, locales } };
    } catch (err) {
        console.log('GETPAGE FAILED WITH ERROR:', err);
        console.log('ERROR TYPE:', err.constructor.name);
        console.log('ERROR IS WAGTAILAPIRESPONSEERROR:', err instanceof WagtailApiResponseError);
        
        if (!(err instanceof WagtailApiResponseError)) {
            console.error('ERROR FETCHING PAGE:', err);
            throw err;
        }
        
        console.log('RETURNING EMPTY PROPS DUE TO WAGTAILAPIRESPONSEERROR');
        // Return a 404 page instead of empty props
        return { 
            props: { 
                componentName: 'NotFoundPage', 
                componentProps: {},
                primaryPages,
                locales
            } 
        };
    }
}