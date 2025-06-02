/* global module */

import React from 'react';
import CategoriesPage from './CategoriesPage';
import data from './CategoriesPage.data';

const CategoriesPageStory = {
    title: 'Containers/CategoriesPage',
    component: CategoriesPage,
};
export default CategoriesPageStory;

export const CategoriesPageWithData = () => <CategoriesPage {...data} />;
export const CategoriesPageWithoutData = () => <CategoriesPage />;
