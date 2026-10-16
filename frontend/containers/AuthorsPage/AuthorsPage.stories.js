/* global module */

import React from 'react';
import AuthorsPage from './AuthorsPage';
import data from './AuthorsPage.data';

const AuthorsPageStory = {
    title: 'Containers/AuthorsPage',
    component: AuthorsPage,
};
export default AuthorsPageStory;

export const AuthorsPageWithData = () => <AuthorsPage {...data} />;
export const AuthorsPageWithoutData = () => <AuthorsPage />;
