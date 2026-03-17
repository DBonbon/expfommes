/* global module */

import React from 'react';
import BaseCTA from './BaseCTA';
import data from './BaseCTA.data';

const BaseCTAStory = {
    title: 'Components/BaseCTA',
    component: BaseCTA,
};
export default BaseCTAStory;

export const BaseCTAWithData = () => <BaseCTA {...data} />;
export const BaseCTAWithoutData = () => <BaseCTA />;
