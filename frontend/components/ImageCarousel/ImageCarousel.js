import React from 'react';
import PropTypes from 'prop-types';
import BaseImage from '../BaseImage';
import { Carousel } from 'react-responsive-carousel';
import 'react-responsive-carousel/lib/styles/carousel.min.css';

const ImageCarousel = ({ value = [] }) => {
    // Early return if no images
    if (!value || value.length === 0) {
        return (
            <div className="w-11/12 max-w-full mx-auto py-8 text-center text-gray-500">
                No images to display
            </div>
        );
    }

    return (
        <div className="w-11/12 max-w-full mx-auto py-8">
            <Carousel
                autoPlay
                infiniteLoop
                showStatus={false}
                showThumbs={false}
                showArrows={true}
                className="shadow-lg rounded-lg overflow-hidden"
                renderArrowPrev={(clickHandler, hasPrev, labelPrev) =>
                    hasPrev && (
                        <button
                            type="button"
                            onClick={clickHandler}
                            className="absolute top-1/2 left-4 bg-black bg-opacity-20 text-white border-none cursor-pointer p-4 text-2xl transform -translate-y-1/2 hover:bg-opacity-50 transition duration-300"
                            aria-label={labelPrev}
                        >
                            ‹
                        </button>
                    )
                }
                renderArrowNext={(clickHandler, hasNext, labelNext) =>
                    hasNext && (
                        <button
                            type="button"
                            onClick={clickHandler}
                            className="absolute top-1/2 right-4 bg-black bg-opacity-20 text-white border-none cursor-pointer p-4 text-2xl transform -translate-y-1/2 hover:bg-opacity-50 transition duration-300"
                            aria-label={labelNext}
                        >
                            ›
                        </button>
                    )
                }
                renderIndicator={(clickHandler, isSelected, index, label) => (
                    <li
                        className={`inline-block w-3 h-3 rounded-full border-2 border-black mx-1 ${
                            isSelected ? 'bg-black' : 'bg-transparent'
                        }`}
                        onClick={clickHandler}
                        role="button"
                        aria-label={`Slide ${index + 1} ${label}`}
                        aria-current={isSelected ? 'true' : 'false'}
                    />
                )}
            >
                {value.map((image, index) => (
                    <div key={index} className="h-[90vh] flex items-center justify-center">
                        <BaseImage
                        image={image}
                        fit="contain"
                        className="w-full h-full"
                        />
                    </div>
                ))}
            </Carousel>
        </div>
    );
};

// Modify PropTypes to be more lenient
ImageCarousel.propTypes = {
    value: PropTypes.arrayOf(
        PropTypes.shape({
            // Make id optional since it may not be in your mock data
            id: PropTypes.number,
            // Make title optional 
            title: PropTypes.string,
            original: PropTypes.shape({
                // These can remain required if BaseImage expects them
                alt: PropTypes.string.isRequired,
            }),
        })
    )
};

export default ImageCarousel;