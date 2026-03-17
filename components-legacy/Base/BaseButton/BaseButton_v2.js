// components/Base/BaseButton/BaseButton_v2.js
import React from 'react';
import PropTypes from 'prop-types';

const BaseButton = ({ 
  variant = 'primary',
  size = 'md',
  disabled = false,
  className = '',
  children,
  ...props 
}) => {
  // Map variant to CSS class
  const variantClass = {
    primary: 'btn-primary',
    secondary: 'btn-secondary',
    outline: 'btn-outline',
    ghost: 'btn-ghost',
  }[variant];
  
  // Map size to CSS class
  const sizeClass = {
    sm: 'btn-sm',
    md: '', // default, no extra class needed
    lg: 'btn-lg',
  }[size];
  
  // Combine classes
  const buttonClasses = [
    'btn',           // base class
    variantClass,    // variant class
    sizeClass,       // size class
    className,       // user's custom classes
  ].filter(Boolean).join(' '); // filter removes empty strings
  
  return (
    <button
      className={buttonClasses}
      disabled={disabled}
      {...props}
    >
      {children}
    </button>
  );
};

BaseButton.propTypes = {
  variant: PropTypes.oneOf(['primary', 'secondary', 'outline', 'ghost']),
  size: PropTypes.oneOf(['sm', 'md', 'lg']),
  disabled: PropTypes.bool,
  className: PropTypes.string,
  children: PropTypes.node.isRequired,
};

export default BaseButton;