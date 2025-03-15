import React from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import PageContent from '../../components/PageContent'
import RawHtml from '../../components/RawHtml';
import s from './ArticlePage.module.css';
import StreamField from '../../components/StreamField';

const ArticlePage = ({ title, intro, body }) => {
    return (
        <div className={s.Container}>
            <PageContent title={title} intro={intro}>
                <StreamField streamField={body} />
                {/* Other content components can go here */}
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