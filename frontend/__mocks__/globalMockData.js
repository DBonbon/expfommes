// __mocks__/globalMockData.js
import { defaultSeoData } from './containers/seoData';
import { mockLocales, mockCurrentLocale, mockCountryMapping } from './components/languageSwitcher/languageData';

export const defaultMockData = {
  seo: defaultSeoData,
  available_locales: mockLocales,
  current_locale: mockLocales.find(locale => locale.languageCode === mockCurrentLocale) || mockLocales[0],
  translations: [],
  // Any other global data your pages might need
};