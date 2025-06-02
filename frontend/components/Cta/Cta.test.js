import { render, /* screen */ } from '@testing-library/react';
import Cta from './';
// import data from './Cta.data';

describe('<Cta />', () => {
    it('Renders an empty Cta', () => {
        render(<Cta />);
    });

    // it('Renders Cta with data', () => {
    //     const { container } = render(<Cta {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
