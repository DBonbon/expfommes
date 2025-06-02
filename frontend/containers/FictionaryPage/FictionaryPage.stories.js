/* global module */

import React from 'react';
import FictionaryPage from './FictionaryPage';
import data from './FictionaryPage.data';

const FictionaryPageStory = {
    title: 'Containers/FictionaryPage',
    component: FictionaryPage,
};
export default FictionaryPageStory;

export const FictionaryPageWithData = () => <FictionaryPage {...data} />;
export const FictionaryPageWithoutData = () => <FictionaryPage />;
