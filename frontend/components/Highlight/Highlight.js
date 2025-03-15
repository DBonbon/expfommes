import React from "react";
import PropTypes from "prop-types";

const Highlight = ({ value }) => {
  return (
    <div className="p-6 bg-gray-100 rounded-lg shadow-md">
      <h2 className="text-2xl font-bold text-gray-900">{value.heading}</h2>
      <p className="text-gray-700">{value.description}</p>
    </div>
  );
};

Highlight.propTypes = {
  value: PropTypes.shape({
    heading: PropTypes.string.isRequired,
    description: PropTypes.string.isRequired,
  }).isRequired,
};

export default Highlight;
