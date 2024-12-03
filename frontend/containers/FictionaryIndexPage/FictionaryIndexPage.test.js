import { render, /* screen */ } from '@testing-library/react';
import FictionaryIndexPage from './';
// import data from './FictionaryIndexPage.data';

describe('<FictionaryIndexPage />', () => {
    it('Renders an empty FictionaryIndexPage', () => {
        render(<FictionaryIndexPage />);
    });

    // it('Renders FictionaryIndexPage with data', () => {
    //     const { container } = render(<FictionaryIndexPage {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
