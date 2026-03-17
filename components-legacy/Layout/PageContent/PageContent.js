// components/PageContent/index.js
import React from 'react';
import PropTypes from 'prop-types';
import PageHeader from '../PageHeader/index.js';
import { Image } from '../../Atoms';

const PageContent = ({ title = '', intro = '', image, children }) => {
  const hasHeader = Boolean(title || intro);

  return (
    <>
      {/* Page header region (optional) */}
      {hasHeader && (
        <header className="page-header">
          <PageHeader title={title} intro={intro} />
        </header>
      )}

      {/* Featured image region (optional) */}
      {image && (
        <div className="page-featured">
          <Image image={image} className="content-block" />
        </div>
      )}

      {/* Main content pipeline (StreamField blocks or page content) */}
      <div className="page-content flow flow-loose">
        {children}
      </div>
    </>
  );
};

PageContent.propTypes = {
  title: PropTypes.string,
  intro: PropTypes.string,
  image: PropTypes.oneOfType([PropTypes.string, PropTypes.object]),
  children: PropTypes.node,
};

export default PageContent;
