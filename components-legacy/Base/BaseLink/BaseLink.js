// components/BaseLink/BaseLink.js
import PropTypes from 'prop-types';
import Link from 'next/link';

const BaseLink = ({ href = '#', children, className = '' }) => {
  return (
    <Link
      href={href}
      className={`base-link ${className}`}
    >
      {children}
    </Link>
  );
};

BaseLink.propTypes = {
  href: PropTypes.string,
  children: PropTypes.node.isRequired,
  className: PropTypes.string,
};

export default BaseLink;