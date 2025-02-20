// utils/testUtils.js
import * as React from 'react';
import { defaultMockData, categoriesMockData } from '../__mocks__/index';

export function getComponentNameFromTestPath(testPath) {
  const match = testPath.match(/\/([^/]+)\/\1\.test\.js$/);
  return match ? match[1] : 'Unknown';
}

export function getComponentProps(Component) {
  const componentName = Component.displayName || Component.name;
  const unwrappedName = componentName.replace(/^Base\((.+)\)$/, '$1');

  if (componentName.includes('CategoriesPage') || unwrappedName === 'CategoriesPage') {
    return categoriesMockData;
  }

  const propTypes = Component.propTypes || {};
  const mockProps = {};

  Object.keys(propTypes).forEach(propName => {
    switch (propName) {
      case 'seo':
        mockProps.seo = defaultMockData.seo;
        break;
      case 'locales':
        mockProps.locales = defaultMockData.locales;
        break;
      default:
        mockProps[propName] = generateMockValue(propTypes[propName], propName);
    }
  });

  return mockProps;
}

function generateMockValue(propType, propName) {
  const typeName = propType?.name || '';
  switch (typeName) {
    case 'string':
      return `Mock ${propName}`;
    case 'number':
      return 42;
    case 'bool':
      return true;
    case 'array':
      return [];
    case 'object':
      return {};
    case 'arrayOf':
      return generateMockArray(propType, propName);
    case 'shape':
      return generateMockShape(propType);
    default:
      return {};
  }
}

function generateMockArray(propType, propName) {
  if (propName.includes('article')) {
    return [{ title: 'Mock Article', slug: 'mock-article' }];
  }
  return [{ id: 1, name: `Mock ${propName}` }];
}

function generateMockShape(propType) {
  return {};
}
