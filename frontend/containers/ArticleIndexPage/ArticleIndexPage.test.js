import { render, /* screen */ } from '@testing-library/react';
import ArticleIndexPage from './';
// import data from './ArticleIndexPage.data';

describe('<ArticleIndexPage />', () => {
    it('Renders an empty ArticleIndexPage', () => {
        render(<ArticleIndexPage />);
    });

    // it('Renders ArticleIndexPage with data', () => {
    //     const { container } = render(<ArticleIndexPage {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
