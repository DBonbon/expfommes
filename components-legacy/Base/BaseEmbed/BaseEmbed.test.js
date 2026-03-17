import { render, /* screen */ } from '@testing-library/react';
import BaseEmbed from './';
// import data from './BaseEmbed.data';

describe('<BaseEmbed />', () => {
    it('Renders an empty BaseEmbed', () => {
        render(<BaseEmbed />);
    });

    // it('Renders BaseEmbed with data', () => {
    //     const { container } = render(<BaseEmbed {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
