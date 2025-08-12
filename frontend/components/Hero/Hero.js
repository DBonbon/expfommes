import React from 'react';
import PropTypes from 'prop-types';
import BaseImage from '../BaseImage';
import Icon from '../Icon';

const posMap = {
  tl: 'items-start justify-start text-left',
  tc: 'items-start justify-center text-center',
  tr: 'items-start justify-end text-right',
  cl: 'items-center justify-start text-left',
  cc: 'items-center justify-center text-center',
  cr: 'items-center justify-end text-right',
  bl: 'items-end justify-start text-left',
  bc: 'items-end justify-center text-center',
  br: 'items-end justify-end text-right',
};

const overlayClass = (style, strength=0.45) => {
  const s = Math.min(Math.max(strength, 0), 0.95);
  switch (style) {
    case 'light':   return `bg-white/${Math.round(s*100)}`;
    case 'vignette':return ''; // applied separately via gradient edges below
    case 'none':    return '';
    case 'dark':
    default:        return `bg-black/${Math.round(s*100)}`;
  }
};

const textBgClass = (mode, s=0.6) => {
  const v = Math.round(Math.min(Math.max(s,0),0.95)*100);
  if (mode === 'solid') return `bg-black/${v}`;
  if (mode === 'glass') return `bg-black/${Math.max(30, v-20)} backdrop-blur-sm`;
  return '';
};

const Hero = ({ value }) => {
  if (!value) return null;

  const {
    heading, sub_heading, intro, icon,
    image, mobile_image,
    position_desktop = 'bl',
    position_mobile = 'bc',
    focal_x = 50, focal_y = 50,
    focal_x_mobile = 50, focal_y_mobile = 50,
    overlay_style = 'dark',
    overlay_strength = 0.45,
    textbox_bg = 'glass',
    textbox_bg_strength = 0.6,
  } = value;

  // Inline object-position for fine control
  const objPosDesktop = `${focal_x}% ${focal_y}%`;
  const objPosMobile  = `${focal_x_mobile}% ${focal_y_mobile}%`;

  return (
    <section className="relative w-full min-h-[60vh] md:min-h-[75vh] overflow-hidden rounded-xl shadow-xl">
      {/* Background image(s) */}
      {/* Mobile */}
      <div className="absolute inset-0 md:hidden">
        <BaseImage image={mobile_image || image}
                   fit="fill"
                   className="h-full w-full"
                   priority
        />
        {/* apply object-position via a css var on a wrapper */}
        <style jsx>{`
          section :global(img), section :global(.next-image img) { object-position: ${objPosMobile}; }
        `}</style>
      </div>
      {/* Desktop */}
      <div className="absolute inset-0 hidden md:block">
        <BaseImage image={image}
                   fit="fill"
                   className="h-full w-full"
                   priority
        />
        <style jsx>{`
          section :global(img), section :global(.next-image img) { object-position: ${objPosDesktop}; }
        `}</style>
      </div>

      {/* Global overlay / scrim */}
      {overlay_style !== 'none' && (
        <div className={`absolute inset-0 ${overlayClass(overlay_style, overlay_strength)} pointer-events-none`} />
      )}
      {/* Optional subtle top/bottom gradients (vignette effect) */}
      {overlay_style === 'vignette' && (
        <>
          <div className="absolute inset-x-0 top-0 h-24 bg-gradient-to-b from-black/40 to-transparent pointer-events-none" />
          <div className="absolute inset-x-0 bottom-0 h-32 bg-gradient-to-t from-black/50 to-transparent pointer-events-none" />
        </>
      )}

      {/* Content box */}
      <div className={`relative z-10 h-full w-full flex p-4 md:p-8 lg:p-12 ${posMap[position_mobile]} md:${posMap[position_desktop]}`}>
        <div className={`max-w-3xl md:max-w-4xl rounded-2xl p-4 md:p-6 lg:p-8 shadow-lg ${textBgClass(textbox_bg, textbox_bg_strength)}`}>
          {icon && (
            <div className="mb-4">
              <Icon icon={icon} className="h-12 w-12 md:h-14 md:w-14 text-white" />
            </div>
          )}

          {heading && (
            <h1
              className="font-extrabold leading-tight mb-3"
              style={{ fontSize: 'clamp(1.8rem, 2.5vw + 1rem, 4rem)', textShadow: '0 2px 10px rgba(0,0,0,.35)' }}
            >
              {heading}
            </h1>
          )}

          {sub_heading && (
            <h2
              className="font-semibold mb-4 opacity-95"
              style={{ fontSize: 'clamp(1.1rem, 1.2vw + .7rem, 2rem)' }}
            >
              {sub_heading}
            </h2>
          )}

          {intro && (
            <div
              className="prose prose-invert max-w-none"
              style={{ fontSize: 'clamp(1rem, .6vw + .9rem, 1.25rem)' }}
              dangerouslySetInnerHTML={{ __html: intro }}
            />
          )}
        </div>
      </div>
    </section>
  );
};

Hero.propTypes = {
  value: PropTypes.object
};

export default Hero;
