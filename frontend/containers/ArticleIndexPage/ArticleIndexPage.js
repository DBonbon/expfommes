import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import IndexPageGallery from '../../components/IndexPageGallery';
import s from './ArticleIndexPage.module.css';

const ArticleIndexPage = (props) => {
    // Debug logging to see all props
    console.log('🚀 ArticleIndexPage COMPONENT LOADED!');
    console.log('ArticleIndexPage props:', props);
    console.log('Articles data:', props.articles);
    
    const { title, subtitle, articles = [] } = props;
    
    return (
        <div className={s.Root}>
            <div className={s.Header}>
                <h1 className={s.Title}>{title}</h1>
                {subtitle && <p className={s.Subtitle}>{subtitle}</p>}
                <div style={{ color: 'white', fontSize: '12px', marginTop: '10px' }}>
                    Debug: Found {articles?.length || 0} articles
                </div>
            </div>
            
            <IndexPageGallery articles={articles} />
        </div>
    );
};

ArticleIndexPage.propTypes = {
    title: PropTypes.string.isRequired,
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