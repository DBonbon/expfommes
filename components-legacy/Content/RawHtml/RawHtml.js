// components/RawHtml/RawHtml.js
import PropTypes from 'prop-types';

const RawHtml = ({ html = '', className = '' }) => (
  <div
    className={`rich-content ${className}`}
    dangerouslySetInnerHTML={{ __html: html }}
  />
);

RawHtml.propTypes = {
  html: PropTypes.string.isRequired,
  className: PropTypes.string
};

export default RawHtml;