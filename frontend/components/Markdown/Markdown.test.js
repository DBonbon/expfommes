import { render, /* screen */ } from '@testing-library/react';
import Markdown from './';
// import data from './Markdown.data';

describe('<Markdown />', () => {
    it('Renders an empty Markdown', () => {
        render(<Markdown />);
    });

    // it('Renders Markdown with data', () => {
    //     const { container } = render(<Markdown {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
