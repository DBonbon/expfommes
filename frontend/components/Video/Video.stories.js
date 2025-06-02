/* global module */

import React from 'react';
import Video from './Video';
import data from './Video.data';

const VideoStory = {
    title: 'Components/Video',
    component: Video,
};
export default VideoStory;

export const VideoWithData = () => <Video {...data} />;
export const VideoWithoutData = () => <Video />;
