import React from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import { PageContent } from '../../components/Layout'; 
//import s from './ArticlePage.module.css';
import { StreamField } from '../../components/Content';

const ArticlePage = ({ title, intro, body }) => {
    return (
            <PageContent title={title} intro={intro}>
                <StreamField streamField={body} />
                {/* Other content components can go here */}
            </PageContent>
    );
};

ArticlePage.defaultProps = {
    title: '',
    intro: '',
    body: [],
};

ArticlePage.propTypes = {
    title: PropTypes.string.isRequired,
    intro: PropTypes.string,
    body: PropTypes.array,
};

export default basePageWrap(ArticlePage);