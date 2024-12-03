/* global module */

import React from 'react';
import ArticleIndexPage from './ArticleIndexPage';
import data from './ArticleIndexPage.data';

const ArticleIndexPageStory = {
    title: 'Containers/ArticleIndexPage',
    component: ArticleIndexPage,
};
export default ArticleIndexPageStory;

export const ArticleIndexPageWithData = () => <ArticleIndexPage {...data} />;
export const ArticleIndexPageWithoutData = () => <ArticleIndexPage />;
