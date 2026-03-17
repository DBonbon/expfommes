// components/ThumbnailGallery/ThumbnailGallery.js
import React from 'react';
import PropTypes from 'prop-types';
import { BaseCard } from '../../../components-legacy/Base';

const ThumbnailGallery = ({ images = [], gridClass = 'grid-23' }) => {
  if (!images || images.length === 0) {
    return (
      <div className="gallery-container">
        <h2 className="gallery-title">Thumbnail Gallery</h2>
        <p className="gallery-empty">No images available</p>
      </div>
    );
  }

  return (
    <div className="gallery-container">
      <h2 className="gallery-title">Thumbnail Gallery</h2>
      <div className={gridClass}>
        {images.map((image, index) => (
          <BaseCard
            key={image?.id ?? index}
            title={image?.title || 'Untitled'}
            description={
              image?.original
                ? `Resolution: ${image.original.width}×${image.original.height}`
                : undefined
            }
            image={image}
          />
        ))}
      </div>
    </div>
  );
};

ThumbnailGallery.propTypes = {
  images: PropTypes.arrayOf(
    PropTypes.shape({
      id: PropTypes.number,
      title: PropTypes.string,
      full_url: PropTypes.string,
      original: PropTypes.shape({
        src: PropTypes.string,
        width: PropTypes.number,
        height: PropTypes.number,
        alt: PropTypes.string,
        full_url: PropTypes.string,
      }),
      thumbnail: PropTypes.shape({
        src: PropTypes.string,
        width: PropTypes.number,
        height: PropTypes.number,
        alt: PropTypes.string,
        full_url: PropTypes.string,
      }),
    })
  ),
  gridClass: PropTypes.string,
};

export default ThumbnailGallery;
