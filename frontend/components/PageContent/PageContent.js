import React from 'react';
import PropTypes from 'prop-types';
import PageHeader from '../PageHeader';
import BaseImage from '../BaseImage';
import s from './PageContent.module.css';

const PageContent = ({ title = '', intro = '', image, children }) => {
    return (
        <div className={`${s.ContentWrapper} container mx-auto px-4 sm:px-8 lg:px-16 xl:px-20`}>
            {/* Page header section */}
            <div className={`${s.PageHeader} section`}>
                <PageHeader title={title} intro={intro} />
            </div>
           
            {/* Featured image */}
            {image && (
                <div className={`datablock mb-8`}>
                    <BaseImage
                        image={image}
                        className="w-full my-6"
                    />
                </div>
            )}
           
            {/* Main content area */}
            <div className={s.BodyContent}>
                {children}
            </div>
        </div>
    );
};

PageContent.propTypes = {
    title: PropTypes.string,
    intro: PropTypes.string,
    image: PropTypes.oneOfType([
        PropTypes.string,
        PropTypes.object
    ]),
    children: PropTypes.node
};

export default PageContent;