import { render, /* screen */ } from '@testing-library/react';
import BaseIcon from './';
// import data from './BaseIcon.data';

describe('<BaseIcon />', () => {
    it('Renders an empty BaseIcon', () => {
        render(<BaseIcon />);
    });

    // it('Renders BaseIcon with data', () => {
    //     const { container } = render(<BaseIcon {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
