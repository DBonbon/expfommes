/* global module */

import React from 'react';
import FictionaryIndexPage from './FictionaryIndexPage';
import data from './FictionaryIndexPage.data';

const FictionaryIndexPageStory = {
    title: 'Containers/FictionaryIndexPage',
    component: FictionaryIndexPage,
};
export default FictionaryIndexPageStory;

export const FictionaryIndexPageWithData = () => <FictionaryIndexPage {...data} />;
export const FictionaryIndexPageWithoutData = () => <FictionaryIndexPage />;
