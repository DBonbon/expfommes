// components/ImageText/ImageText.test.js
import { render } from '@testing-library/react';
import ImageText from './';
import { mockImageText } from '../../__mocks__/components/images/imageData';

// Mock next/image
jest.mock('next/image', () => ({
  __esModule: true,
  default: (props) => {
    return <img src={props.src || ''} alt={props.alt || ''} />
  },
}));

describe('<ImageText />', () => {
  it('Renders with mock data', () => {
    render(<ImageText value={mockImageText} />);
  });
  
  it('Handles empty props gracefully', () => {
    render(<ImageText />);
  });
});


    // it('Renders ImageText with data', () => {
    //     const { container } = render(<ImageText {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
