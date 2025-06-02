/* global module */

import React from 'react';
import ContactPage from './ContactPage';
import data from './ContactPage.data';

const ContactPageStory = {
    title: 'Containers/ContactPage',
    component: ContactPage,
};
export default ContactPageStory;

export const ContactPageWithData = () => <ContactPage {...data} />;
export const ContactPageWithoutData = () => <ContactPage />;
