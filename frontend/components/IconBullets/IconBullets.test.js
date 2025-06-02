import { render, /* screen */ } from '@testing-library/react';
import IconBullets from './';
// import data from './IconBullets.data';

describe('<IconBullets />', () => {
    it('Renders an empty IconBullets', () => {
        render(<IconBullets />);
    });

    // it('Renders IconBullets with data', () => {
    //     const { container } = render(<IconBullets {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
