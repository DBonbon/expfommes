import { render, /* screen */ } from '@testing-library/react';
import iconPicker from './';
// import data from './iconPicker.data';

describe('<iconPicker />', () => {
    it('Renders an empty iconPicker', () => {
        render(<iconPicker />);
    });

    // it('Renders iconPicker with data', () => {
    //     const { container } = render(<iconPicker {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
