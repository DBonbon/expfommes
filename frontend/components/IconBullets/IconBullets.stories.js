/* global module */

import React from 'react';
import IconBullets from './IconBullets';
import data from './IconBullets.data';

const IconBulletsStory = {
    title: 'Components/IconBullets',
    component: IconBullets,
};
export default IconBulletsStory;

export const IconBulletsWithData = () => <IconBullets {...data} />;
export const IconBulletsWithoutData = () => <IconBullets />;
