// import PropTypes from 'prop-types';
import React, { PureComponent } from 'react';
import { basePageWrap } from '../BasePage';
//import s from './AuthorsPage.module.css';
import { PageContent } from '../../components/Layout';
import PropTypes from 'prop-types';

class AuthorsPage extends PureComponent {
    static defaultProps = {
        seo: { seoMetaRobots: { value: '' } },
        title: '', // Add default title prop
        intro: '',
    };

    static propTypes = {
        seo: PropTypes.shape({
            seoMetaRobots: PropTypes.shape({
                value: PropTypes.string,
            }),
        }),
        title: PropTypes.string.isRequired, // Add title prop type
        intro: PropTypes.string,
    };

    render() {
        const { seo, title, intro } = this.props;
        return (
            <PageContent title={title} intro={intro}> {/* Pass title to PageContent */}
            </PageContent>
        );
    }
}

export default basePageWrap(AuthorsPage);
