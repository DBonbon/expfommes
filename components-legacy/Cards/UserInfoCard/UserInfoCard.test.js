import { render, /* screen */ } from '@testing-library/react';
import UserInfoCard from './';
// import data from './UserInfoCard.data';

describe('<UserInfoCard />', () => {
    it('Renders an empty UserInfoCard', () => {
        render(<UserInfoCard />);
    });

    // it('Renders UserInfoCard with data', () => {
    //     const { container } = render(<UserInfoCard {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
