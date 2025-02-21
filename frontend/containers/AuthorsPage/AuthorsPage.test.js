// AuthorsPage.test.js
import React from 'react';
import { renderWithContext } from '../../test-utils/test-wrapper';
import AuthorsPage from './AuthorsPage';
import { getComponentProps } from '../../utils/testUtils';

describe('<AuthorsPage />', () => {
  it('renders AuthorsPage', () => {
    const mockProps = getComponentProps(AuthorsPage);
    
    const { container } = renderWithContext(<AuthorsPage />, {
      pageContextProps: mockProps
    });
    
    expect(container.firstChild).not.toBeNull();
  });
});