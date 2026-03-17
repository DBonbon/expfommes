/* global module */

import React from 'react';
import BaseEmbed from './BaseEmbed';
import data from './BaseEmbed.data';

const BaseEmbedStory = {
    title: 'Components/BaseEmbed',
    component: BaseEmbed,
};
export default BaseEmbedStory;

export const BaseEmbedWithData = () => <BaseEmbed {...data} />;
export const BaseEmbedWithoutData = () => <BaseEmbed />;
