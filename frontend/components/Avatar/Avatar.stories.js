/* global module */

import React from 'react';
import Avatar from './Avatar';
import data from './Avatar.data';

const AvatarStory = {
    title: 'Components/Avatar',
    component: Avatar,
};
export default AvatarStory;

export const AvatarWithData = () => <Avatar {...data} />;
export const AvatarWithoutData = () => <Avatar />;
