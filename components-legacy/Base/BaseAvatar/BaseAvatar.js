// components/Base/BaseAvatar/BaseAvatar.js
import React from 'react';
import PropTypes from 'prop-types';

const DefaultIcon = () => <span role="img" aria-label="avatar">👤</span>;

const sizeMap = {
  tiny: 'avatar-xs',
  sm: 'avatar-sm',
  md: 'avatar-md',
  lg: 'avatar-lg',
  xl: 'avatar-xl',
};

const getInitials = (name) => {
  if (!name) return '';

  const words = name.trim().split(' ').filter(w => w.length > 0);

  if (words.length === 0) return '';
  if (words.length === 1) {
    // Single word: take first 2 letters (e.g., "john" -> "JO")
    return words[0].substring(0, 2).toUpperCase();
  }

  // Multiple words: take first letter of first and last word (e.g., "john doe" -> "JD")
  return (words[0][0] + words[words.length - 1][0]).toUpperCase();
};

const BaseAvatar = ({ 
  imageUrl = null, 
  userName = null, 
  size = 'md', 
  className = '' 
}) => {
  const sizeClass = sizeMap[size] || sizeMap.md;
  
  // Get API URL from environment
  const API_URL = process.env.NEXT_PUBLIC_API_URL || '';
  
  // Add API URL prefix if it's a relative path
  const fullImageUrl = imageUrl && !imageUrl.startsWith('http') 
    ? API_URL + imageUrl 
    : imageUrl;

  return (
    <div className={`avatar ${sizeClass} ${className}`}>
      {fullImageUrl ? (
        <img 
          src={fullImageUrl} 
          alt={userName ? `${userName}'s avatar` : 'avatar'} 
        />
      ) : userName ? (
        <span className="font-bold">{getInitials(userName)}</span>
      ) : (
        <DefaultIcon />
      )}
    </div>
  );
};

BaseAvatar.propTypes = {
  imageUrl: PropTypes.string,
  userName: PropTypes.string,
  size: PropTypes.oneOf(['tiny', 'sm', 'md', 'lg', 'xl']),
  className: PropTypes.string,
};

export default BaseAvatar;