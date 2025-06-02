// FictionaryIndexPage.test.js
import React from 'react';
import { renderWithContext } from '../../test-utils/test-wrapper';
import FictionaryIndexPage from './FictionaryIndexPage';
import { getComponentProps } from '../../utils/testUtils';

describe('<FictionaryIndexPage />', () => {
  it('renders FictionaryIndexPage', () => {
    const mockProps = getComponentProps(FictionaryIndexPage);
    
    const { container } = renderWithContext(<FictionaryIndexPage />, {
      pageContextProps: mockProps
    });
    
    expect(container.firstChild).not.toBeNull();
  });
});