// components/PageContent.js
import React from 'react';
import PropTypes from 'prop-types';
import PageHeader from '../PageHeader';
import BaseImage from '../BaseImage';
import s from './PageContent.module.css';

const PageContent = ({ title = '', intro = '', body = [], children, image }) => {
    // Add debug to see what image data we're getting
    console.log('PageContent received image:', image);
    
    return (
        <div className={`${s.ContentWrapper} container mx-auto px-4 sm:px-8 lg:px-16 xl:px-20`}>
            {/* Apply the container to all elements inside PageContent */}
            <div className={`${s.PageHeader} section`}>
                <PageHeader title={title} intro={intro} />
            </div>
           
            {image && (
                <div className={`datablock mb-8`}>
                    {/* Pass the image data directly to BaseImage */}
                    <BaseImage
                        image={image}
                        className="w-full my-6"
                    />
                </div>
            )}
            
            {/* Render body content */}
            <div className={s.BodyContent}>
                {body && body.map((content, index) => (
                    <div key={index} dangerouslySetInnerHTML={{ __html: content.richtext }} className="subheader" />
                ))}
            </div>
            
            {/* Render additional children (e.g., from the page) */}
            <div className={`datablock`}>
                {children}
            </div>
           
        </div>
    );
};

PageContent.propTypes = {
    title: PropTypes.string,
    intro: PropTypes.string,
    body: PropTypes.array,
    children: PropTypes.node,
    image: PropTypes.oneOfType([
        PropTypes.string,
        PropTypes.object
    ])
};

export default PageContent;