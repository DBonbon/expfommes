import React from 'react';
import PropTypes from 'prop-types';
import BaseImage from '../BaseImage'; // Assuming you have a BaseImage component
import CTA from '../CTA'; // Assuming you have a CTA component

const Highlight = ({ value }) => {
  if (!value) {
    console.warn('⚠️ No value provided for Highlight component');
    return null;
  }
  
  const { heading, description, image, image_on_right, cta } = value;
  
  return (
    <div className="w-full py-12 px-4 md:px-8 bg-gray-100 rounded-lg">
      <div className="max-w-6xl mx-auto">
        <div className={`flex flex-col ${image_on_right ? 'md:flex-row' : 'md:flex-row-reverse'} gap-8 items-center`}>
          {/* Text Content */}
          <div className="flex-1">
            {heading && (
              <h3 className="text-2xl md:text-3xl font-bold mb-4 text-gray-900">
                {heading}
              </h3>
            )}
            
            {description && (
              <p className="text-lg text-gray-700 mb-6">
                {description}
              </p>
            )}
            
            {cta && cta.link && (
              <div className="mt-4">
                <CTA cta={cta} />
              </div>
            )}
          </div>
          
          {/* Image */}
          {image && (
            <div className="flex-1">
              <BaseImage 
                image={image} 
                className="w-full h-auto rounded-lg shadow-lg"
              />
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

Highlight.propTypes = {
  value: PropTypes.shape({
    heading: PropTypes.string.isRequired,
    description: PropTypes.string.isRequired,
    image: PropTypes.object,
    image_on_right: PropTypes.bool,
    cta: PropTypes.object
  })
};

export default Highlight;