/* global module */

import React from 'react';
import footer from './footer';
import data from './footer.data';

const footerStory = {
    title: 'Components/footer',
    component: footer,
};
export default footerStory;

export const footerWithData = () => <footer {...data} />;
export const footerWithoutData = () => <footer />;
