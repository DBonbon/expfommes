// import PropTypes from 'prop-types';
import s from './Card.module.css';
import React from 'react';
import PropTypes from 'prop-types';
import Image from 'next/image';

const Card = ({ title, imageUrl, description, footerContent, className = '' }) => {
    return (
        <div className={`bg-white shadow-lg rounded-lg overflow-hidden ${className}`}>
            {/* Card Header */}
            <div className="p-4 border-b border-gray-200">
                <h3 className="text-lg font-semibold text-gray-800">{title}</h3>
            </div>

            {/* Card Image */}
            <div className="relative w-full h-64">
                <Image
                    src={imageUrl}
                    alt={title}
                    layout="fill"
                    objectFit="cover"
                    className="w-full h-full object-cover"
                />
            </div>

            {/* Card Body */}
            <div className="p-4">
                <p className="text-gray-600">{description}</p>
            </div>

            {/* Card Footer */}
            <div className="p-4 bg-gray-100 border-t border-gray-200">
                {footerContent}
            </div>
        </div>
    );
};

Card.propTypes = {
    title: PropTypes.string.isRequired,
    imageUrl: PropTypes.string.isRequired,
    description: PropTypes.string,
    footerContent: PropTypes.node,
    className: PropTypes.string,
};
Card.defaultProps = {};

export default Card;
