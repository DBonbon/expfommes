// components/Base/BaseLogo/BaseLogo.js
import React from 'react';
import PropTypes from 'prop-types';
import BaseImage from '../BaseImage';

const BaseLogo = ({ 
  image, 
  alt, 
  className = '',
  size = 'md',
  grayscale = true 
}) => {
  if (!image) return null;

  // Size variants - all logos will fit these constraints
  const sizeClasses = {
    sm: 'w-16 h-12',      // Small: 64x48px
    md: 'w-20 h-16',      // Medium: 80x64px  
    lg: 'w-24 h-20',      // Large: 96x80px
    xl: 'w-32 h-24'       // XL: 128x96px
  };

  const sizeClass = sizeClasses[size] || sizeClasses.md;

  // Base styling for logos
  const logoClasses = [
    'flex items-center justify-center',
    'p-sm',
    grayscale ? 'grayscale hover:grayscale-0' : '',
    'opacity-70 hover:opacity-100',
    sizeClass,
    className
  ].filter(Boolean).join(' ');

  return (
    <div className={logoClasses}>
      <BaseImage 
        image={image}
        alt={alt || image.alt || 'Logo'}
        fit="contain"
        className="w-full h-full object-contain"
        priority={false}
      />
    </div>
  );
};

BaseLogo.propTypes = {
  image: PropTypes.oneOfType([
    PropTypes.object,
    PropTypes.string
  ]).isRequired,
  alt: PropTypes.string,
  className: PropTypes.string,
  size: PropTypes.oneOf(['sm', 'md', 'lg', 'xl']),
  grayscale: PropTypes.bool,
};

export default BaseLogo;