import { render, /* screen */ } from '@testing-library/react';
import BaseAvatar from './';
// import data from './BaseAvatar.data';

describe('<BaseAvatar />', () => {
    it('Renders an empty BaseAvatar', () => {
        render(<BaseAvatar />);
    });

    // it('Renders BaseAvatar with data', () => {
    //     const { container } = render(<BaseAvatar {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
