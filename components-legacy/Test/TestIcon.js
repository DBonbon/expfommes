// components/IconTile/IconTile.js
'use client';
import PropTypes from 'prop-types';
import { BaseIcon } from './../Base';
import styles from './TestIcon.module.css';

/**
 * IconTile — test tile that reproduces Wagtail-like hover effect
 * using your existing BaseIcon + CSS module isolation.
 *
 * Props:
 * - name: base icon name (outline for Heroicons)
 * - bgName: background icon name (defaults to "name-solid" for hi/hi2)
 * - library: 'hi' | 'hi2' | 'fa' | 'fa6' | 'md' | 'ai'
 * - accent: CSS color string (optional; defaults to design token)
 * - className: extra classes
 * - title, subtitle: text
 */
export default function TestIcon({
  name = 'star',
  bgName,
  library = 'hi',
  accent, // optional override
  className = '',
  title = 'Give it a go',
  subtitle = 'Hover to align the background icon.',
}) {
  // For Heroicons, prefer "solid" background automatically
  const resolvedBgName =
    bgName || (library === 'hi' || library === 'hi2' ? `${name}-solid` : name);

  const styleVars = accent ? { '--accent': accent } : undefined;

  return (
    <div className={`${styles.tile} ${className}`} style={styleVars}>
      {/* big background filled icon */}
      <BaseIcon
        name={resolvedBgName}
        library={library}
        size="xl"                 // we'll override size in CSS to --bg-size
        className={styles.bgIcon}
        aria-hidden="true"
      />

      {/* white highlight layer */}
      <div className={styles.highlight} aria-hidden="true" />

      {/* small outlined foreground icon */}
      <BaseIcon
        name={name}
        library={library}
        size="lg"
        className={styles.fgIcon}
        aria-hidden="true"
      />

      <h3 className={styles.title}>{title}</h3>
      <p className={styles.sub}>{subtitle}</p>
    </div>
  );
}

TestIcon.propTypes = {
  name: PropTypes.string,
  bgName: PropTypes.string,
  library: PropTypes.oneOf(['fa', 'fa6', 'hi', 'hi2', 'md', 'ai']),
  accent: PropTypes.string,
  className: PropTypes.string,
  title: PropTypes.string,
  subtitle: PropTypes.string,
};
