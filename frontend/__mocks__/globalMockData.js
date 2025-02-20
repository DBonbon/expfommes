// __mocks__/globalMockData.js
import { defaultSeoData } from './containers/seoData';
import { mockLanguageData } from './components/languageSwitcher/languageMockData';

export const defaultMockData = {
  seo: defaultSeoData,
  locales: mockLanguageData.locales,
  current_locale: mockLanguageData.currentLocale,
  country_mapping: mockLanguageData.countryMapping,
  translations: mockLanguageData.translations
};
