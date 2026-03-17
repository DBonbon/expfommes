'use client';
import { useMemo, useState } from 'react';
import PropTypes from 'prop-types';

export default function SuperIsolatedTestIcon({
  title = 'Starter tile',
  subtitle = 'Hover me to straighten the background icon.',
  iconSvg,
  accent = '#0e7c86',
  className = '',
}) {
  const defaultIcon = `
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"
     fill="none" stroke="currentColor" stroke-width="2"
     stroke-linecap="round" stroke-linejoin="round">
  <path d="M5 13l4 4L19 7"/>
</svg>`.trim();

  const smallIconSvg = iconSvg || defaultIcon;

  // Data URL for the big background mask (recolored)
  const dataUrl = useMemo(() => {
    const recolored = smallIconSvg.replace(/currentColor/g, accent);
    return `url("data:image/svg+xml;utf8,${encodeSVG(recolored)}")`;
  }, [smallIconSvg, accent]);

  const [hover, setHover] = useState(false);

  // ---- Inline styles (no external CSS) ----
  const wrapStyle = {
    // total isolation: don't inherit anything important
    background: '#0b0f14',
    padding: 24,
    minHeight: 120,
    color: '#e9f1f2',
    fontFamily:
      'system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif',
    lineHeight: 1.5,
    WebkitFontSmoothing: 'antialiased',
    MozOsxFontSmoothing: 'grayscale',
  };

  const cardStyle = {
    position: 'relative',
    overflow: 'hidden',
    borderRadius: 14,
    padding: '18px 18px 22px',
    border: '1px solid rgba(255,255,255,0.12)',
    background:
      'linear-gradient(180deg, rgba(255,255,255,.02), rgba(255,255,255,0))',
    color: '#e9f1f2',
    transition: 'border-color .25s ease, background .25s ease',
    maxWidth: 340,
    cursor: 'default',
  };

  if (hover) {
    cardStyle.borderColor = accent;
    cardStyle.background =
      'linear-gradient(180deg, rgba(255,255,255,.04), rgba(255,255,255,0))';
  }

  const iconFgStyle = {
    width: 40,
    height: 40,
    display: 'block',
    color: accent,
  };

  // The two large background layers (use CSS mask via inline styles)
  const commonBg = {
    position: 'absolute',
    right: ' -10%',
    top: ' -20%',
    width: 240,
    height: 240,
    transformOrigin: '20% 20%',
    transition: 'transform .45s cubic-bezier(.2,.8,.2,1), opacity .25s ease',
    WebkitMaskImage: dataUrl,
    WebkitMaskRepeat: 'no-repeat',
    WebkitMaskPosition: 'center',
    WebkitMaskSize: 'contain',
    maskImage: dataUrl,
    maskRepeat: 'no-repeat',
    maskPosition: 'center',
    maskSize: 'contain',
    pointerEvents: 'none',
    zIndex: 0,
  };

  const bgTintStyle = {
    ...commonBg,
    background: accent,
    opacity: hover ? 0.16 : 0.12,
    transform: hover ? 'rotate(0deg) scale(1.4)' : 'rotate(-8deg) scale(1.4)',
  };

  const bgWhiteStyle = {
    ...commonBg,
    background:
      'radial-gradient(40% 40% at 65% 35%, rgba(255,255,255,.35), rgba(255,255,255,0) 70%)',
    mixBlendMode: 'screen',
    opacity: hover ? 0.16 : 0.22,
    transform: hover ? 'rotate(0deg) scale(1.4)' : 'rotate(-8deg) scale(1.4)',
  };

  const titleStyle = { margin: '10px 0 4px', fontWeight: 600 };
  const subStyle = { margin: 0, opacity: 0.85, fontSize: '0.95rem' };

  return (
    <div className={className} style={wrapStyle}>
      <div
        style={cardStyle}
        role="group"
        aria-label="Test icon tile"
        onMouseEnter={() => setHover(true)}
        onMouseLeave={() => setHover(false)}
      >
        {/* big BG layers */}
        <div style={bgTintStyle} />
        <div style={bgWhiteStyle} />

        {/* small foreground outlined icon */}
        <div
          style={iconFgStyle}
          aria-hidden="true"
          // keep the inline SVG; the stroke uses currentColor (accent)
          dangerouslySetInnerHTML={{ __html: smallIconSvg }}
        />

        <h3 style={titleStyle}>{title}</h3>
        <p style={subStyle}>{subtitle}</p>
      </div>
    </div>
  );
}

SuperIsolatedTestIcon.propTypes = {
  title: PropTypes.string,
  subtitle: PropTypes.string,
  iconSvg: PropTypes.string,
  accent: PropTypes.string,
  className: PropTypes.string,
};

function encodeSVG(svg) {
  return svg
    .replace(/\n+/g, '')
    .replace(/>\s+</g, '><')
    .replace(/"/g, "'")
    .replace(/</g, '%3C')
    .replace(/>/g, '%3E')
    .replace(/#/g, '%23')
    .replace(/\(/g, '%28')
    .replace(/\)/g, '%29')
    .replace(/\s+/g, ' ');
}
