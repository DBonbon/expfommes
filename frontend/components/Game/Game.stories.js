/* global module */

import React from 'react';
import Game from './Game';
import data from './Game.data';

const GameStory = {
    title: 'Components/Game',
    component: Game,
};
export default GameStory;

export const GameWithData = () => <Game {...data} />;
export const GameWithoutData = () => <Game />;
