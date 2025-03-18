import { render, /* screen */ } from '@testing-library/react';
import Headline from './';
// import data from './Headline.data';

describe('<Headline />', () => {
    it('Renders an empty Headline', () => {
        render(<Headline />);
    });

    // it('Renders Headline with data', () => {
    //     const { container } = render(<Headline {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
