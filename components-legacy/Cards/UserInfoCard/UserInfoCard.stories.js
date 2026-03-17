/* global module */

import React from 'react';
import UserInfoCard from './UserInfoCard';
import data from './UserInfoCard.data';

const UserInfoCardStory = {
    title: 'Components/UserInfoCard',
    component: UserInfoCard,
};
export default UserInfoCardStory;

export const UserInfoCardWithData = () => <UserInfoCard {...data} />;
export const UserInfoCardWithoutData = () => <UserInfoCard />;
