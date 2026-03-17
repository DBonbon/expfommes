import { render, /* screen */ } from '@testing-library/react';
import HeaderActions from './';
// import data from './HeaderActions.data';

describe('<HeaderActions />', () => {
    it('Renders an empty HeaderActions', () => {
        render(<HeaderActions />);
    });

    // it('Renders HeaderActions with data', () => {
    //     const { container } = render(<HeaderActions {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
