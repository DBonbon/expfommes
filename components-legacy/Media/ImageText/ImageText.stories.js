/* global module */

import React from 'react';
import ImageText from './ImageText';
import data from './ImageText.data';

const ImageTextStory = {
    title: 'Components/ImageText',
    component: ImageText,
};
export default ImageTextStory;

export const ImageTextWithData = () => <ImageText {...data} />;
export const ImageTextWithoutData = () => <ImageText />;
