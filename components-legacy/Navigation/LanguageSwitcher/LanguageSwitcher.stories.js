/* global module */

import React from 'react';
import LanguageSwitcher from './LanguageSwitcher';
import data from './LanguageSwitcher.data';

const LanguageSwitcherStory = {
    title: 'Components/LanguageSwitcher',
    component: LanguageSwitcher,
};
export default LanguageSwitcherStory;

export const LanguageSwitcherWithData = () => <LanguageSwitcher {...data} />;
export const LanguageSwitcherWithoutData = () => <LanguageSwitcher />;
