/* global module */

import React from 'react';
import ImageCarousel from './ImageCarousel';
import data from './ImageCarousel.data';

const ImageCarouselStory = {
    title: 'Components/ImageCarousel',
    component: ImageCarousel,
};
export default ImageCarouselStory;

export const ImageCarouselWithData = () => <ImageCarousel {...data} />;
export const ImageCarouselWithoutData = () => <ImageCarousel />;
