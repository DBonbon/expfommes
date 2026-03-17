import { render, /* screen */ } from '@testing-library/react';
import BaseLogo from './';
// import data from './BaseLogo.data';

describe('<BaseLogo />', () => {
    it('Renders an empty BaseLogo', () => {
        render(<BaseLogo />);
    });

    // it('Renders BaseLogo with data', () => {
    //     const { container } = render(<BaseLogo {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
