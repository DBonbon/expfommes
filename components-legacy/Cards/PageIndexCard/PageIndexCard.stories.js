/* global module */

import React from 'react';
import PageIndexCard from './PageIndexCard';
import data from './PageIndexCard.data';

const PageIndexCardStory = {
    title: 'Components/PageIndexCard',
    component: PageIndexCard,
};
export default PageIndexCardStory;

export const PageIndexCardWithData = () => <PageIndexCard {...data} />;
export const PageIndexCardWithoutData = () => <PageIndexCard />;
