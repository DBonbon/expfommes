/* global module */

import React from 'react';
import Markdown from './Markdown';
import data from './Markdown.data';

const MarkdownStory = {
    title: 'Components/Markdown',
    component: Markdown,
};
export default MarkdownStory;

export const MarkdownWithData = () => <Markdown {...data} />;
export const MarkdownWithoutData = () => <Markdown />;
