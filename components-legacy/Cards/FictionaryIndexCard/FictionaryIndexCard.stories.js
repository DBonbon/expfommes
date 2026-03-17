/* global module */

import React from 'react';
import FictionaryIndexCard from './FictionaryIndexCard';
import data from './FictionaryIndexCard.data';

const FictionaryIndexCardStory = {
    title: 'Components/FictionaryIndexCard',
    component: FictionaryIndexCard,
};
export default FictionaryIndexCardStory;

export const FictionaryIndexCardWithData = () => <FictionaryIndexCard {...data} />;
export const FictionaryIndexCardWithoutData = () => <FictionaryIndexCard />;
