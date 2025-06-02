/* global module */

import React from 'react';
import Headline from './Headline';
import data from './Headline.data';

const HeadlineStory = {
    title: 'Components/Headline',
    component: Headline,
};
export default HeadlineStory;

export const HeadlineWithData = () => <Headline {...data} />;
export const HeadlineWithoutData = () => <Headline />;
