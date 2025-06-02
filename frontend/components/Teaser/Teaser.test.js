import { render, /* screen */ } from '@testing-library/react';
import Teaser from './';
// import data from './Teaser.data';

describe('<Teaser />', () => {
    it('Renders an empty Teaser', () => {
        render(<Teaser />);
    });

    // it('Renders Teaser with data', () => {
    //     const { container } = render(<Teaser {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
