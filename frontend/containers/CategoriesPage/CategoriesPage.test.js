// Categories.test.js
import React from 'react';
import { renderWithContext } from '../../test-utils/test-wrapper';
import Categories from './Categories';
import { getComponentProps } from '../../utils/testUtils';

describe('<Categories />', () => {
  it('renders Categories', () => {
    const mockProps = getComponentProps(Categories);
    
    const { container } = renderWithContext(<Categories />, {
      pageContextProps: mockProps
    });
    
    expect(container.firstChild).not.toBeNull();
  });
});