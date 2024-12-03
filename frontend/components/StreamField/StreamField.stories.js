/* global module */

import React from 'react';
import StreamField from './StreamField';
import data from './StreamField.data';

const StreamFieldStory = {
    title: 'Components/StreamField',
    component: StreamField,
};
export default StreamFieldStory;

export const StreamFieldWithData = () => <StreamField {...data} />;
export const StreamFieldWithoutData = () => <StreamField />;
