/* global module */

import React from 'react';
import MobileMenu from './MobileMenu';
import data from './MobileMenu.data';

const MobileMenuStory = {
    title: 'Components/MobileMenu',
    component: MobileMenu,
};
export default MobileMenuStory;

export const MobileMenuWithData = () => <MobileMenu {...data} />;
export const MobileMenuWithoutData = () => <MobileMenu />;
