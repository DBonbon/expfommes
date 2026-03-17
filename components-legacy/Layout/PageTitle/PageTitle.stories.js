/* global module */

import React from 'react';
import PageTitle from './PageTitle';
import data from './PageTitle.data';

const PageTitleStory = {
    title: 'Components/PageTitle',
    component: PageTitle,
};
export default PageTitleStory;

export const PageTitleWithData = () => <PageTitle {...data} />;
export const PageTitleWithoutData = () => <PageTitle />;
