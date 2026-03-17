/* global module */

import React from 'react';
import BaseLogo from './BaseLogo';
import data from './BaseLogo.data';

const BaseLogoStory = {
    title: 'Components/BaseLogo',
    component: BaseLogo,
};
export default BaseLogoStory;

export const BaseLogoWithData = () => <BaseLogo {...data} />;
export const BaseLogoWithoutData = () => <BaseLogo />;
