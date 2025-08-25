import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import { PageContent } from '../../components/Layout';
import { ImageText } from '../../components/Media';

//import s from './AuthorPage.module.css';

class AuthorPage extends PureComponent {
    static defaultProps = {
        title: '',
        intro: '',
        authorImage: null,
    };

    static propTypes = {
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
        const { title, intro, authorImage } = this.props;
        return (
            <PageContent title={title} intro={intro} >
                <ImageText authorImage={authorImage} />
                {/* Additional children can go here if needed */}
            </PageContent>
        );
    }
}

export default basePageWrap(AuthorPage);
