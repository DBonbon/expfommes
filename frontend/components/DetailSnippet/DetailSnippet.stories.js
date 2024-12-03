/* global module */

import React from 'react';
import DetailSnippet from './DetailSnippet';
import data from './DetailSnippet.data';

const DetailSnippetStory = {
    title: 'Components/DetailSnippet',
    component: DetailSnippet,
};
export default DetailSnippetStory;

export const DetailSnippetWithData = () => <DetailSnippet {...data} />;
export const DetailSnippetWithoutData = () => <DetailSnippet />;
