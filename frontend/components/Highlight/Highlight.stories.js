/* global module */

import React from 'react';
import Highlight from './Highlight';
import data from './Highlight.data';

const HighlightStory = {
    title: 'Components/Highlight',
    component: Highlight,
};
export default HighlightStory;

export const HighlightWithData = () => <Highlight {...data} />;
export const HighlightWithoutData = () => <Highlight />;
