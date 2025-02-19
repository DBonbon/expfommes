// utils/testUtils.js
import * as React from 'react';
import { mockDataByType, generateMockData } from '../__mocks__/containers/mockDataByType';
import { categoriesPageMockData } from '../__mocks__/containers/categoriesMockData';

export function getComponentNameFromTestPath(testPath) {
  const match = testPath.match(/\/([^/]+)\/\1\.test\.js$/);
  return match ? match[1] : 'Unknown';
}

export function getComponentProps(Component) {
  // Get component name
  const componentName = Component.displayName || Component.name;
  
  // Handle basePageWrap components (which might have modified the displayName)
  // This is for basePageWrap(CategoriesPage) case
  const unwrappedName = componentName.replace(/^Base\((.+)\)$/, '$1');
  
  // Special handling for CategoriesPage component
  if (componentName === 'CategoriesPage' || 
      unwrappedName === 'CategoriesPage' ||
      componentName.includes('CategoriesPage')) {
    return categoriesPageMockData;
  }
  
  // Check for prop types
  const propTypes = Component.propTypes || {};
  const mockProps = {};
 
  // Map over propTypes and create appropriate mock data
  Object.keys(propTypes).forEach(propName => {
    // Special common cases first
    if (propName === 'seo') {
      mockProps.seo = mockDataByType.seoObject;
    } else if (propName.includes('locale')) {
      mockProps[propName] = mockDataByType.localeObject;
    } else {
      // Generic prop type handling
      const propTypeName = propTypes[propName].name || '';
     
      switch (propTypeName) {
        case 'string':
          mockProps[propName] = mockDataByType.string;
          break;
        case 'number':
          mockProps[propName] = mockDataByType.number;
          break;
        case 'bool':
          mockProps[propName] = mockDataByType.boolean;
          break;
        case 'array':
          // For arrays, dynamically determine content type based on prop name
          if (propName.includes('article')) {
            // Define a generic article schema
            const articleSchema = {
              title: 'string',
              slug: 'string',
              excerpt: 'string',
              // Add more fields as needed
            };
            mockProps[propName] = generateMockData([articleSchema, 3]);
          } else {
            mockProps[propName] = mockDataByType.array;
          }
          break;
        case 'object':
          // For objects, determine appropriate schema based on prop name
          if (propName.includes('article')) {
            const articleSchema = {
              title: 'string',
              slug: 'string',
              excerpt: 'string',
              // Add more fields as needed
            };
            mockProps[propName] = generateMockData(articleSchema);
          } else {
            mockProps[propName] = mockDataByType.object;
          }
          break;
        case 'arrayOf':
          // For arrayOf, determine item type and generate array
          const itemType = determineArrayItemType(propTypes[propName], propName);
          mockProps[propName] = generateMockData([itemType, 3]);
          break;
        case 'shape':
          // For shape, extract shape definition and generate object
          const shape = extractPropTypeShape(propTypes[propName]);
          mockProps[propName] = generateMockData(shape);
          break;
        default:
          // For unknown types, use default object
          mockProps[propName] = mockDataByType.object;
      }
    }
  });
 
  return mockProps;
}

// Helper to determine array item type
function determineArrayItemType(arrayPropType, propName) {
  // Try to extract item type from PropType definition
  // This is a simplified implementation
 
  if (propName.includes('article')) {
    return {
      title: 'string',
      slug: 'string',
      excerpt: 'string'
    };
  }
 
  // Default to simple object
  return { id: 'number', name: 'string' };
}

// Helper to extract shape from PropType
function extractPropTypeShape(shapePropType) {
  // In real implementation, you would parse the PropType structure
  // This is a simplified version
 
  // Default to empty object
  return {};
}