// components/PageTitle/PageTitle.test.js
import { render } from '@testing-library/react';
import PageTitle from './';
const simpleMock = require('../../utils/simple-mock');

describe('<PageTitle />', () => {
  it('Renders with mock data', () => {
    const mockProps = simpleMock.createPageTitleProps();
    render(<PageTitle {...mockProps} />);
    // If it renders without crashing, the test passes
  });
});