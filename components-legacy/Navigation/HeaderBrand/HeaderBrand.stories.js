/* global module */

import React from 'react';
import HeaderBrand from './HeaderBrand';
import data from './HeaderBrand.data';

const HeaderBrandStory = {
    title: 'Components/HeaderBrand',
    component: HeaderBrand,
};
export default HeaderBrandStory;

export const HeaderBrandWithData = () => <HeaderBrand {...data} />;
export const HeaderBrandWithoutData = () => <HeaderBrand />;
