import { render, /* screen */ } from '@testing-library/react';
import ArticleCard from './';
// import data from './ArticleCard.data';

describe('<ArticleCard />', () => {
    it('Renders an empty ArticleCard', () => {
        render(<ArticleCard />);
    });

    // it('Renders ArticleCard with data', () => {
    //     const { container } = render(<ArticleCard {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
