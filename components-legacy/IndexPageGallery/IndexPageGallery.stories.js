/* global module */

import React from 'react';
import IndexPageGallery from './IndexPageGallery';
import data from './IndexPageGallery.data';

const IndexPageGalleryStory = {
    title: 'Components/IndexPageGallery',
    component: IndexPageGallery,
};
export default IndexPageGalleryStory;

export const IndexPageGalleryWithData = () => <IndexPageGallery {...data} />;
export const IndexPageGalleryWithoutData = () => <IndexPageGallery />;
