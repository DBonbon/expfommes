'use client';
import PropTypes from "prop-types";
import { useEffect, useMemo, useRef, useState } from "react";
import { createPortal } from "react-dom";

/**
 * TestIconShadow — Wagtail-like hover tile rendered inside a Shadow DOM.
 * This completely isolates styles from your global/system CSS.
 *
 * Props:
 *  - title, subtitle: strings
 *  - iconSvg: raw SVG string (same used for mask + inline outline)
 *  - accent: CSS color string (default '#0e7c86')
 *  - className: optional (applied on host wrapper, outside shadow)
 */
export default function TestIconShadow({
  title = "Starter tile",
  subtitle = "Hover me to straighten the background icon.",
  iconSvg,
  accent = "#0e7c86",
  className = "",
}) {
  const hostRef = useRef(null);
  const shadowRef = useRef(null);
  const [shadowReady, setShadowReady] = useState(false);

  // Default icon (outline check)
  const defaultIcon = useMemo(
    () => `
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"
     fill="none" stroke="currentColor" stroke-width="2"
     stroke-linecap="round" stroke-linejoin="round">
  <path d="M5 13l4 4L19 7"/>
</svg>`.trim(),
    []
  );

  const smallIconSvg = iconSvg || defaultIcon;

  // Build a data URL for the same SVG to use as a CSS mask in ::before/::after
  const dataUrl = useMemo(() => {
    const recolored = smallIconSvg.replace(/currentColor/g, accent);
    return `url("data:image/svg+xml;utf8,${encodeSVG(recolored)}")`;
  }, [smallIconSvg, accent]);

  useEffect(() => {
    if (!hostRef.current) return;
    const sr = hostRef.current.attachShadow({ mode: "open" });
    shadowRef.current = sr;
    setShadowReady(true);
    return () => {
      // nothing special to clean up; GC will collect the shadow root
    };
  }, []);

  if (!shadowReady) {
    // host element that will receive the shadow root
    return <div ref={hostRef} className={className} />;
  }

  // Everything below is rendered INSIDE the shadow root (isolated).
  return createPortal(
    <>
      {/* Local, isolated stylesheet lives inside the shadow tree */}
      <style>{`
        /* hard reset so nothing inherits unexpectedly inside shadow */
        :host, .ti-card, .ti-card * { box-sizing: border-box; }
        :host {
          all: initial; /* ensure host doesn't inherit site styles */
          display: block;
        }

        .ti-wrap {
          /* test wrapper to give it its own background area */
          background: #0b0f14;
          padding: 24px;
          min-height: 120px;
          color: #e9f1f2;
          font: 16px/1.5 system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
        }

        .ti-card {
          --accent: ${accent};
          --icon: ${dataUrl};
          position: relative;
          isolation: isolate;
          overflow: hidden;
          border-radius: 14px;
          padding: 18px 18px 22px;
          border: 1px solid rgba(255, 255, 255, 0.12);
          background: linear-gradient(180deg, rgba(255,255,255,.02), rgba(255,255,255,0));
          color: #e9f1f2;
          transition: border-color .25s ease, background .25s ease, transform .2s ease;
          max-width: 340px;
        }

        .ti-card:hover {
          /* fallbacks if color-mix unsupported */
          border-color: ${accent};
          background: linear-gradient(180deg, rgba(255,255,255,.04), rgba(255,255,255,0));
        }

        /* foreground outlined icon */
        .ti-icon svg {
          width: 40px; height: 40px; display: block;
          color: var(--accent);
          stroke: currentColor;
          fill: none;
          stroke-width: 2.2;
        }

        .ti-title {
          margin: 10px 0 4px;
          font-weight: 600;
        }
        .ti-sub {
          margin: 0;
          opacity: .85;
          font-size: .95rem;
        }

        /* BIG background icon — two layers, masked with the same SVG */
        .ti-card::after, .ti-card::before {
          content: "";
          position: absolute;
          right: -10%;
          top: -20%;
          width: 240px; height: 240px;
          transform: rotate(-8deg) scale(1.4);
          transform-origin: 20% 20%;
          z-index: -1;
          transition: transform .45s cubic-bezier(.2,.8,.2,1), opacity .25s ease;
          -webkit-mask: var(--icon) no-repeat center / contain;
                  mask: var(--icon) no-repeat center / contain;
        }

        .ti-card::after {
          background: ${accent};
          opacity: .12;
        }
        .ti-card::before {
          background: radial-gradient(40% 40% at 65% 35%, rgba(255,255,255,.35), rgba(255,255,255,0) 70%);
          opacity: .22;
          mix-blend-mode: screen;
        }

        .ti-card:hover::after, .ti-card:hover::before {
          transform: rotate(0deg) scale(1.4);
          opacity: .16;
        }
      `}</style>

      <div className="ti-wrap">
        <div className="ti-card" role="group" aria-label="Test icon tile">
          <div className="ti-icon" aria-hidden="true"
               dangerouslySetInnerHTML={{ __html: smallIconSvg }} />
          <h3 className="ti-title">{title}</h3>
          <p className="ti-sub">{subtitle}</p>
        </div>
      </div>
    </>,
    shadowRef.current
  );
}

TestIconShadow.propTypes = {
  title: PropTypes.string,
  subtitle: PropTypes.string,
  iconSvg: PropTypes.string,
  accent: PropTypes.string,
  className: PropTypes.string,
};

function encodeSVG(svg) {
  return svg
    .replace(/\n+/g, "")
    .replace(/>\s+</g, "><")
    .replace(/"/g, "'")
    .replace(/</g, "%3C")
    .replace(/>/g, "%3E")
    .replace(/#/g, "%23")
    .replace(/\(/g, "%28")
    .replace(/\)/g, "%29")
    .replace(/\s+/g, " ");
}
