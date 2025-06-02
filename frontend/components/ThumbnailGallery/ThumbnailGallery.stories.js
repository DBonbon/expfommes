/* global module */

import React from 'react';
import ThumbnailGallery from './ThumbnailGallery';
import data from './ThumbnailGallery.data';

const ThumbnailGalleryStory = {
    title: 'Components/ThumbnailGallery',
    component: ThumbnailGallery,
};
export default ThumbnailGalleryStory;

export const ThumbnailGalleryWithData = () => <ThumbnailGallery {...data} />;
export const ThumbnailGalleryWithoutData = () => <ThumbnailGallery />;
