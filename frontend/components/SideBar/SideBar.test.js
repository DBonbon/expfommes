import { render, /* screen */ } from '@testing-library/react';
import SideBar from './';
// import data from './SideBar.data';

describe('<SideBar />', () => {
    it('Renders an empty SideBar', () => {
        render(<SideBar />);
    });

    // it('Renders SideBar with data', () => {
    //     const { container } = render(<SideBar {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
