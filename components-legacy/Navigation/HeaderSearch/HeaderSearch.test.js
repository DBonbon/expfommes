import { render, /* screen */ } from '@testing-library/react';
import HeaderSearch from './';
// import data from './HeaderSearch.data';

describe('<HeaderSearch />', () => {
    it('Renders an empty HeaderSearch', () => {
        render(<HeaderSearch />);
    });

    // it('Renders HeaderSearch with data', () => {
    //     const { container } = render(<HeaderSearch {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
