import React, { useState } from 'react';
import PropTypes from 'prop-types';

const FAQItem = ({ question, answer }) => {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className="faq-item border-b border-neutralLight/30 pb-md mb-md last:border-b-0 last:mb-0">
      <button
        className="faq-question w-full text-left title-4 font-medium text-neutralDark hover:text-primary transition-colors duration-200 flex items-center justify-between py-sm focus:outline-none focus:ring-2 focus:ring-primary/20 rounded"
        onClick={() => setIsOpen(!isOpen)}
        aria-expanded={isOpen}
      >
        <span>{question}</span>
        <span 
          className={`text-lg transition-transform duration-200 ${
            isOpen ? 'rotate-180' : 'rotate-0'
          }`}
        >
          ▼
        </span>
      </button>
      
      {isOpen && (
        <div className="faq-answer mt-sm pl-md">
          <p className="text-base text-neutralDark leading-relaxed">
            {answer}
          </p>
        </div>
      )}
    </div>
  );
};

FAQItem.propTypes = {
  question: PropTypes.string.isRequired,
  answer: PropTypes.string.isRequired,
};

export default FAQItem;
