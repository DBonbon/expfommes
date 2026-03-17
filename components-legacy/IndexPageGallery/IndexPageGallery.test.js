import { render, /* screen */ } from '@testing-library/react';
import IndexPageGallery from './';
// import data from './IndexPageGallery.data';

describe('<IndexPageGallery />', () => {
    it('Renders an empty IndexPageGallery', () => {
        render(<IndexPageGallery />);
    });

    // it('Renders IndexPageGallery with data', () => {
    //     const { container } = render(<IndexPageGallery {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
