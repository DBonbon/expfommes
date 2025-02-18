// components/ThumbnailGallery/ThumbnailGallery.test.js
import { render /* screen */ } from '@testing-library/react';
import ThumbnailGallery from './';
import { mockCarouselImages } from '../../__mocks__/components/images/imageData';

describe('<ThumbnailGallery />', () => {
    it('Renders an empty ThumbnailGallery', () => {
        const { container } = render(<ThumbnailGallery />);
        // No assertions - just checking if it renders without errors
    });

    it('Renders ThumbnailGallery with data', () => {
        const { container } = render(<ThumbnailGallery images={mockCarouselImages} />);
        // No assertions - just checking if it renders without errors
    });
});