// components/FeatureBlock/FeatureBlock.js
import React from 'react';
import PropTypes from 'prop-types';
import s from './FeatureBlock.module.css';
import BaseImage from '../BaseImage';

const FeatureBlock = (props) => {
    // Access the value from props - this handles both direct value prop and field.value structure
    const blockData = props.value || {};
    
    // Extract all properties with defaults
    const {
        title = '',
        description = '',
        image = null,
        button_text = '',
        button_url = '',
        background_color = 'white',
        custom_bg_color = '',
        text_alignment = 'left',
        button_position = 'inline'
    } = blockData;

    // Skip rendering if no title
    if (!title) {
        return null;
    }

    // Get background class based on background_color
    let bgColorClass;
    switch (background_color) {
        case 'gray':
            bgColorClass = s.bgGray;
            break;
        case 'blue':
            bgColorClass = s.bgBlue;
            break;
        default:
            bgColorClass = s.bgWhite;
    }

    // Get text alignment class
    let alignClass;
    switch (text_alignment) {
        case 'center':
            alignClass = s.alignCenter;
            break;
        case 'right':
            alignClass = s.alignRight;
            break;
        default:
            alignClass = s.alignLeft;
    }

    // Custom background color styles
    const customStyle = {};
    if (background_color === 'custom' && custom_bg_color) {
        customStyle.backgroundColor = custom_bg_color;
    }

    return (
        <div 
            className={`${s.Root} ${bgColorClass} ${alignClass}`}
            style={customStyle}
        >
            <div className={s.Container}>
                <h2 className={s.Title}>{title}</h2>
                
                <div className={s.Content}>
                    {image && (
                        <div className={s.ImageContainer}>
                            <BaseImage image={image} />
                        </div>
                    )}
                    
                    <div className={s.TextContainer}>
                        {description && (
                            <div className={s.Description}>
                                {description}
                            </div>
                        )}
                        
                        {button_position === 'inline' && button_text && button_url && (
                            <a href={button_url} className={s.Button}>
                                {button_text}
                            </a>
                        )}
                    </div>
                </div>
                
                {button_position === 'below' && button_text && button_url && (
                    <div className={s.ButtonContainer}>
                        <a href={button_url} className={s.Button}>
                            {button_text}
                        </a>
                    </div>
                )}
            </div>
        </div>
    );
};

FeatureBlock.propTypes = {
    value: PropTypes.shape({
        title: PropTypes.string,
        description: PropTypes.string,
        image: PropTypes.object,
        button_text: PropTypes.string,
        button_url: PropTypes.string,
        background_color: PropTypes.string,
        custom_bg_color: PropTypes.string,
        text_alignment: PropTypes.string,
        button_position: PropTypes.string
    })
};

export default FeatureBlock;