/* global module */

import React from 'react';
import iconPicker from './iconPicker';
import data from './iconPicker.data';

const iconPickerStory = {
    title: 'Components/iconPicker',
    component: iconPicker,
};
export default iconPickerStory;

export const iconPickerWithData = () => <iconPicker {...data} />;
export const iconPickerWithoutData = () => <iconPicker />;
