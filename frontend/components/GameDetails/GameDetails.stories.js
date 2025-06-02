/* global module */

import React from 'react';
import GameDetails from './GameDetails';
import data from './GameDetails.data';

const GameDetailsStory = {
    title: 'Components/GameDetails',
    component: GameDetails,
};
export default GameDetailsStory;

export const GameDetailsWithData = () => <GameDetails {...data} />;
export const GameDetailsWithoutData = () => <GameDetails />;
