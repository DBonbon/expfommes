import React from 'react';
import PropTypes from 'prop-types';
import s from './ImageText.module.css';
import BaseImage from '../BaseImage';
import { classNames } from '../../utils/wagtail';

const ImageText = ({ value }) => {
    return (
        <div className={s.Root}>
            <div
                className={classNames(
                    value.reverse ? "sm:flex-row-reverse" : "sm:flex-row",
                    "flex items-center mx-auto flex-col"
                )}
            >
                <div className="w-full sm:w-2/3 md:w-3/4 lg:w-7/12 px-2">
                    <BaseImage img={value.image} />
                </div>
                <div className="w-full sm:w-1/3 md:w-1/4 lg:w-5/12 px-2">
                    <div dangerouslySetInnerHTML={{ __html: value.text }} />
                </div>
            </div>
        </div>
    );
};

ImageText.propTypes = {
    value: PropTypes.shape({
        reverse: PropTypes.bool,
        image: PropTypes.object.isRequired,
        text: PropTypes.string.isRequired,
    }).isRequired,
};

ImageText.defaultProps = {
    value: {
        reverse: false,
        image: {},
        text: '',
    },
};

export default ImageText;
