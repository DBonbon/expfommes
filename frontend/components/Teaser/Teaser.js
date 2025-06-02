import React from 'react';
import PropTypes from 'prop-types';
import BaseImage from '../BaseImage'; // Assuming you have a BaseImage component
import Link from 'next/link'; // Using Next.js Link

const Teaser = ({ value }) => {
  if (!value) {
    console.warn('⚠️ No value provided for Teaser component');
    return null;
  }
  
  const { title, subtitle, image, link } = value;
  
  const TeaserContent = () => (
    <div className="group h-full flex flex-col overflow-hidden rounded-lg shadow-lg transition-all duration-300 hover:shadow-xl bg-white">
      {image && (
        <div className="w-full h-48 overflow-hidden">
          <BaseImage 
            image={image} 
            className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
          />
        </div>
      )}
      
      <div className="flex flex-col flex-grow p-6">
        {title && (
          <h3 className="text-xl font-bold mb-2 text-gray-900">
            {title}
          </h3>
        )}
        
        {subtitle && (
          <p className="text-gray-600 mb-4">
            {subtitle}
          </p>
        )}
        
        {link && (
          <div className="mt-auto pt-4">
            <span className="text-blue-600 font-medium group-hover:text-blue-800 flex items-center">
              Read more
              <svg className="ml-2 w-4 h-4 transition-transform group-hover:translate-x-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M14 5l7 7m0 0l-7 7m7-7H3" />
              </svg>
            </span>
          </div>
        )}
      </div>
    </div>
  );
  
  // Wrap with link if provided
  if (link) {
    // Check if it's an internal or external link
    if (link.startsWith('/') || link.startsWith('#')) {
      return (
        <Link href={link} className="block h-full">
          <TeaserContent />
        </Link>
      );
    } else {
      return (
        <a href={link} className="block h-full" target="_blank" rel="noopener noreferrer">
          <TeaserContent />
        </a>
      );
    }
  }
  
  // Return without link wrapper
  return <TeaserContent />;
};

Teaser.propTypes = {
  value: PropTypes.shape({
    title: PropTypes.string.isRequired,
    subtitle: PropTypes.string,
    image: PropTypes.object,
    link: PropTypes.string
  })
};

export default Teaser;