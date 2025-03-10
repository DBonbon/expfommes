import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import PageContent from '../../components/PageContent';
import ImageDebugHelper from '../../components/ImageDebugHelper';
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
        const { companyName, image, seo, title, intro } = this.props;
        
        // Log the image data for debugging
        console.log('AboutPage image data:', image);
        
        return (
            <>
                {/* Temporarily add debug helper - remove this after debugging */}
                <ImageDebugHelper imageData={image} />
                
                <PageContent title={title} intro={intro} image={image}>
                    <p>Company name: {companyName}</p>
                </PageContent>
            </>
        );
    }
}

export default basePageWrap(AboutPage);