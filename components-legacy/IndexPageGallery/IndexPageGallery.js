// components/IndexPageGallery/index.js
import PropTypes from 'prop-types';
import PageIndexCard from '../../../components-legacy/Cards/PageIndexCard';

const stripAllHtml = (html) => {
  if (!html || typeof html !== 'string') return '';
  return html.replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();
};

const IndexPageGallery = ({ articles = [], gridClass = "grid-index" }) => {
  if (!articles || articles.length === 0) {
    return (
      <div className="list-block">
        <div className="text-center">
          <h2 className="title-2">No Articles Available</h2>
          <p className="title-4 text-gray-600">Check back later for new content!</p>
        </div>
      </div>
    );
  }

  return (
    <div className="list-block">
      <div className={gridClass}>
        {articles.map((article, index) => {
          const plainIntro = stripAllHtml(article.intro);
          return (
            <PageIndexCard
              key={article.id || index}
              article={{ ...article, intro: plainIntro }}
            />
          );
        })}
      </div>
    </div>
  );
};

IndexPageGallery.propTypes = {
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
  gridClass: PropTypes.string,
};

export default IndexPageGallery;
