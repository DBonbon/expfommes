/* global module */

import React from 'react';
import PageContent from './PageContent';
import data from './PageContent.data';

const PageContentStory = {
    title: 'Components/PageContent',
    component: PageContent,
};
export default PageContentStory;

export const PageContentWithData = () => <PageContent {...data} />;
export const PageContentWithoutData = () => <PageContent />;
