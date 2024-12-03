import { render, /* screen */ } from '@testing-library/react';
import ThumbnailGallery from './';
// import data from './ThumbnailGallery.data';

describe('<ThumbnailGallery />', () => {
    it('Renders an empty ThumbnailGallery', () => {
        render(<ThumbnailGallery />);
    });

    // it('Renders ThumbnailGallery with data', () => {
    //     const { container } = render(<ThumbnailGallery {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
