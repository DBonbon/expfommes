// pages/test-feature.js
import React from 'react';
import FeatureBlock from '../components/FeatureBlock';

// This is the exact structure from your API response
const sampleBlock = {
  "type": "feature_block",
  "value": {
    "title": "my featire",
    "description": "amazing freature",
    "image": null,
    "button_text": "botton",
    "button_url": "http://www.google.com",
    "background_color": "blue",
    "custom_bg_color": "",
    "text_alignment": "left",
    "button_position": "inline"
  },
  "id": "48940e1e-e045-4bbd-95d3-7ca10bf3b299"
};

const TestFeaturePage = () => {
  return (
    <div style={{ maxWidth: '800px', margin: '0 auto', padding: '20px' }}>
      <h1>Feature Block Test Page</h1>
      
      <section style={{ marginBottom: '40px' }}>
        <h2>Test 1: Passing the entire block object</h2>
        <FeatureBlock {...sampleBlock} />
      </section>
      
      <section style={{ marginBottom: '40px' }}>
        <h2>Test 2: Passing just the value property</h2>
        <FeatureBlock value={sampleBlock.value} />
      </section>
      
      <section style={{ marginBottom: '40px' }}>
        <h2>Test 3: Passing value properties directly</h2>
        <FeatureBlock {...sampleBlock.value} />
      </section>
      
      <section style={{ marginBottom: '40px' }}>
        <h2>Test 4: Raw HTML Output</h2>
        <div 
          style={{ 
            padding: '15px',
            border: '1px solid #ddd',
            borderRadius: '5px'
          }}
        >
          <h3>Feature Block: {sampleBlock.value.title}</h3>
          <p>{sampleBlock.value.description}</p>
          <a href={sampleBlock.value.button_url}>{sampleBlock.value.button_text}</a>
        </div>
      </section>
      
      <section>
        <h2>Raw JSON Data</h2>
        <pre style={{ 
          backgroundColor: '#f5f5f5', 
          padding: '15px',
          borderRadius: '5px',
          overflow: 'auto'
        }}>
          {JSON.stringify(sampleBlock, null, 2)}
        </pre>
      </section>
    </div>
  );
};

export default TestFeaturePage;