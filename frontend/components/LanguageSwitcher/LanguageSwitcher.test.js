import { render, /* screen */ } from '@testing-library/react';
import LanguageSwitcher from './';
// import data from './LanguageSwitcher.data';

describe('<LanguageSwitcher />', () => {
    it('Renders an empty LanguageSwitcher', () => {
        render(<LanguageSwitcher />);
    });

    // it('Renders LanguageSwitcher with data', () => {
    //     const { container } = render(<LanguageSwitcher {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
