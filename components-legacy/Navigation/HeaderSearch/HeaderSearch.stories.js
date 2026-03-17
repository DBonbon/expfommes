/* global module */

import React from 'react';
import HeaderSearch from './HeaderSearch';
import data from './HeaderSearch.data';

const HeaderSearchStory = {
    title: 'Components/HeaderSearch',
    component: HeaderSearch,
};
export default HeaderSearchStory;

export const HeaderSearchWithData = () => <HeaderSearch {...data} />;
export const HeaderSearchWithoutData = () => <HeaderSearch />;
