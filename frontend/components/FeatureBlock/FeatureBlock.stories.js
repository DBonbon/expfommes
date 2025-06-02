// components/FeatureBlock/FeatureBlock.stories.js
import React from 'react';
import FeatureBlock from './FeatureBlock';
import FeatureBlockData from './FeatureBlock.data';

export default {
  title: 'Components/FeatureBlock',
  component: FeatureBlock,
  argTypes: {
    value: { control: 'object' }
  }
};

// Default story
export const Default = () => <FeatureBlock value={FeatureBlockData.sampleData} />;

// Story for each variation
FeatureBlockData.variations.forEach((variation) => {
  const storyName = variation.title.replace(/\s+/g, '');
  exports[storyName] = () => <FeatureBlock value={variation.value} />;
  exports[storyName].storyName = variation.title;
});

// Empty state
export const EmptyState = () => <FeatureBlock value={{ title: '' }} />;