import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import PageContent from '../../components/PageContent';
import s from './AboutPage.module.css';


class AboutPage extends PureComponent {
    static defaultProps = {
        companyName: '',
        image: '',
        seo: { seoMetaRobots: { value: '' } },
        title: '',
        intro: '',
    };

    static propTypes = {
        companyName: PropTypes.string,
        image: PropTypes.string,
        seo: PropTypes.shape({
            seoMetaRobots: PropTypes.shape({
                value: PropTypes.string,
            }),
        }),
        title: PropTypes.string.isRequired,
        intro: PropTypes.string,
    };

    render() {
        const { companyName, image, seo, title, intro } = this.props;
        return (
            <PageContent title={title} intro={intro}> {/* Pass title to PageContent */}
            <p>Company name: {companyName}</p>
            </PageContent>

        );
    }
}

export default basePageWrap(AboutPage);
