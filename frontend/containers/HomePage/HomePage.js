import React from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import Layout from '../../components/Layout';
import Hero from '../../components/Hero';
import s from './HomePage.module.css';

const HomePage = ({ title, body }) => {
    return (
        <Layout title={title} body={body}>
            {/* Pass Hero as a child to PageContent */}
            <Hero title={title} />
        </Layout>
    );
};

HomePage.defaultProps = {
    title: '',
    body: [],
};

HomePage.propTypes = {
    title: PropTypes.string.isRequired,
    body: PropTypes.array,
};

export default basePageWrap(HomePage);
