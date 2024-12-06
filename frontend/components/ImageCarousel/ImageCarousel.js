import React from 'react';
import PropTypes from 'prop-types';
import BaseImage from '../BaseImage';
import { Carousel } from 'react-responsive-carousel';
import 'react-responsive-carousel/lib/styles/carousel.min.css';

const ImageCarousel = ({ value }) => {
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
                            className="w-full h-full object-contain" // Tailwind for responsiveness and fitting
                        />
                    </div>
                ))}
            </Carousel>
        </div>
    );
};

ImageCarousel.propTypes = {
    value: PropTypes.arrayOf(
        PropTypes.shape({
            id: PropTypes.number.isRequired,
            title: PropTypes.string.isRequired,
            original: PropTypes.shape({
                src: PropTypes.string.isRequired,
                alt: PropTypes.string.isRequired,
            }).isRequired,
        })
    ).isRequired,
};

export default ImageCarousel;
