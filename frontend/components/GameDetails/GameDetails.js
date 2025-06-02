import React from 'react';
import PropTypes from 'prop-types';
import s from './GameDetails.module.css';

const GameDetails = ({ language = '', minRecommendedAge = 0, maxRecommendedAge = 0, POS = '' }) => {
    return (
        <div className={s.DetailsContainer}>
            <p>Language: {language}</p>
            <p>Min Recommended Age: {minRecommendedAge}</p>
            <p>Max Recommended Age: {maxRecommendedAge}</p>
            <p>POS: {POS}</p>
        </div>
    );
};

GameDetails.propTypes = {
    language: PropTypes.string,
    minRecommendedAge: PropTypes.number,
    maxRecommendedAge: PropTypes.number,
    POS: PropTypes.string,
};

export default GameDetails;
