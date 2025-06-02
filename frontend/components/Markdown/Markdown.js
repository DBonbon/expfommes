import React from 'react';
import PropTypes from 'prop-types';

const Markdown = ({ value }) => {
  if (!value) {
    console.warn('⚠️ No value provided for Markdown component');
    return null;
  }
  
  // If we have HTML content pre-rendered from the backend
  if (value.code) {
    return (
      <div className="w-full my-6 px-4">
        <div 
          className="max-w-4xl mx-auto prose lg:prose-lg"
          dangerouslySetInnerHTML={{ __html: value.code }}
        />
      </div>
    );
  }
  
  // If we have raw markdown (less likely in this setup)
  return (
    <div className="w-full my-6 px-4">
      <div className="max-w-4xl mx-auto">
        <pre className="whitespace-pre-wrap">
          {value}
        </pre>
      </div>
    </div>
  );
};

Markdown.propTypes = {
  value: PropTypes.oneOfType([
    PropTypes.string,
    PropTypes.shape({
      code: PropTypes.string.isRequired
    })
  ]).isRequired
};

export default Markdown;