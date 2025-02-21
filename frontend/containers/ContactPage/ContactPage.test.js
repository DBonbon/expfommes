// ContactPage.test.js
import React from 'react';
import { renderWithContext } from '../../test-utils/test-wrapper';
import ContactPage from './ContactPage';
import { getComponentProps } from '../../utils/testUtils';

describe('<ContactPage />', () => {
  it('renders ContactPage', () => {
    const mockProps = getComponentProps(ContactPage);
    
    const { container } = renderWithContext(<ContactPage />, {
      pageContextProps: mockProps
    });
    
    expect(container.firstChild).not.toBeNull();
  });
});