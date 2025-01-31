/* global module */

import React from 'react';
import SideBar from './SideBar';
import data from './SideBar.data';

const SideBarStory = {
    title: 'Components/SideBar',
    component: SideBar,
};
export default SideBarStory;

export const SideBarWithData = () => <SideBar {...data} />;
export const SideBarWithoutData = () => <SideBar />;
