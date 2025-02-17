import { render, /* screen */ } from '@testing-library/react';
import AboutPage from './';
// import data from './AboutPage.data';
// containers/AboutPage/AboutPage.test.js
import { renderWithContext, defaultMockData } from '../../test-utils/test-wrapper';

describe('<AboutPage />', () => {
    it('renders AboutPage', () => {
        renderWithContext(<AboutPage {...defaultMockData} />);
    });
});
