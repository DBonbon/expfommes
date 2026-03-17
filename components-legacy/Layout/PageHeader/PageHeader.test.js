import { render, /* screen */ } from '@testing-library/react';
import PageHeader from './';
// import data from './PageHeader.data';

describe('<PageHeader />', () => {
    it('Renders an empty PageHeader', () => {
        render(<PageHeader />);
    });

    // it('Renders PageHeader with data', () => {
    //     const { container } = render(<PageHeader {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
