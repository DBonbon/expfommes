import { render, /* screen */ } from '@testing-library/react';
import ImageText from './';
// import data from './ImageText.data';

describe('<ImageText />', () => {
    it('Renders an empty ImageText', () => {
        render(<ImageText />);
    });

    // it('Renders ImageText with data', () => {
    //     const { container } = render(<ImageText {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
