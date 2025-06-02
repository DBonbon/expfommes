// AuthorPage.test.js
import React from 'react';
import { renderWithContext } from '../../test-utils/test-wrapper';
import AuthorPage from './AuthorPage';
import { getComponentProps } from '../../utils/testUtils';

describe('<AuthorPage />', () => {
  it('renders AuthorPage', () => {
    const mockProps = getComponentProps(AuthorPage);
    
    const { container } = renderWithContext(<AuthorPage />, {
      pageContextProps: mockProps
    });
    
    expect(container.firstChild).not.toBeNull();
  });
});