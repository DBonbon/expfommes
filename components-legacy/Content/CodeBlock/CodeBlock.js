// components/CodeBlock/index.js
import React from 'react';
import PropTypes from 'prop-types';

const CodeBlock = ({ value }) => {
  if (!value || !value.code) return null;
  const { language, code } = value;

  return (
    <div className="text-block">
      <div className="max-w-4xl mx-auto overflow-hidden rounded-lg shadow-lg">
        <div className="py-2 px-4 bg-black/80 text-white/90 text-xs font-mono border-b border-black/40">
          {language}
        </div>
        <pre className="codeblock">
          <code>{code}</code>
        </pre>
      </div>
    </div>
  );
};

CodeBlock.propTypes = {
  value: PropTypes.shape({
    language: PropTypes.string.isRequired,
    code: PropTypes.string.isRequired,
  }),
};

export default CodeBlock;
