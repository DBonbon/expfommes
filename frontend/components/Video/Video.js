import React from 'react';
import PropTypes from 'prop-types';

const Video = ({ value }) => {
  if (!value) {
    console.warn('⚠️ No value provided for Video component');
    return null;
  }
  
  const { heading, video, embed } = value;
  
  return (
    <div className="w-full py-8 px-4 md:px-8">
      <div className="max-w-5xl mx-auto">
        {heading && (
          <h3 className="text-2xl font-bold mb-6 text-center">
            {heading}
          </h3>
        )}
        
        <div className="rounded-lg overflow-hidden shadow-lg bg-black aspect-w-16 aspect-h-9">
          {/* Self-hosted video */}
          {video && video.url && (
            <video 
              controls
              autoPlay={video.autoplay} 
              loop={video.autoplay} 
              muted={video.autoplay}
              className="w-full h-full object-cover"
            >
              <source src={video.url} type={video.content_type || 'video/mp4'} />
              Your browser does not support the video tag.
            </video>
          )}
          
          {/* Embedded video (like YouTube, Vimeo, etc.) */}
          {embed && embed.html && (
            <div 
              className="w-full h-full"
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