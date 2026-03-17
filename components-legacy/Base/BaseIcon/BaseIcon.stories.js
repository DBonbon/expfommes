/* global module */

import React from 'react';
import BaseIcon from './BaseIcon';
import data from './BaseIcon.data';

const BaseIconStory = {
    title: 'Components/BaseIcon',
    component: BaseIcon,
};
export default BaseIconStory;

export const BaseIconWithData = () => <BaseIcon {...data} />;
export const BaseIconWithoutData = () => <BaseIcon />;
