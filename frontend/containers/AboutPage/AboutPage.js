import React, { Children, PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import PageContent from '../../components/PageContent';
import s from './AboutPage.module.css';

class AboutPage extends PureComponent {
    static defaultProps = {
        image: '',
        seo: { seoMetaRobots: { value: '' } },
        title: '',
        intro: '',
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
    };
    
    render() {
        const { image, seo, title, intro } = this.props;
        
        // Log the image data for debugging
        console.log('AboutPage image data:', image);
        
        return (
            <>
                <PageContent title={title} intro={intro} image={image}>                
                </PageContent>
            </>
        );
    }
}

export default basePageWrap(AboutPage);