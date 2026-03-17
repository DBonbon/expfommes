import { render, /* screen */ } from '@testing-library/react';
import FictionaryIndexCard from './';
// import data from './FictionaryIndexCard.data';

describe('<FictionaryIndexCard />', () => {
    it('Renders an empty FictionaryIndexCard', () => {
        render(<FictionaryIndexCard />);
    });

    // it('Renders FictionaryIndexCard with data', () => {
    //     const { container } = render(<FictionaryIndexCard {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
