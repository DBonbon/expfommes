// components/Test/TestButton.js
import React from 'react';
import { BaseButton } from '../../Base';

const TestButton = () => {
  return (
    <div style={{ padding: '20px', backgroundColor: '#f0f0f0' }}>
      <h2>Button Test</h2>
     
      {/* Test with inline styles to see if CSS is the issue */}
      <button
        style={{
          backgroundColor: 'white',
          border: '2px solid #9E9E9E',
          color: '#4A4A4A',
          padding: '12px 24px',
          borderRadius: '8px',
          cursor: 'pointer',
          marginRight: '10px',
          marginBottom: '10px'
        }}
        onMouseOver={(e) => {
          e.target.style.backgroundColor = '#4B0613';
          e.target.style.color = 'white';
          e.target.style.borderColor = '#4B0613';
        }}
        onMouseOut={(e) => {
          e.target.style.backgroundColor = 'white';
          e.target.style.color = '#4A4A4A';
          e.target.style.borderColor = '#9E9E9E';
        }}
        onFocus={(e) => {
          e.target.style.backgroundColor = '#4B0613';
          e.target.style.color = 'white';
          e.target.style.borderColor = '#4B0613';
        }}
        onBlur={(e) => {
          e.target.style.backgroundColor = 'white';
          e.target.style.color = '#4A4A4A';
          e.target.style.borderColor = '#9E9E9E';
        }}
      >
        Inline Styled Button (Should Work)
      </button>
      <br />
      {/* Test BaseButton with explicit class */}
      <BaseButton
        variant="outline"
        style={{ marginRight: '10px', marginBottom: '10px' }}
      >
        BaseButton Outline
      </BaseButton>
      <BaseButton
        variant="gradient"
        style={{ marginRight: '10px', marginBottom: '10px' }}
      >
        BaseButton Gradient
      </BaseButton>
      <BaseButton
        variant="solid"
        style={{ marginRight: '10px', marginBottom: '10px' }}
      >
        BaseButton Solid
      </BaseButton>
      <br />
      {/* Test with manual class application */}
      <button
        className="btn-outline"
        style={{ marginRight: '10px', marginBottom: '10px' }}
      >
        Manual .btn-outline
      </button>
      <button
        className="btn"
        style={{ marginRight: '10px', marginBottom: '10px' }}
      >
        Manual .btn
      </button>
      {/* Test with forced inline + class */}
      <button
        className="btn"
        style={{
          backgroundColor: 'white !important',
          border: '2px solid #9E9E9E !important',
          color: '#4A4A4A !important',
          padding: '12px 24px !important',
          borderRadius: '8px !important',
          marginRight: '10px',
          marginBottom: '10px'
        }}
      >
        Forced Inline + .btn Class
      </button>
      {/* Debug info */}
      <div style={{ marginTop: '20px', padding: '10px', backgroundColor: 'white', border: '1px solid #ccc' }}>
        <h3>Debug Instructions:</h3>
        <ol>
          <li><strong>Inline Styled Button</strong> should always work and show the correct appearance</li>
          <li>Open browser DevTools (F12)</li>
          <li>Right-click on any BaseButton and select &quot;Inspect&quot;</li>
          <li>Check if you see classes like <code>btn</code>, <code>btn-outline</code> in the HTML</li>
          <li>In the Styles panel, look for the CSS rules - are they there?</li>
          <li>If CSS rules are missing, the design-system.css file isn&apos;t loading</li>
        </ol>
       
        <h4>What to tell me:</h4>
        <ul>
          <li>Which buttons look correct vs broken?</li>
          <li>Do you see the CSS classes in DevTools?</li>
          <li>Any console errors about CSS files?</li>
        </ul>
      </div>
    </div>
  );
};

export default TestButton;