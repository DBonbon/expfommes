import { render, /* screen */ } from '@testing-library/react';
import footer from './';
// import data from './footer.data';

describe('<footer />', () => {
    it('Renders an empty footer', () => {
        render(<footer />);
    });

    // it('Renders footer with data', () => {
    //     const { container } = render(<footer {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
