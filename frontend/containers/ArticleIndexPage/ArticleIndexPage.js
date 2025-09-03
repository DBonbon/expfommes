import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import { IndexPageGallery } from '../../components/Composite';
import { PageContent } from '../../components/Layout';
//import s from './ArticleIndexPage.module.css';

const ArticleIndexPage = (props) => {  
    const { title, intro, subtitle, articles = [] } = props;
    
    return (    
                        <PageContent title={title} intro={intro}>
                           <IndexPageGallery articles={articles} />
                            {/* Other content components can go here */}
                        </PageContent>
                );
};

ArticleIndexPage.propTypes = {
    title: PropTypes.string.isRequired,
    intro: PropTypes.string,
    subtitle: PropTypes.string,
    articles: PropTypes.arrayOf(
        PropTypes.shape({
            id: PropTypes.number.isRequired,
            title: PropTypes.string.isRequired,
            url: PropTypes.string.isRequired,
            author: PropTypes.string.isRequired,
            intro: PropTypes.string,
            firstImage: PropTypes.shape({
                url: PropTypes.string.isRequired,
                alt: PropTypes.string,
                title: PropTypes.string,
                width: PropTypes.number,
                height: PropTypes.number,
            }),
        })
    ),
};

export default basePageWrap(ArticleIndexPage);