import { render, /* screen */ } from '@testing-library/react';
import PageIntro from './';
// import data from './PageIntro.data';

describe('<PageIntro />', () => {
    it('Renders an empty PageIntro', () => {
        render(<PageIntro />);
    });

    // it('Renders PageIntro with data', () => {
    //     const { container } = render(<PageIntro {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
