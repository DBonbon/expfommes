import React from "react";
import PropTypes from "prop-types";
import ThumbnailGallery from "../ThumbnailGallery";
import ImageText from "../ImageText";
import ImageCarousel from "../ImageCarousel";
import FeatureBlock from "../FeatureBlock";
import Highlight from "../Highlight";
import IconBullets from "../IconBullets";
import Hero from "../Hero"; // Import new components
import Headline from "../Headline";
import Teaser from "../Teaser";
import StandaloneCta from "../StandaloneCta";
import Video from "../Video";
import CodeBlock from "../CodeBlock";
import Markdown from "../Markdown";
import Logos from "../Logos";
import Embed from "../Embed";

const StreamField = ({ streamField = [] }) => {
  console.log("📡 StreamField Data Received:", streamField); // Debugging
  
  if (!streamField || streamField.length === 0) {
    console.warn("⚠️ StreamField is empty or undefined");
    return null;
  }
  
  return (
    <div className="p-4">
      {streamField.map((field, index) => {
        console.log(`🔍 Processing field:`, field.type, field.value); // Debugging
        
        if (!field.value) {
          console.warn(`⚠️ No value for field type ${field.type}`, field);
          return null;
        }
        
        switch (field.type) {
          case "h1":
            return <h1 key={index} className="text-3xl font-bold">{field.value}</h1>;
            
          case "h2":
            return <h2 key={index} className="text-2xl font-semibold">{field.value}</h2>;
            
          case "paragraph":
            return (
              <div key={index} className="text-lg" dangerouslySetInnerHTML={{ __html: field.value }} />
            );
            
          case "thumbnail_gallery":
            return <ThumbnailGallery key={index} images={field.value} />;
            
          case "image_text":
            return <ImageText key={index} value={field.value} />;
            
          case "image_carousel":
            return <ImageCarousel key={index} value={field.value} />;
            
          case "feature_block":
            return <FeatureBlock key={index} value={field.value} />;
            
          case "highlight":
            return <Highlight key={index} value={field.value} />;
            
          case "icon_bullets":
            return <IconBullets key={index} value={field.value} />;
            
          // New components
          case "hero":
            return <Hero key={index} value={field.value} />;
            
          case "headline":
            return <Headline key={index} value={field.value} />;
            
          case "teaser":
            return <Teaser key={index} value={field.value} />;
            
          case "standalone_cta":
            return <StandaloneCta key={index} value={field.value} />;
            
          case "video":
            return <Video key={index} value={field.value} />;
            
          case "code_block":
            return <CodeBlock key={index} value={field.value} />;
            
          case "markdown":
            return <Markdown key={index} value={field.value} />;

          case "logos":
            // Accepts either an array or { items: [...], heading }
            return <Logos key={index} items={Array.isArray(field.value) ? field.value : (field.value?.logos || field.value?.items || [])} heading={field.value?.heading} />;
          
          case "embed":
            // Wagtail EmbedBlock often serializes to { html } or { url }
            return <Embed key={index} value={field.value} />;
            
          default:
            console.warn(`⚠️ Unhandled StreamField type: ${field.type}`);
            return null;
        }
      })}
    </div>
  );
};

StreamField.propTypes = {
  streamField: PropTypes.arrayOf(
    PropTypes.shape({
      type: PropTypes.string.isRequired,
      value: PropTypes.any.isRequired,
    })
  ).isRequired,
};

export default StreamField;
