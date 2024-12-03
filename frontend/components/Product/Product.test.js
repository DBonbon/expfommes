import { render, /* screen */ } from '@testing-library/react';
import Product from './';
// import data from './Product.data';

describe('<Product />', () => {
    it('Renders an empty Product', () => {
        render(<Product />);
    });

    // it('Renders Product with data', () => {
    //     const { container } = render(<Product {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
