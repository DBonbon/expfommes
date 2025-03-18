/* global module */

import React from 'react';
import CodeBlock from './CodeBlock';
import data from './CodeBlock.data';

const CodeBlockStory = {
    title: 'Components/CodeBlock',
    component: CodeBlock,
};
export default CodeBlockStory;

export const CodeBlockWithData = () => <CodeBlock {...data} />;
export const CodeBlockWithoutData = () => <CodeBlock />;
