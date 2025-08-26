import React, { Children, PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
//import s from './AboutPage.module.css';
import { PageContent } from '../../components/Layout';
import { StreamField } from '../../components/Content';

class AboutPage extends PureComponent {
    static defaultProps = {
        image: '',
        seo: { seoMetaRobots: { value: '' } },
        title: '',
        intro: '',
        body: [],
    };
    
    static propTypes = {
        companyName: PropTypes.string,
        image: PropTypes.oneOfType([PropTypes.string, PropTypes.object]),
        seo: PropTypes.shape({
            seoMetaRobots: PropTypes.shape({
                value: PropTypes.string,
            }),
        }),
        title: PropTypes.string.isRequired,
        intro: PropTypes.string,
        body: PropTypes.array,
    };
    
    render() {
        const { image, seo, title, intro, body } = this.props;
        
        // Log the image data for debugging
        console.log('AboutPage image data:', image);
        
        return (
            <>
                <PageContent title={title} intro={intro} image={image}>
                    <StreamField streamField={body} />               
                </PageContent>
            </>
        );
    }
}

export default basePageWrap(AboutPage);