/* global module */

import React from 'react';
import PageHeader from './PageHeader';
import data from './PageHeader.data';

const PageHeaderStory = {
    title: 'Components/PageHeader',
    component: PageHeader,
};
export default PageHeaderStory;

export const PageHeaderWithData = () => <PageHeader {...data} />;
export const PageHeaderWithoutData = () => <PageHeader />;
