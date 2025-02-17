// components/Layout/Layout.test.js
import { render } from '@testing-library/react';
import Layout from './';
import { PageContextProvider } from '../../api/PageContext';
import { mockLocaleData } from '../../__mocks__/testData';

// __mocks__/testData.js
export const mockLocaleData = {
    available_locales: [
        { languageCode: 'en', languageName: 'English' },
        { languageCode: 'fr', languageName: 'French' }
    ],
    currentLocale: { languageCode: 'en', languageName: 'English' },
    translations: []
};

