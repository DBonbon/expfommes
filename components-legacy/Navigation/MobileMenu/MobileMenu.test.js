import { render, /* screen */ } from '@testing-library/react';
import MobileMenu from './';
// import data from './MobileMenu.data';

describe('<MobileMenu />', () => {
    it('Renders an empty MobileMenu', () => {
        render(<MobileMenu />);
    });

    // it('Renders MobileMenu with data', () => {
    //     const { container } = render(<MobileMenu {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
