import { render, /* screen */ } from '@testing-library/react';
import PageContent from './';
// import data from './PageContent.data';

describe('<PageContent />', () => {
    it('Renders an empty PageContent', () => {
        render(<PageContent />);
    });

    // it('Renders PageContent with data', () => {
    //     const { container } = render(<PageContent {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
