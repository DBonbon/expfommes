import React from 'react';
import PropTypes from 'prop-types';
import BaseCard from '../BaseCard';
import BaseImage from '../BaseImage';

const ThumbnailGallery = ({ images }) => {
    return (
        <div className="p-4">
            <h2 className="text-2xl font-bold mb-6 text-center">Thumbnail Gallery</h2>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                {images.map((image, index) => (
                    <BaseCard
                        key={index}
                        smallText="Daily 12 Mix"
                        subtitle="12 Tracks"
                        title={image.title}
                        description={`Resolution: ${image.original.width}x${image.original.height}`}
                        footerContent={<span>{image.title}</span>}  // Display the title in the footer
                    >
                        {/* Pass only the thumbnail if available */}
                        <BaseImage image={image.thumbnail} isThumbnail={true} />
                    </BaseCard>
                ))}
            </div>
        </div>
    );
};

ThumbnailGallery.propTypes = {
    images: PropTypes.arrayOf(
        PropTypes.shape({
            id: PropTypes.number.isRequired,
            title: PropTypes.string.isRequired,
            original: PropTypes.shape({
                src: PropTypes.string.isRequired,
                width: PropTypes.number.isRequired,
                height: PropTypes.number.isRequired,
                alt: PropTypes.string.isRequired,
            }).isRequired,
            thumbnail: PropTypes.shape({
                src: PropTypes.string.isRequired,
                width: PropTypes.number.isRequired,
                height: PropTypes.number.isRequired,
                alt: PropTypes.string.isRequired,
            }),
        })
    ).isRequired,
};

export default ThumbnailGallery;
