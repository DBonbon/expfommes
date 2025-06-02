import { render, /* screen */ } from '@testing-library/react';
import Video from './';
// import data from './Video.data';

describe('<Video />', () => {
    it('Renders an empty Video', () => {
        render(<Video />);
    });

    // it('Renders Video with data', () => {
    //     const { container } = render(<Video {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
