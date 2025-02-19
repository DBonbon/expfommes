import { render } from '@testing-library/react';
import Layout from './';
import { PageContextProvider } from '../../api/PageContext';
import { mockLocaleData } from '../../__mocks__/testData';
import nextRouterMock from 'next-router-mock'; // Use global mock

describe('<Layout />', () => {
  beforeEach(() => {
    nextRouterMock.push('/');
  });

  it('Renders with minimal setup', () => {
    render(
      <PageContextProvider value={mockLocaleData}>
        <Layout primaryPages={[]} locales={mockLocaleData.available_locales} />
      </PageContextProvider>
    );
  });
});
