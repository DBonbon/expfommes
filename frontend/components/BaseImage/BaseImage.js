import React from 'react';
import PropTypes from 'prop-types';
import Image from 'next/image';

const BaseImage = ({ image, isThumbnail = false, className }) => {
    // Debug in console only
    console.log('BaseImage received:', image);
    
    if (!image) {
        console.error('No image data provided to BaseImage component');
        return null;
    }
    
    // Get the API URL from environment variable
    const API_URL = process.env.NEXT_PUBLIC_API_URL || '';
    
    // Handle different data structures that might be passed
    let src, alt, width, height;
    
    if (image.original) {
        // Complex nested structure
        const imageData = isThumbnail && image.thumbnail ? image.thumbnail : image.original;
        src = imageData.full_url || imageData.fullUrl || imageData.src || '';
        alt = imageData.alt || 'Image';
        width = imageData.width || 1200;
        height = imageData.height || 800;
    } else if (typeof image === 'object') {
        // Simple object structure
        src = image.full_url || image.fullUrl || image.url || image.src || '';
        alt = image.alt || 'Image';
        width = image.width || 1200;
        height = image.height || 800;
    } else if (typeof image === 'string') {
        // Just a string URL
        src = image;
        alt = 'Image';
        width = 1200;
        height = 800;
    }
    
    // Add API URL prefix if it's a relative path
    if (src && !src.startsWith('http')) {
        src = API_URL + src;
    }
    
    // Log the final URL to console only
    console.log('Final image URL:', src);
    
    // For development: use regular img tag but WITHOUT the debugging text
    if (process.env.NODE_ENV === 'development') {
        return (
            <div className={className}>
                <div style={{ position: 'relative', width: '100%', height: 'auto' }}>
                    <img
                        src={src}
                        alt={alt}
                        style={{ maxWidth: '100%', height: 'auto' }}
                        onError={(e) => {
                            console.error('Image failed to load:', src);
                            e.target.style.display = 'none';
                        }}
                    />
                </div>
                {/* Removed the URL debugging text that was here */}
            </div>
        );
    }
    
    // For production: use Next.js Image component
    return (
        <div className={className}>
            <Image
                src={src}
                alt={alt}
                width={width}
                height={height}
                sizes="(max-width: 480px) 480px,
                       (max-width: 768px) 768px,
                       (max-width: 1024px) 1024px,
                       1200px"
                priority={true}
                unoptimized={true} // Skip Next.js image optimization
            />
        </div>
    );
};

BaseImage.propTypes = {
    image: PropTypes.oneOfType([
        PropTypes.string,
        PropTypes.shape({
            full_url: PropTypes.string,
            fullUrl: PropTypes.string,
            url: PropTypes.string,
            src: PropTypes.string,
            alt: PropTypes.string,
            width: PropTypes.number,
            height: PropTypes.number,
        }),
        PropTypes.shape({
            original: PropTypes.shape({
                full_url: PropTypes.string,
                fullUrl: PropTypes.string,
                src: PropTypes.string,
                alt: PropTypes.string,
                width: PropTypes.number,
                height: PropTypes.number,
            }),
            thumbnail: PropTypes.shape({
                full_url: PropTypes.string,
                fullUrl: PropTypes.string,
                src: PropTypes.string,
                alt: PropTypes.string,
                width: PropTypes.number,
                height: PropTypes.number,
            }),
        }),
    ]).isRequired,
    isThumbnail: PropTypes.bool,
    className: PropTypes.string,
};

export default BaseImage;