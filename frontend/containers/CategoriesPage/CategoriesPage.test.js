// CategoriesPage.test.js
import React from 'react';
import { renderWithContext } from '../../test-utils/test-wrapper';
import CategoriesPage from './CategoriesPage';
import { getComponentProps } from '../../utils/testUtils';

describe('<CategoriesPage />', () => {
  it('renders CategoriesPage', () => {
    const mockProps = getComponentProps(CategoriesPage);
    
    const { container } = renderWithContext(<CategoriesPage />, {
      pageContextProps: mockProps
    });
    
    expect(container.firstChild).not.toBeNull();
  });
});