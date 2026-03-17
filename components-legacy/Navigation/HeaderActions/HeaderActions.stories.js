/* global module */

import React from 'react';
import HeaderActions from './HeaderActions';
import data from './HeaderActions.data';

const HeaderActionsStory = {
    title: 'Components/HeaderActions',
    component: HeaderActions,
};
export default HeaderActionsStory;

export const HeaderActionsWithData = () => <HeaderActions {...data} />;
export const HeaderActionsWithoutData = () => <HeaderActions />;
