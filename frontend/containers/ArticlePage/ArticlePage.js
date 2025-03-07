import React from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import PageContent from '../../components/PageContent'
import RawHtml from '../../components/RawHtml';
import s from './ArticlePage.module.css';

const ArticlePage = ({ title, intro, body }) => {
    // Combine intro and body content for the richText
    const richText = `${intro || ''}${body?.map(item => item.value).join('') || ''}`;
    
    return (
        <div className={s.Container}>
            <PageContent title={title} intro={intro}> {/* Pass title to PageContent */}
                <RawHtml html={richText} />
            </PageContent>
        </div>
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