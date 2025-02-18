// components/Sidebar/Sidebar.test.js
import { render /* screen */ } from '@testing-library/react';
import SideBar from './';
import { mockSidebarItems } from '../../__mocks__/components/sidebar/sidebarData';

describe('<SideBar />', () => {
    it('Renders an empty SideBar', () => {
        const { container } = render(<SideBar />);
        // No assertions - just checking if it renders without errors
    });

    it('Renders SideBar with data', () => {
        const { container } = render(<SideBar items={mockSidebarItems} />);
        // No assertions - just checking if it renders without errors
    });
});