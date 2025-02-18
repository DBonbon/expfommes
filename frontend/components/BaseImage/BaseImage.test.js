import { render, /* screen */ } from '@testing-library/react';
import BaseImage from './';
// import data from './BaseImage.data';
import { mockBaseImage } from '../../__mocks__/components/images/imageData';

describe('<BaseImage />', () => {
  it('Renders with mock data', () => {
    render(<BaseImage image={mockBaseImage} />);
  });
});

    // it('Renders BaseImage with data', () => {
    //     const { container } = render(<BaseImage {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
