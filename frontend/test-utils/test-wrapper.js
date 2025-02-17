// test-utils/test-wrapper.js
import { render } from '@testing-library/react';
import { PageContextProvider } from '../api/PageContext';

// Mock router setup
const mockRouter = {
    route: '/',
    pathname: '/',
    query: {},
    asPath: '/',
    push: jest.fn(),
    replace: jest.fn(),
    reload: jest.fn(),
    back: jest.fn(),
    prefetch: jest.fn(),
    events: {
        on: jest.fn(),
        off: jest.fn(),
        emit: jest.fn()
    },
    locale: 'en',
    locales: ['en', 'fr'],
    defaultLocale: 'en'
};

// Mock Next.js useRouter
jest.mock('next/router', () => ({
    useRouter: () => mockRouter
}));

// Base mock data that any page might need
export const defaultMockData = {
    // SEO related props
    seoMetaRobots: { value: 'index,follow' },
    seoMetaTitle: { value: 'Test Page' },
    seoMetaDescription: { value: 'Test Description' },
    canonicalLink: 'https://test.com',
    
    // Locale related props
    available_locales: [
        { languageCode: 'en', languageName: 'English' },
        { languageCode: 'fr', languageName: 'French' }
    ],
    current_locale: { languageCode: 'en', languageName: 'English' },
    translations: []
};

// Global fetch mock
if (typeof global.fetch === 'undefined') {
    global.fetch = jest.fn(() =>
        Promise.resolve({
            json: () => Promise.resolve({})
        })
    );
}

// Unified render function
export function renderWithContext(ui, {
    pageContextProps = {},
    ...renderOptions
} = {}) {
    const pageContext = { ...defaultMockData, ...pageContextProps };

    function Wrapper({ children }) {
        return (
            <PageContextProvider value={pageContext}>
                {children}
            </PageContextProvider>
        );
    }

    return render(ui, { wrapper: Wrapper, ...renderOptions });
}