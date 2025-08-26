// pages/test-feature.js
import React from 'react';
import { BaseButton } from '../components/Base';

const TestFeaturePage = () => {
  return (
    <div style={{ padding: '20px', backgroundColor: '#f0f0f0', minHeight: '100vh' }}>
      <h1>Button Test Page</h1>
      
      {/* Test with inline styles - This should ALWAYS work */}
      <div style={{ marginBottom: '30px' }}>
        <h2>1. Inline Styled Button (Reference)</h2>
        <button 
          style={{
            backgroundColor: 'white',
            border: '2px solid #9E9E9E',
            color: '#4A4A4A',
            padding: '12px 24px',
            borderRadius: '8px',
            cursor: 'pointer',
            marginRight: '10px',
            fontSize: '14px',
            fontWeight: '500'
          }}
          onMouseOver={(e) => {
            e.target.style.backgroundColor = '#4B0613';
            e.target.style.color = 'white';
            e.target.style.borderColor = '#4B0613';
          }}
          onFocus={(e) => {
            e.target.style.backgroundColor = '#4B0613';
            e.target.style.color = 'white';
            e.target.style.borderColor = '#4B0613';
          }}
          onMouseOut={(e) => {
            e.target.style.backgroundColor = 'white';
            e.target.style.color = '#4A4A4A';
            e.target.style.borderColor = '#9E9E9E';
          }}
          onBlur={(e) => {
            e.target.style.backgroundColor = 'white';
            e.target.style.color = '#4A4A4A';
            e.target.style.borderColor = '#9E9E9E';
          }}
        >
          Perfect Button (Inline Styles)
        </button>
        <p><em>This should look exactly like your desired button style</em></p>
      </div>

      {/* Test BaseButton components */}
      <div style={{ marginBottom: '30px' }}>
        <h2>2. BaseButton Components</h2>
        <BaseButton 
          variant="gradient"
          style={{ marginRight: '10px', marginBottom: '10px' }}
        >
          BaseButton Gradient
        </BaseButton>

        <BaseButton 
          variant="outline"
          style={{ marginRight: '10px', marginBottom: '10px' }}
        >
          BaseButton Outline
        </BaseButton>

        <BaseButton 
          variant="solid"
          style={{ marginRight: '10px', marginBottom: '10px' }}
        >
          BaseButton Solid
        </BaseButton>

        <BaseButton 
          variant="ghost"
          style={{ marginRight: '10px', marginBottom: '10px' }}
        >
          BaseButton Ghost
        </BaseButton>
        <p><em>These should look like proper buttons if CSS is working</em></p>
      </div>

      {/* Test manual classes */}
      <div style={{ marginBottom: '30px' }}>
        <h2>3. Manual CSS Classes</h2>
        <button className="btn" style={{ marginRight: '10px', marginBottom: '10px' }}>
          .btn class
        </button>

        <button className="btn-outline" style={{ marginRight: '10px', marginBottom: '10px' }}>
          .btn-outline class
        </button>

        <button className="btn-solid" style={{ marginRight: '10px', marginBottom: '10px' }}>
          .btn-solid class
        </button>
        <p><em>These should work if CSS classes are defined</em></p>
      </div>

      {/* Debug instructions */}
      <div style={{ 
        marginTop: '30px', 
        padding: '20px', 
        backgroundColor: 'white', 
        border: '1px solid #ccc',
        borderRadius: '8px'
      }}>
        <h2>🔍 Debug Instructions</h2>
        <h3>Step 1: Visual Check</h3>
        <ul>
          <li>The inline styled button should look perfect</li>
          <li>If BaseButton looks like plain text/links → CSS not loading</li>
          <li>If manual classes work but BaseButton doesn&apos;t → component issue</li>
        </ul>

        <h3>Step 2: DevTools Check</h3>
        <ol>
          <li>Right-click on any BaseButton → &quot;Inspect Element&quot;</li>
          <li>Look in the HTML for classes like <code>btn</code>, <code>btn-outline</code></li>
          <li>In the Styles panel, check if CSS rules appear</li>
          <li>Look for any red errors in the Console tab</li>
        </ol>

        <h3>Step 3: CSS Import Check</h3>
        <p>Check if <code>design-system.css</code> is imported in:</p>
        <ul>
          <li><code>pages/_app.js</code> - look for import statement</li>
          <li><code>styles/globals.css</code> - look for @import</li>
        </ul>

        <div style={{ 
          backgroundColor: '#fff3cd', 
          border: '1px solid #ffeaa7', 
          padding: '10px', 
          borderRadius: '4px',
          marginTop: '10px'
        }}>
          <strong>Tell me:</strong> Which buttons look correct and what you see in DevTools!
        </div>
      </div>
    </div>
  );
};

export default TestFeaturePage;