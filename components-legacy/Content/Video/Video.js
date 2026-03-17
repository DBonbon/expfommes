import React from 'react';
import PropTypes from 'prop-types';

const Video = ({ value }) => {
  if (!value) {
    console.warn('⚠️ No value provided for Video component');
    return null;
  }
  
  const { heading, video, embed } = value;
  
  return (
    <div className="media-block">
      <div className="video-container">
        {heading && (
          <h3 className="display-2">
            {heading}
          </h3>
        )}
        
        <div className="video-player">
          {/* Self-hosted video */}
          {video && video.url && (
            <video 
              controls
              autoPlay={video.autoplay} 
              loop={video.autoplay} 
              muted={video.autoplay}
              className="video-element"
            >
              <source src={video.url} type={video.content_type || 'video/mp4'} />
              Your browser does not support the video tag.
            </video>
          )}
          
          {/* Embedded video (like YouTube, Vimeo, etc.) */}
          {embed && embed.html && (
            <div 
              className="video-embed"
              dangerouslySetInnerHTML={{ __html: embed.html }} 
            />
          )}
        </div>
      </div>
    </div>
  );
};

Video.propTypes = {
  value: PropTypes.shape({
    heading: PropTypes.string,
    video: PropTypes.shape({
      url: PropTypes.string,
      content_type: PropTypes.string,
      autoplay: PropTypes.bool
    }),
    embed: PropTypes.shape({
      html: PropTypes.string
    })
  })
};

export default Video;