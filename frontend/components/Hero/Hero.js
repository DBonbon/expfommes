import React from 'react';
import PropTypes from 'prop-types';
import BaseImage from '../BaseImage';
import Icon from '../Icon';

/* ---------- position maps (Tailwind literals) ---------- */
const posMobileMap = {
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

// desktop uses `!` to win over any global styles
const posDesktopMap = {
  tl: 'md:!items-start md:!justify-start md:!text-left',
  tc: 'md:!items-start md:!justify-center md:!text-center',
  tr: 'md:!items-start md:!justify-end md:!text-right',
  cl: 'md:!items-center md:!justify-start md:!text-left',
  cc: 'md:!items-center md:!justify-center md:!text-center',
  cr: 'md:!items-center md:!justify-end md:!text-right',
  bl: 'md:!items-end md:!justify-start md:!text-left',
  bc: 'md:!items-end md:!justify-center md:!text-center',
  br: 'md:!items-end md:!justify-end md:!text-right',
};

const overlayClass = (style, strength = 0.45) => {
  const s = Math.min(Math.max(strength, 0), 0.95);
  switch (style) {
    case 'light':    return `bg-white/${Math.round(s * 100)}`;
    case 'vignette': return '';
    case 'none':     return '';
    case 'dark':
    default:         return `bg-black/${Math.round(s * 100)}`;
  }
};

const textBgClass = (mode, s = 0.6) => {
  const v = Math.round(Math.min(Math.max(s, 0), 0.95) * 100);
  if (mode === 'solid') return `bg-black/${v}`;
  if (mode === 'glass') return `bg-black/${Math.max(30, v - 20)} backdrop-blur-sm`;
  return '';
};

const Hero = ({ value }) => {
  if (!value) return null;

  const {
    heading,
    subHeading,             // camelCase
    intro,
    icon,                   // { iconName?, library? }
    image,
    mobileImage,            // camelCase
    positionDesktop = 'bl', // tl|tc|tr|cl|cc|cr|bl|bc|br
    positionMobile  = 'bc',
    focalX = 50,
    focalY = 50,
    focalXMobile = 50,
    focalYMobile = 50,
    overlayStyle = 'dark',  // none|dark|light|vignette
    overlayStrength = 0.45,
    textboxBg = 'glass',    // none|solid|glass
    textboxBgStrength = 0.6,
  } = value;

  // only render icon if both fields exist & non-empty
  const showIcon =
    !!icon &&
    typeof icon === 'object' &&
    typeof icon.iconName === 'string' && icon.iconName.trim().length > 0 &&
    typeof icon.library === 'string' && icon.library.trim().length > 0;

  const objPosDesktop = `${focalX}% ${focalY}%`;
  const objPosMobile  = `${focalXMobile}% ${focalYMobile}%`;

  const wrapperClasses = [
    'relative z-10 h-full w-full flex p-4 md:p-8 lg:p-12',
    posMobileMap[positionMobile] || posMobileMap.bc,
    posDesktopMap[positionDesktop] || posDesktopMap.bl,
  ].join(' ');

  return (
    <section className="relative w-full min-h-[60vh] md:min-h-[75vh] overflow-hidden rounded-xl shadow-xl">
      {/* Mobile background */}
      <div className="absolute inset-0 md:hidden" id="hero-mobile">
        <BaseImage image={mobileImage || image} fit="fill" className="h-full w-full" priority />
        <style jsx>{`
          #hero-mobile :global(img) { object-position: ${objPosMobile}; }
        `}</style>
      </div>

      {/* Desktop background */}
      <div className="absolute inset-0 hidden md:block" id="hero-desktop">
        <BaseImage image={image} fit="fill" className="h-full w-full" priority />
        <style jsx>{`
          #hero-desktop :global(img) { object-position: ${objPosDesktop}; }
        `}</style>
      </div>

      {/* Global overlay */}
      {overlayStyle !== 'none' && (
        <div className={`absolute inset-0 ${overlayClass(overlayStyle, overlayStrength)} pointer-events-none`} />
      )}
      {overlayStyle === 'vignette' && (
        <>
          <div className="absolute inset-x-0 top-0 h-24 bg-gradient-to-b from-black/40 to-transparent pointer-events-none" />
          <div className="absolute inset-x-0 bottom-0 h-32 bg-gradient-to-t from-black/50 to-transparent pointer-events-none" />
        </>
      )}

      {/* Content */}
      <div className={wrapperClasses}>
        <div
          className={`max-w-[65%] w-fit md:max-w-3xl md:w-auto rounded-2xl p-4 md:p-6 lg:p-8 shadow-lg ${textBgClass(textboxBg, textboxBgStrength)}`}
        >
          {showIcon && (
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

          {subHeading && (
            <h2
              className="font-semibold mb-4 opacity-95"
              style={{ fontSize: 'clamp(1.1rem, 1.2vw + .7rem, 2rem)' }}
            >
              {subHeading}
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
  value: PropTypes.shape({
    heading: PropTypes.string,
    subHeading: PropTypes.string,
    intro: PropTypes.string,
    icon: PropTypes.shape({
      iconName: PropTypes.string,
      library: PropTypes.string,
    }),
    image: PropTypes.any,
    mobileImage: PropTypes.any,
    positionDesktop: PropTypes.oneOf(['tl','tc','tr','cl','cc','cr','bl','bc','br']),
    positionMobile:  PropTypes.oneOf(['tl','tc','tr','cl','cc','cr','bl','bc','br']),
    focalX: PropTypes.number,
    focalY: PropTypes.number,
    focalXMobile: PropTypes.number,
    focalYMobile: PropTypes.number,
    overlayStyle: PropTypes.oneOf(['none','dark','light','vignette']),
    overlayStrength: PropTypes.number,
    textboxBg: PropTypes.oneOf(['none','solid','glass']),
    textboxBgStrength: PropTypes.number,
  }),
};

export default Hero;
