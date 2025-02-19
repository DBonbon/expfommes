// __mocks__/containers/mockDataByType.js
export const mockDataByType = {
  string: "Test string",
  number: 42,
  boolean: true,
  array: [],
  object: {},
  stringArray: ["item1", "item2"],
  objectArray: [{id: 1}, {id: 2}],
  seoObject: {
    seoHtmlTitle: "Test Title",
    seoMetaDescription: "Test description",
    seoMetaRobots: {
      value: "index, follow"
    },
    canonicalLink: "https://test.com"
  },
  localeObject: {
    available_locales: [
      { languageCode: 'en', languageName: 'English' },
      { languageCode: 'fr', languageName: 'French' }
    ],
    current_locale: { languageCode: 'en', languageName: 'English' }
  }
};

// Simple mock data generator function
export function generateMockData(schema) {
  // Handle array schema: [itemSchema, count]
  if (Array.isArray(schema) && schema.length === 2 && typeof schema[1] === 'number') {
    const [itemSchema, count] = schema;
    return Array.from({ length: count }, () => generateMockData(itemSchema));
  }
  
  // Handle object schema
  if (typeof schema === 'object' && schema !== null) {
    const result = {};
    for (const [key, type] of Object.entries(schema)) {
      result[key] = mockDataByType[type] || `Mock ${type}`;
    }
    return result;
  }
  
  // Handle primitive type
  return mockDataByType[schema] || {};
}