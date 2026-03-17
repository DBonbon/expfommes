// components/Card/Card.js
import React from 'react';
import PropTypes from 'prop-types';
import Image from 'next/image';

const Card = ({ title, imageUrl, description, footerContent, className = '' }) => {
    return (
        <div className={`card ${className}`}>
            {/* Card Header */}
            <div className="card-header">
                <h3>{title}</h3>
            </div>

            {/* Card Image */}
            <div className="card-body">
                <div className="relative w-full h-64">
                    <Image
                        src={imageUrl}
                        alt={title}
                        layout="fill"
                        objectFit="cover"
                        className="w-full h-full object-cover"
                    />
                </div>
            </div>

            {/* Card Description */}
            <div className="card-body">
                <p className="text-neutralDark">{description}</p>
            </div>

            {/* Card Footer */}
            {footerContent && (
                <div className="card-footer">
                    {footerContent}
                </div>
            )}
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

export default Card;