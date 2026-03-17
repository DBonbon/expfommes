import { render, /* screen */ } from '@testing-library/react';
import BaseCTA from './';
// import data from './BaseCTA.data';

describe('<BaseCTA />', () => {
    it('Renders an empty BaseCTA', () => {
        render(<BaseCTA />);
    });

    // it('Renders BaseCTA with data', () => {
    //     const { container } = render(<BaseCTA {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
