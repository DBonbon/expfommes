/* global module */

import React from 'react';
import Meta from './Meta';
import data from './Meta.data';

const MetaStory = {
    title: 'Components/Meta',
    component: Meta,
};
export default MetaStory;

export const MetaWithData = () => <Meta {...data} />;
export const MetaWithoutData = () => <Meta />;
