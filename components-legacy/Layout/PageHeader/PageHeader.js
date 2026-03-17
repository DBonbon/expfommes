// components/PageHeader/index.js
import React from 'react';
import PropTypes from 'prop-types';
import PageTitle from '../PageTitle';
import PageIntro from '../PageIntro';

const PageHeader = ({ title = '', intro = '' }) => {
  return (
    <header className="page-header">
      <PageTitle title={title} />
      <PageIntro intro={intro} />
    </header>
  );
};

PageHeader.propTypes = { title: PropTypes.string, intro: PropTypes.string };

export default PageHeader;
