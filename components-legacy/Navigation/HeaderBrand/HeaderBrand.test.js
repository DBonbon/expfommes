import { render, /* screen */ } from '@testing-library/react';
import HeaderBrand from './';
// import data from './HeaderBrand.data';

describe('<HeaderBrand />', () => {
    it('Renders an empty HeaderBrand', () => {
        render(<HeaderBrand />);
    });

    // it('Renders HeaderBrand with data', () => {
    //     const { container } = render(<HeaderBrand {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
