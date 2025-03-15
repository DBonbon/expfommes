import { render, /* screen */ } from '@testing-library/react';
import Highlight from './';
// import data from './Highlight.data';

describe('<Highlight />', () => {
    it('Renders an empty Highlight', () => {
        render(<Highlight />);
    });

    // it('Renders Highlight with data', () => {
    //     const { container } = render(<Highlight {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
