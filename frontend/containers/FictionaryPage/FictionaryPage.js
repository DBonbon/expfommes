import React from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import { PageContent } from '../../components/Layout'; 
import { StreamField } from '../../components/Content';
import s from './FictionaryPage.module.css';

const FictionaryPage = ({ title, body }) => {
    console.log("FictionaryPage props:", { title, body });
    
    // Handle the body content which contains the FictionaryItemBlock items
    return (
        <PageContent title={title}>
            {Array.isArray(body) && body.length > 0 ? (
                <div className="fictionary-content">
                    <StreamField streamField={body} />
                </div>
            ) : (
                <div className="py-8">
                    <p>No dictionary items found.</p>
                </div>
            )}
        </PageContent>
    );
};

FictionaryPage.defaultProps = {
    title: '',
    body: [],
};

FictionaryPage.propTypes = {
    title: PropTypes.string.isRequired,
    body: PropTypes.array,
};

export default basePageWrap(FictionaryPage);
