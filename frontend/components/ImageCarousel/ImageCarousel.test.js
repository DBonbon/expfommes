import { render, /* screen */ } from '@testing-library/react';
import ImageCarousel from './';
// import data from './ImageCarousel.data';

describe('<ImageCarousel />', () => {
    it('Renders an empty ImageCarousel', () => {
        render(<ImageCarousel />);
    });

    // it('Renders ImageCarousel with data', () => {
    //     const { container } = render(<ImageCarousel {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
