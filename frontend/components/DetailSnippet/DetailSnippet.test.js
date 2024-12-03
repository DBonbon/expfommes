import { render, /* screen */ } from '@testing-library/react';
import DetailSnippet from './';
// import data from './DetailSnippet.data';

describe('<DetailSnippet />', () => {
    it('Renders an empty DetailSnippet', () => {
        render(<DetailSnippet />);
    });

    // it('Renders DetailSnippet with data', () => {
    //     const { container } = render(<DetailSnippet {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
