import React from 'react';
import PropTypes from 'prop-types';
import s from './StreamField.module.css';
import ThumbnailGallery from "../ThumbnailGallery";
import ImageText from "../ImageText";
import BaseImage from '../BaseImage';
import ImageCarousel from '../ImageCarousel'; // Import ImageCarousel
import FeatureBlock from '../FeatureBlock';

const StreamField = ({ streamField = [] }) => {
    //console.log("StreamField Render:", { streamField });

    if (!streamField || streamField.length === 0) {
        return null; // Return nothing if no streamField data is available
    }

    return (
        <div className={s.Root}>
            {streamField.map((field, index) => {
                if (field.type === "h1") {
                    return <h1 key={index} className={s.blockMargin}>{field.value}</h1>;
                } else if (field.type === "h2") {
                    return <h2 key={index} className={s.blockMargin}>{field.value}</h2>;
                } else if (field.type === "paragraph") {
                    return (
                        <div
                            key={index}
                            className={s.blockMargin}
                            dangerouslySetInnerHTML={{ __html: field.value }}
                        />
                    );
                } else if (field.type === "thumbnail_gallery") {
                    return <ThumbnailGallery key={index} images={field.value} className={s.blockMargin} />;
                } else if (field.type === "image_text") {
                    return <ImageText key={index} value={field.value} className={s.blockMargin} />;
                } else if (field.type === "image_carousel") {
                    // Pass the image carousel data to ImageCarousel component
                    return <ImageCarousel key={index} value={field.value} className={s.blockMargin} />;
                } else if (field.type === "feature_block") {
                    return <FeatureBlock key={index} value={field.value} className={s.blockMargin} />;
                } else {
                    return <div key={index} className={s.blockMargin} />;
                }
            })}
        </div>
    );
};

StreamField.propTypes = {
    streamField: PropTypes.array.isRequired,
};

export default StreamField;