import { render, /* screen */ } from '@testing-library/react';
import Game from './';
// import data from './Game.data';

describe('<Game />', () => {
    it('Renders an empty Game', () => {
        render(<Game />);
    });

    // it('Renders Game with data', () => {
    //     const { container } = render(<Game {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
