import { render, /* screen */ } from '@testing-library/react';
import GameDetails from './';
// import data from './GameDetails.data';

describe('<GameDetails />', () => {
    it('Renders an empty GameDetails', () => {
        render(<GameDetails />);
    });

    // it('Renders GameDetails with data', () => {
    //     const { container } = render(<GameDetails {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
