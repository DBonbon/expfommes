import { render, /* screen */ } from '@testing-library/react';
import FictionaryPage from './';
// import data from './FictionaryPage.data';

describe('<FictionaryPage />', () => {
    it('Renders an empty FictionaryPage', () => {
        render(<FictionaryPage />);
    });

    // it('Renders FictionaryPage with data', () => {
    //     const { container } = render(<FictionaryPage {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
