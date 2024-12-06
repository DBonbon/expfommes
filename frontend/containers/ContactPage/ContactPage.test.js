import { render, /* screen */ } from '@testing-library/react';
import ContactPage from './';
// import data from './ContactPage.data';

describe('<ContactPage />', () => {
    it('Renders an empty ContactPage', () => {
        render(<ContactPage />);
    });

    // it('Renders ContactPage with data', () => {
    //     const { container } = render(<ContactPage {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
