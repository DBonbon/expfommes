import { render, /* screen */ } from '@testing-library/react';
import AuthorsPage from './';
// import data from './AuthorsPage.data';

describe('<AuthorsPage />', () => {
    it('Renders an empty AuthorsPage', () => {
        render(<AuthorsPage />);
    });

    // it('Renders AuthorsPage with data', () => {
    //     const { container } = render(<AuthorsPage {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
