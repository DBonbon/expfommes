// CategoriesPage.test.js
import React from 'react';
import { renderWithContext } from '../../test-utils/test-wrapper';
import CategoriesPage from './CategoriesPage';

describe('<CategoriesPage />', () => {
  it('renders CategoriesPage', () => {
    const mockProps = {
      component_name: "CategoriesPage",
      component_props: {
        title: "Categories Page",
        intro: "<p>Browse all categories</p>",
        // Removed products and sidebar props
        // Keep empty articles array to prevent errors
        articles: []
      }
    };
   
    const { container } = renderWithContext(<CategoriesPage />, {
      pageContextProps: mockProps
    });
   
    expect(container.firstChild).not.toBeNull();
  });
});