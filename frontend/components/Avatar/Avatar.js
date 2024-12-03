// Avatar.js
// import PropTypes from 'prop-types';
import s from './Avatar.module.css';
import React from 'react';
import PropTypes from 'prop-types';

// This is a fallback icon (can be replaced with an actual icon)
const DefaultIcon = () => <span role="img" aria-label="default icon">👤</span>;

const Avatar = ({ imageUrl, userName, size }) => {
  // Function to get initials from username
  const getInitials = (name) => {
    return name ? name.split(' ').map((word) => word[0]).join('').toUpperCase() : '';
  };

  return (
    <div
      className={`relative rounded-full overflow-hidden border-2 bg-neutralLight flex items-center justify-center
        ${size === 'tiny' ? 'w-4 h-4' : ''}
        ${size === 'sm' ? 'w-8 h-8' : ''}
        ${size === 'md' ? 'w-12 h-12' : ''}
        ${size === 'lg' ? 'w-16 h-16' : ''}`}
    >
      {imageUrl ? (
        <img src={imageUrl} alt={`${userName}'s avatar`} className="object-cover w-full h-full" />
      ) : userName ? (
        <span className="font-bold text-neutralDark text-2xl">
          {getInitials(userName)}
        </span>
      ) : (
        <DefaultIcon />
      )}
    </div>
  );
};

Avatar.propTypes = {
  imageUrl: PropTypes.string,   // URL for the avatar image
  userName: PropTypes.string,   // Full name of the user
  size: PropTypes.oneOf(['tiny', 'sm', 'md', 'lg']), // Avatar size based on breakpoints
};

Avatar.defaultProps = {
  imageUrl: null,
  userName: null,
  size: 'md', // Default size
};

export default Avatar;
