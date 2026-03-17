// components/ImageText/ImageText.js
import React from 'react';
import PropTypes from 'prop-types';
import { BaseImage } from '../../../components-legacy/Base';
import { classNames } from '../../../utils/wagtail';
import { RawHtml } from '../../Content';

const ImageText = ({ value = {
    reverse: false,
    image: {},
    text: '',
} }) => {
    // Early return for empty content
    if (!value.image || !value.text) {
        return (
            <div className="gallery-container">
                <div className="image-text-container">
                    <p className="gallery-empty">No content to display</p>
                </div>
            </div>
        );
    }

    return (
        <div className="gallery-container">
            <div
                className={classNames(
                    value.reverse ? "image-text-reverse" : "image-text-normal",
                    "image-text-container"
                )}
            >
                <div className="image-text-content">
                    <RawHtml html={value.text} />
                </div>
                {value.image && (
                          <div className="flex-1 overflow-hidden order-first md:order-none">
                            <BaseImage
                              image={value.image}
                              fit="contain"
                              className="media-default object-contain"
                            />
                          </div>
                        )}
            </div>
        </div>
    );
};

ImageText.propTypes = {
    value: PropTypes.shape({
        reverse: PropTypes.bool,
        image: PropTypes.object,
        text: PropTypes.string,
    }),
};

export default ImageText;