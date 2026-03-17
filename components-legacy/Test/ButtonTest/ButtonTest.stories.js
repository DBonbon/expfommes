/* global module */

import React from 'react';
import ButtonTest from './ButtonTest';
import data from './ButtonTest.data';

const ButtonTestStory = {
    title: 'Components/ButtonTest',
    component: ButtonTest,
};
export default ButtonTestStory;

export const ButtonTestWithData = () => <ButtonTest {...data} />;
export const ButtonTestWithoutData = () => <ButtonTest />;
