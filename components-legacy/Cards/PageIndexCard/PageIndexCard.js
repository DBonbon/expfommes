// components/Cards/PageIndexCard/PageIndexCard.js
import PropTypes from 'prop-types';
import Link from 'next/link';

const PageIndexCard = ({ article }) => {
  const { title, url, author, intro, firstImage } = article || {};
  
  const truncatedIntro = intro && intro.length > 120
    ? `${intro.substring(0, 120)}...`
    : intro;
  
  return (
    <article className="index-card">
      <Link href={url} className="index-card-link">
        <div className="index-card-media index-card-media--16x10">
          <div className="media-fill">
            {firstImage ? (
              <img
                src={firstImage.url}
                alt={firstImage.alt || title}
                className="index-card-img"
              />
            ) : (
              <div className="index-card-placeholder">
                <div className="index-card-placeholder-content">
                  <span className="index-card-placeholder-icon">📝</span>
                  <span className="index-card-placeholder-text">No Image</span>
                </div>
              </div>
            )}
          </div>
          
          {/* Overlay with text - always positioned at bottom */}
          <div className="index-card-overlay">
            <div className="index-card-text">
              <h3 className="index-card-title">{title}</h3>
              {truncatedIntro && (
                <div
                  className="index-card-intro"
                  dangerouslySetInnerHTML={{ __html: truncatedIntro }}
                />
              )}
              {author && <p className="index-card-author">{author}</p>}
            </div>
          </div>
        </div>
      </Link>
    </article>
  );
};

PageIndexCard.propTypes = {
  article: PropTypes.shape({
    title: PropTypes.string.isRequired,
    url: PropTypes.string.isRequired,
    author: PropTypes.string,
    intro: PropTypes.string,
    firstImage: PropTypes.shape({
      url: PropTypes.string,
      alt: PropTypes.string,
    }),
  }).isRequired,
};

export default PageIndexCard;