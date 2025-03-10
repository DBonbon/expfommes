import { render, /* screen */ } from '@testing-library/react';
import FeatureBlock from './';
// import data from './FeatureBlock.data';

describe('<FeatureBlock />', () => {
    it('Renders an empty FeatureBlock', () => {
        render(<FeatureBlock />);
    });

    // it('Renders FeatureBlock with data', () => {
    //     const { container } = render(<FeatureBlock {...data} />);
    //     expect(container).toMatchSnapshot();
    // });
});
