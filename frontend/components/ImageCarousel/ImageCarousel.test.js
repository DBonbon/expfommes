// components/ImageCarousel/ImageCarousel.test.js
import { render } from '@testing-library/react';
import ImageCarousel from './';
import { mockCarouselImages } from '../../__mocks__/components/images/imageData';

// Mock next/image
jest.mock('next/image', () => ({
  __esModule: true,
  default: (props) => {
    return <img src={props.src || ''} alt={props.alt || ''} />
  },
}));

describe('<ImageCarousel />', () => {
  it('Renders with mock data', () => {
    render(<ImageCarousel value={mockCarouselImages} />);
  });
  
  it('Handles empty props gracefully', () => {
    render(<ImageCarousel />);
  });
});

    // it('Renders ImageCarousel with data', () => {
    //     const { container } = render(<ImageCarousel {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
