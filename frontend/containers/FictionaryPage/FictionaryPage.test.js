// FictionaryPage.test.js
import React from 'react';
import { renderWithContext } from '../../test-utils/test-wrapper';
import FictionaryPage from './FictionaryPage';
import { getComponentProps } from '../../utils/testUtils';

describe('<FictionaryPage />', () => {
  it('renders FictionaryPage', () => {
    const mockProps = getComponentProps(FictionaryPage);
    
    const { container } = renderWithContext(<FictionaryPage />, {
      pageContextProps: mockProps
    });
    
    expect(container.firstChild).not.toBeNull();
  });
});