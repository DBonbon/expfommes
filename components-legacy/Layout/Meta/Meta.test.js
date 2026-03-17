import { render, /* screen */ } from '@testing-library/react';
import Meta from '.';
// import data from './Meta.data';

describe('<Meta />', () => {
    it('Renders an empty Meta', () => {
        render(<Meta />);
    });

    // it('Renders Meta with data', () => {
    //     const { container } = render(<Meta {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
