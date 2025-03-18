/* global module */

import React from 'react';
import Cta from './Cta';
import data from './Cta.data';

const CtaStory = {
    title: 'Components/Cta',
    component: Cta,
};
export default CtaStory;

export const CtaWithData = () => <Cta {...data} />;
export const CtaWithoutData = () => <Cta />;
