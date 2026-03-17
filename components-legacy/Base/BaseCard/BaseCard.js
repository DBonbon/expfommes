// components/BaseCard/index.js
import React from 'react';
import PropTypes from 'prop-types';
import Link from 'next/link';
import BaseImage from '../BaseImage';

const BaseCard = ({
  title,
  subtitle,
  smallText,
  image,
  description,
  footerContent,
  href,
  className = '',
  imageClassName = 'w-full h-28 sm:h-32 lg:h-36', // ↓ default smaller height for squarish cards
}) => {
  return (
    <div className={`card ${className}`}>
      {(title || subtitle || smallText) && (
        <div className="card-header">
          {subtitle && <p>{subtitle}</p>}
          {smallText && <small>{smallText}</small>}
          {title && <h4>{title}</h4>}
        </div>
      )}

      <div className="card-body">
        {image && (
          <div className="relative overflow-hidden rounded-xl aspect-square sm:aspect-[4/3] lg:aspect-[3/2]">
            <BaseImage
              image={image}
              fit="cover"
              className="absolute inset-0 w-full h-full object-cover"
            />
    </div>
        )}
        {description && <p className="px-mb py-3 text-sm text-neutralDark">{description}</p>}
      </div>

      <div className="card-footer">
        {href ? (
          <Link href={href} className="btn-ghost">
            Read More →
          </Link>
        ) : null}
        {footerContent && <div>{footerContent}</div>}
      </div>
    </div>
  );
};

BaseCard.propTypes = {
  title: PropTypes.string,
  subtitle: PropTypes.string,
  smallText: PropTypes.string,
  image: PropTypes.oneOfType([PropTypes.object, PropTypes.string]),
  description: PropTypes.string,
  footerContent: PropTypes.node,
  href: PropTypes.string,
  className: PropTypes.string,
  imageClassName: PropTypes.string,
};

export default BaseCard;
