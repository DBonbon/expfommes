import React from 'react';
import PropTypes from 'prop-types';

const CodeBlock = ({ value }) => {
  if (!value || !value.code) {
    console.warn('⚠️ No code value provided for CodeBlock component');
    return null;
  }
  
  const { language, code } = value;
  
  return (
    <div className="w-full my-8">
      <div className="max-w-4xl mx-auto bg-gray-900 rounded-lg overflow-hidden shadow-lg">
        <div className="px-4 py-2 bg-gray-800 text-gray-300 text-sm font-mono border-b border-gray-700">
          {language}
        </div>
        <pre className="p-4 overflow-x-auto text-gray-300 font-mono text-sm leading-relaxed">
          <code>{code}</code>
        </pre>
      </div>
    </div>
  );
};

CodeBlock.propTypes = {
  value: PropTypes.shape({
    language: PropTypes.string.isRequired,
    code: PropTypes.string.isRequired
  })
};

export default CodeBlock;