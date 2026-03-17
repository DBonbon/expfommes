import { render, /* screen */ } from '@testing-library/react';
import PageIndexCard from './';
// import data from './PageIndexCard.data';

describe('<PageIndexCard />', () => {
    it('Renders an empty PageIndexCard', () => {
        render(<PageIndexCard />);
    });

    // it('Renders PageIndexCard with data', () => {
    //     const { container } = render(<PageIndexCard {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
