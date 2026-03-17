import { render, /* screen */ } from '@testing-library/react';
import ButtonTest from './';
// import data from './ButtonTest.data';

describe('<ButtonTest />', () => {
    it('Renders an empty ButtonTest', () => {
        render(<ButtonTest />);
    });

    // it('Renders ButtonTest with data', () => {
    //     const { container } = render(<ButtonTest {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
