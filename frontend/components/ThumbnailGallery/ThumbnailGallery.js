// components/ThumbnailGallery/ThumbnailGallery.js
import React from 'react';
import PropTypes from 'prop-types';
import BaseCard from '../BaseCard';
import BaseImage from '../BaseImage';

const ThumbnailGallery = ({ images = [] }) => {
    // Early return with fallback UI when images array is empty or missing
    if (!images || images.length === 0) {
        return (
            <div className="p-4">
                <h2 className="text-2xl font-bold mb-6 text-center">Thumbnail Gallery</h2>
                <p className="text-center text-gray-500">No images available</p>
            </div>
        );
    }

    return (
        <div className="p-4">
            <h2 className="text-2xl font-bold mb-6 text-center">Thumbnail Gallery</h2>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                {images.map((image, index) => (
                    <BaseCard
                        key={index}
                        smallText="Daily 12 Mix"
                        subtitle="12 Tracks"
                        title={image?.title || 'Untitled'}
                        description={image?.original ? 
                            `Resolution: ${image.original.width}x${image.original.height}` : 
                            'No resolution data'}
                        footerContent={<span>{image?.title || 'Untitled'}</span>}
                    >
                        {/* Pass only the thumbnail if available with defensive coding */}
                        {image?.thumbnail && <BaseImage image={image.thumbnail} isThumbnail={true} />}
                    </BaseCard>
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
            original: PropTypes.shape({
                src: PropTypes.string,
                width: PropTypes.number,
                height: PropTypes.number, 
                alt: PropTypes.string,
            }),
            thumbnail: PropTypes.shape({
                src: PropTypes.string,
                width: PropTypes.number,
                height: PropTypes.number,
                alt: PropTypes.string,
            }),
        })
    ),
};

export default ThumbnailGallery;