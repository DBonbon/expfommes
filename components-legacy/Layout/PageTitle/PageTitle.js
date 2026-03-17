import React from 'react';
import PropTypes from 'prop-types';
import s from './PageTitle.module.css';

const PageTitle = ({ title = '' }) => {
    return <div className="display-1">{title}</div>;
};

PageTitle.propTypes = {
    title: PropTypes.string.isRequired,
};

export default PageTitle;
