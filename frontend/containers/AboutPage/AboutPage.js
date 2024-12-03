import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import Layout from '../../components/Layout';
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
            <Layout title={title} intro={intro}>
                <div className={s.Root}>
                    <p>Company name: {companyName}</p>
                </div>
            </Layout>
        );
    }
}

export default basePageWrap(AboutPage);
