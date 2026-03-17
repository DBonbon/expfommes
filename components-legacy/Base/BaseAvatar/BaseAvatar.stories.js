/* global module */

import React from 'react';
import BaseAvatar from './BaseAvatar';
import data from './BaseAvatar.data';

const BaseAvatarStory = {
    title: 'Components/BaseAvatar',
    component: BaseAvatar,
};
export default BaseAvatarStory;

export const BaseAvatarWithData = () => <BaseAvatar {...data} />;
export const BaseAvatarWithoutData = () => <BaseAvatar />;
