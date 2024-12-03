import { render, /* screen */ } from '@testing-library/react';
import PageTitle from './';
// import data from './PageTitle.data';

describe('<PageTitle />', () => {
    it('Renders an empty PageTitle', () => {
        render(<PageTitle />);
    });

    // it('Renders PageTitle with data', () => {
    //     const { container } = render(<PageTitle {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
