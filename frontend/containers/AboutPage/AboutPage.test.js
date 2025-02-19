// AboutPage.test.js
import React from 'react';
import { renderWithContext } from '../../test-utils/test-wrapper';
import AboutPage from './AboutPage';
import { getComponentProps } from '../../utils/testUtils';

describe('<AboutPage />', () => {
  it('renders AboutPage', () => {
    const mockProps = getComponentProps(AboutPage);
    
    const { container } = renderWithContext(<AboutPage />, {
      pageContextProps: mockProps
    });
    
    expect(container.firstChild).not.toBeNull();
  });
});