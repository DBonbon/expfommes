import React from 'react';
import PropTypes from 'prop-types';
import Icon from '../Icon'; // Assuming you have an Icon component
import CTA from '../CTA'; // Assuming you have a CTA component

const Headline = ({ value }) => {
  if (!value) {
    console.warn('⚠️ No value provided for Headline component');
    return null;
  }

  const { heading, sub_heading, intro, CTA, icon, dark_background } = value;
  
  return (
    <div className={`w-full py-12 px-4 md:px-8 ${dark_background ? 'bg-gray-900 text-white' : 'bg-white text-gray-800'}`}>
      <div className="max-w-4xl mx-auto">
        <div className="flex flex-col items-center text-center">
          {icon && (
            <div className="mb-4">
              <Icon icon={icon} className={`h-12 w-12 ${dark_background ? 'text-blue-400' : 'text-blue-600'}`} />
            </div>
          )}
          
          {heading && (
            <h2 className="text-3xl md:text-4xl font-bold mb-4">
              {heading}
            </h2>
          )}
          
          {sub_heading && (
            <p className="text-xl md:text-2xl font-medium mb-4">
              {sub_heading}
            </p>
          )}
          
          {intro && (
            <p className="text-lg mb-6">
              {intro}
            </p>
          )}
          
          {CTA && CTA.link && (
            <div className="mt-4">
              <CTA CTA={CTA} />
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

Headline.propTypes = {
  value: PropTypes.shape({
    heading: PropTypes.string,
    sub_heading: PropTypes.string,
    intro: PropTypes.string,
    CTA: PropTypes.object,
    icon: PropTypes.object,
    dark_background: PropTypes.bool
  })
};

export default Headline;