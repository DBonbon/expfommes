import { render, screen, fireEvent } from '@testing-library/react';
import LanguageSwitcher from './';
import { PageContextProvider } from '../../api/PageContext';
import { mockLocaleData } from '../../__mocks__/testData';

// Mock Next.js router
jest.mock('next/router', () => ({
    useRouter: jest.fn()
}));

const useRouter = jest.requireMock('next/router').useRouter;

describe('<LanguageSwitcher />', () => {
    beforeEach(() => {
        useRouter.mockImplementation(() => ({
            asPath: '/en/my-authors/',
            push: jest.fn()
        }));
    });

    afterEach(() => {
        jest.clearAllMocks();
    });

    it('Renders and shows language options when clicked', () => {
        render(
            <PageContextProvider value={mockLocaleData}>
                <LanguageSwitcher />
            </PageContextProvider>
        );

        // Click the language switcher button
        const button = screen.getByLabelText('Toggle language menu');
        fireEvent.click(button);

        // Check if languages are displayed
        expect(screen.getByText('English')).toBeInTheDocument();
        expect(screen.getByText('French')).toBeInTheDocument();
    });
});



