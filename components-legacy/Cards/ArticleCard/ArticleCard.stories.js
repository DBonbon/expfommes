/* global module */

import React from 'react';
import ArticleCard from './ArticleCard';
import data from './ArticleCard.data';

const ArticleCardStory = {
    title: 'Components/ArticleCard',
    component: ArticleCard,
};
export default ArticleCardStory;

export const ArticleCardWithData = () => <ArticleCard {...data} />;
export const ArticleCardWithoutData = () => <ArticleCard />;
