import { render, /* screen */ } from '@testing-library/react';
import Layout from './';
// import data from './Layout.data';
import { PageContextProvider } from '../../api/PageContext';
import { mockLocaleData } from '../../__mocks__/testData';

describe('<Layout />', () => {
    it('Renders with minimal setup', () => {
        render(
            <PageContextProvider value={mockLocaleData}>
                <Layout primaryPages={[]} locales={mockLocaleData.available_locales} />
            </PageContextProvider>
        );
    });
});
