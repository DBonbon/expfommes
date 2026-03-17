import { render, /* screen */ } from '@testing-library/react';
import CodeBlock from './';
// import data from './CodeBlock.data';

describe('<CodeBlock />', () => {
    it('Renders an empty CodeBlock', () => {
        render(<CodeBlock />);
    });

    // it('Renders CodeBlock with data', () => {
    //     const { container } = render(<CodeBlock {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
