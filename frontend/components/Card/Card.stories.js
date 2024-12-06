/* global module */

import React from 'react';
import Card from './Card';
import data from './Card.data';

const CardStory = {
    title: 'Components/Card',
    component: Card,
};
export default CardStory;

export const CardWithData = () => <Card {...data} />;
export const CardWithoutData = () => <Card />;
