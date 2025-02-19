// NotFoundPagePage.test.js
import React from 'react';
import { renderWithContext } from '../../test-utils/test-wrapper';
import NotFoundPagePage from './NotFoundPagePage';
import { getComponentProps } from '../../utils/testUtils';

describe('<NotFoundPagePage />', () => {
  it('renders NotFoundPagePage', () => {
    const mockProps = getComponentProps(NotFoundPagePage);
    
    const { container } = renderWithContext(<NotFoundPagePage />, {
      pageContextProps: mockProps
    });
    
    expect(container.firstChild).not.toBeNull();
  });
});