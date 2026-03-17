import React from 'react';
import PropTypes from 'prop-types';
import { BaseImage } from '../../../components-legacy/Base/index.js';
import { Carousel } from 'react-responsive-carousel';
import 'react-responsive-carousel/lib/styles/carousel.min.css';
import s from './ImageCarousel.module.css';

const ImageCarousel = ({ value = [] }) => {
    // Early return if no images
    if (!value || value.length === 0) {
        return (
            <div className="carousel-container gallery-empty">
                No images to display
            </div>
        );
    }

    return (
        <div className="carousel-container">
            <Carousel
                autoPlay
                infiniteLoop
                showStatus={false}
                showThumbs={false}
                showArrows={true}
                className="carousel-wrapper"
                renderArrowPrev={(clickHandler, hasPrev, labelPrev) =>
                    hasPrev && (
                        <button
                            type="button"
                            onClick={clickHandler}
                            className={s.ArrowPrev}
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
                            className={s.ArrowNext}
                            aria-label={labelNext}
                        >
                            ›
                        </button>
                    )
                }
                renderIndicator={(clickHandler, isSelected, index, label) => (
                    <li
                        className={`carousel-indicator ${isSelected ? 'carousel-indicator-active' : ''} ${s.Dot} ${isSelected ? s.DotSelected : ''}`}
                        onClick={clickHandler}
                        role="button"
                        aria-label={`Slide ${index + 1} ${label}`}
                        aria-current={isSelected ? 'true' : 'false'}
                    />
                )}
            >
                {value.map((image, index) => (
                    <div key={index} className="carousel-slide">
                        <BaseImage
                            image={image}
                            fit="contain"
                            className="media-default"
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
            id: PropTypes.number,
            title: PropTypes.string,
            original: PropTypes.shape({
                alt: PropTypes.string.isRequired,
            }),
        })
    )
};

export default ImageCarousel;