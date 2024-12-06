import { render, /* screen */ } from '@testing-library/react';
import CategoriesPage from './';
// import data from './CategoriesPage.data';

describe('<CategoriesPage />', () => {
    it('Renders an empty CategoriesPage', () => {
        render(<CategoriesPage />);
    });

    // it('Renders CategoriesPage with data', () => {
    //     const { container } = render(<CategoriesPage {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
