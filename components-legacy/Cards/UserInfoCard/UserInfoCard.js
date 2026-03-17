// components/Domain/UserInfoCard/UserInfoCard.js
import React from 'react';
import PropTypes from 'prop-types';
import { BaseAvatar } from '../../Base';

const UserInfoCard = ({ 
  userInfo,
  title,
  maxBioLength = 140,
  showUsername = true,
  avatarSize = 'lg',
}) => {
  if (!userInfo) {
    return null; // Don't render if no user info
  }

  const { username, displayName, firstName, lastName, additionalInformation, photo } = userInfo;

  const name = displayName || `${firstName} ${lastName}`.trim() || title;
  
  const bio = additionalInformation || '';
  const truncatedBio = bio.length > maxBioLength 
    ? `${bio.substring(0, maxBioLength)}...` 
    : bio;

  return (
    <div className="card">
      <div className="card-body">
        {/* Avatar */}
        <div className="flex justify-center mb-md">
          <BaseAvatar
            imageUrl={photo}
            userName={name}
            size={avatarSize}
          />
        </div>

        {/* Name */}
        <h3 className="title-3 text-center mb-xs">
          {name}
        </h3>

        {/* Username */}
        {showUsername && username && (
          <p className="text-xs text-neutralMedium text-center mb-sm">
            @{username}
          </p>
        )}

        {/* Bio */}
        {truncatedBio && (
          <p className="text-sm text-neutralDark text-center leading-relaxed">
            {truncatedBio}
          </p>
        )}
      </div>
    </div>
  );
};

UserInfoCard.propTypes = {
  userInfo: PropTypes.shape({
    username: PropTypes.string,
    displayName: PropTypes.string,
    firstName: PropTypes.string,
    lastName: PropTypes.string,
    additionalInformation: PropTypes.string,
    photo: PropTypes.string,
  }),
  title: PropTypes.string, // Fallback if no displayName
  maxBioLength: PropTypes.number,
  showUsername: PropTypes.bool,
  avatarSize: PropTypes.oneOf(['xs', 'sm', 'md', 'lg', 'xl']),
};

export default UserInfoCard;