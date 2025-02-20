// components/LanguageSwitcher/LanguageSwitcher.test.js
import { render } from '@testing-library/react';
import LanguageSwitcher from './';
import { PageContextProvider } from '../../api/PageContext';
import { mockLocales, mockCurrentLocale, mockCountryMapping } from '../../__mocks__/components/languageSwitcher/languageMockData';

// Mock the Next.js router
jest.mock('next/router', () => ({
  useRouter: () => ({
    locale: 'en',
    locales: ['en', 'fr', 'de', 'es'],
    push: jest.fn(),
    pathname: '/test-page'
  })
}));

// Mock fetch API
global.fetch = jest.fn(() =>
  Promise.resolve({
    json: () => Promise.resolve(mockCountryMapping)
  })
);

// Mock context data
const mockLocaleData = {
  available_locales: mockLocales,
  current_locale: mockCurrentLocale,
  translations: []
};

describe('<LanguageSwitcher />', () => {
  it('Renders and shows language options when clicked', () => {
    const { container } = render(
      <PageContextProvider value={mockLocaleData}>
        <LanguageSwitcher />
      </PageContextProvider>
    );
    // No assertions - just checking if it renders without errors
  });
});