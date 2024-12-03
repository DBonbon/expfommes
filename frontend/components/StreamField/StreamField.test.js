import { render, /* screen */ } from '@testing-library/react';
import StreamField from './';
// import data from './StreamField.data';

describe('<StreamField />', () => {
    it('Renders an empty StreamField', () => {
        render(<StreamField />);
    });

    // it('Renders StreamField with data', () => {
    //     const { container } = render(<StreamField {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
