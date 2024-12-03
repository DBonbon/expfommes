import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import Layout from '../../components/Layout';
import s from './AuthorPage.module.css';

class AuthorPage extends PureComponent {
    static defaultProps = {
        seo: { seoMetaRobots: { value: '' } },
        title: '',
        intro: '',
        authorImage: null,
    };

    static propTypes = {
        seo: PropTypes.shape({
            seoMetaRobots: PropTypes.shape({
                value: PropTypes.string,
            }),
        }),
        title: PropTypes.string.isRequired,
        intro: PropTypes.string,
        authorImage: PropTypes.shape({
            url: PropTypes.string.isRequired,
            alt: PropTypes.string,
            width: PropTypes.number,
            height: PropTypes.number,
        }),
    };

    render() {
        const { seo, title, intro, authorImage } = this.props;
        return (
            <Layout title={title} intro={intro} authorImage={authorImage}>
                {/* Additional children can go here if needed */}
            </Layout>
        );
    }
}

export default basePageWrap(AuthorPage);
