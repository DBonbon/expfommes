/* global module */

import React from 'react';
import PageIntro from './PageIntro';
import data from './PageIntro.data';

const PageIntroStory = {
    title: 'Components/PageIntro',
    component: PageIntro,
};
export default PageIntroStory;

export const PageIntroWithData = () => <PageIntro {...data} />;
export const PageIntroWithoutData = () => <PageIntro />;
