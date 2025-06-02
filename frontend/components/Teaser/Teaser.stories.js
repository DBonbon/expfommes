/* global module */

import React from 'react';
import Teaser from './Teaser';
import data from './Teaser.data';

const TeaserStory = {
    title: 'Components/Teaser',
    component: Teaser,
};
export default TeaserStory;

export const TeaserWithData = () => <Teaser {...data} />;
export const TeaserWithoutData = () => <Teaser />;
