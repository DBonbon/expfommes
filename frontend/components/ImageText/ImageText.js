// components/ImageText/ImageText.js
import React from 'react';
import PropTypes from 'prop-types';
import s from './ImageText.module.css';
import BaseImage from '../BaseImage';
import { classNames } from '../../utils/wagtail';

const ImageText = ({ value = {
    reverse: false,
    image: {},
    text: '',
} }) => {
    // Early return for empty content
    if (!value.image || !value.text) {
        return (
            <div className={s.Root}>
                <div className="flex items-center mx-auto flex-col">
                    <p className="text-gray-500">No content to display</p>
                </div>
            </div>
        );
    }
    
    return (
        <div className={s.Root}>
            <div
                className={classNames(
                    value.reverse ? "sm:flex-row-reverse" : "sm:flex-row",
                    "flex items-center mx-auto flex-col"
                )}
            >
                <div className="w-full sm:w-2/3 md:w-3/4 lg:w-7/12 px-2">
                    <BaseImage image={value.image} />
                </div>
                <div className="w-full sm:w-1/3 md:w-1/4 lg:w-5/12 px-2">
                    <div dangerouslySetInnerHTML={{ __html: value.text }} />
                </div>
            </div>
        </div>
    );
};

// Keep the same PropTypes but make them more lenient
ImageText.propTypes = {
    value: PropTypes.shape({
        reverse: PropTypes.bool,
        image: PropTypes.object,
        text: PropTypes.string,
    })
};

export default ImageText;