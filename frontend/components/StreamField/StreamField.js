import React from "react";
import PropTypes from "prop-types";
import ThumbnailGallery from "../ThumbnailGallery";
import ImageText from "../ImageText";
import ImageCarousel from "../ImageCarousel";
import FeatureBlock from "../FeatureBlock";
import Highlight from "../Highlight"; // Import Highlight Component
import IconBullets from "../IconBullets"; // Import IconBullets Component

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
