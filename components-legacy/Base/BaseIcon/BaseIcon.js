// components/BaseIcon/BaseIcon.js
import React from 'react';
import PropTypes from 'prop-types';
import { parseSymbol, isComponentKey } from './iconConverter';

// —— IMPORT PACKS YOU WANT SUPPORTED ——
// (This list covers "any" react-icons pack. You can trim it later if bundle size matters.)
import * as Ai  from 'react-icons/ai';
import * as Bi  from 'react-icons/bi';
import * as Bs  from 'react-icons/bs';
import * as Cg  from 'react-icons/cg';
import * as Ci  from 'react-icons/ci';
import * as Di  from 'react-icons/di';
import * as Fc  from 'react-icons/fc';
import * as Fa  from 'react-icons/fa';
import * as Fa6 from 'react-icons/fa6';
import * as Fi  from 'react-icons/fi';
import * as Gi  from 'react-icons/gi';
import * as Go  from 'react-icons/go';
import * as Gr  from 'react-icons/gr';
import * as Hi  from 'react-icons/hi';   // Heroicons v1
import * as Hi2 from 'react-icons/hi2';  // Heroicons v2
import * as Im  from 'react-icons/im';
import * as Io  from 'react-icons/io';
import * as Io5 from 'react-icons/io5';
import * as Lia from 'react-icons/lia';
import * as Lu  from 'react-icons/lu';
import * as Md  from 'react-icons/md';
import * as Pi  from 'react-icons/pi';
import * as Ri  from 'react-icons/ri';
import * as Rx  from 'react-icons/rx';
import * as Si  from 'react-icons/si';
import * as Sl  from 'react-icons/sl';
import * as Tb  from 'react-icons/tb';
import * as Tfi from 'react-icons/tfi';
import * as Ti  from 'react-icons/ti';
import * as Vsc from 'react-icons/vsc';
import * as Wi  from 'react-icons/wi';

// ===== Registry (keys match iconConverter's lib codes) =====
const LIBS = {
  ai: Ai, bi: Bi, bs: Bs, cg: Cg, ci: Ci, di: Di, fc: Fc, fa: Fa, fa6: Fa6, fi: Fi,
  gi: Gi, go: Go, gr: Gr, hi: Hi, hi2: Hi2, im: Im, io: Io, io5: Io5, lia: Lia,
  lu: Lu, md: Md, pi: Pi, ri: Ri, rx: Rx, si: Si, sl: Sl, tb: Tb, tfi: Tfi, ti: Ti, vsc: Vsc, wi: Wi,
};

// ===== Legacy helpers (keep your old behavior working) =====

// Map requested icons to available free icons (as you had)
const mapToFreeIcons = (name) => {
  const freeMapping = {
    'wrench-screwdriver': 'wrench',
    'light-bulb': 'light-bulb',
    'users': 'users'
  };
  return freeMapping[name] || name;
};

// Normalize incoming icon names and map legacy → FA6 where needed (as you had)
const normalizeIconName = (raw) => {
  if (!raw) return "";
  let n = String(raw).trim();
  // strip common prefixes users might type (kebab only)
  n = n.replace(/^(fa6|fa|fas|far|fal|fad|fab|md|material|ai|hi2|hi)-/i, "");
  // strip style suffixes (heroicons)
  n = n.replace(/-(solid|mini)$/i, "");
  n = mapToFreeIcons(n);
  const aliases = {
    "question-circle": "circle-question",
    "exclamation-circle": "circle-exclamation",
    "info-circle": "circle-info",
    "check-circle": "circle-check",
    "times-circle": "circle-xmark",
    "balance-scale": "scale-balanced",
    "balance-scale-left": "scale-unbalanced",
    "balance-scale-right": "scale-unbalanced-flip",
    "comments-o": "comments",
  };
  return aliases[n] || n;
};

// kebab/snake -> PascalCase
const toPascal = (name) =>
  String(name || "")
    .split(/[-_]/g)
    .map(w => w ? w[0].toUpperCase() + w.slice(1).toLowerCase() : "")
    .join("");

// Build the react-icons export key, e.g. 'Fa6ScaleBalanced' from ('scale-balanced','fa6')
// IMPORTANT: react-icons **does not** use 'Icon' suffix for Heroicons here.
const buildComponentKey = (name, library) => {
  const pascal = toPascal(normalizeIconName(name));
  const prefix = ({
    fa: 'Fa',
    fa6: 'Fa6',
    hi: 'Hi',
    hi2: 'Hi2',
    hero: 'Hi2',   // alias
    md: 'Md',
    ai: 'Ai',
    tb: 'Tb',
    gi: 'Gi',
    io: 'Io',
    io5:'Io5',
    bi: 'Bi',
    bs: 'Bs',
  }[library] || 'Hi'); // default to Hi (harmless fallback)
  return `${prefix}${pascal}`;
};

const SIZE_CLASS = {
  xs: 'icon-xs',
  sm: 'icon-sm',
  md: 'icon-md',
  lg: 'icon-lg',
  xl: 'icon-xl',
};

// Try rendering by exact component symbol (PascalCase). Ignores `library` prop.
function resolveBySymbol(symbol) {
  const parsed = parseSymbol(symbol);
  if (!parsed) return null;
  const Mod = LIBS[parsed.lib];
  const Comp = Mod && typeof Mod[parsed.key] === 'function' ? Mod[parsed.key] : null;

  // Smart cross-fallbacks for common confusions:
  if (!Comp) {
    // Heroicons v1<v>v2: try the other pack
    if (parsed.lib === 'hi' || parsed.lib === 'hi2') {
      const other = parsed.lib === 'hi' ? 'hi2' : 'hi';
      const otherMod = LIBS[other];
      if (otherMod && typeof otherMod[parsed.key] === 'function') {
        return otherMod[parsed.key];
      }
    }
    // Font Awesome 5<->6
    if (parsed.lib === 'fa' || parsed.lib === 'fa6') {
      const other = parsed.lib === 'fa' ? 'fa6' : 'fa';
      const otherMod = LIBS[other];
      if (otherMod && typeof otherMod[parsed.key] === 'function') {
        return otherMod[parsed.key];
      }
    }
  }

  return Comp || null;
}

/**
 * BaseIcon
 * - Accepts:
 *   A) `name` as **PascalCase component symbol** (preferred): "TbArrowRightToArc"
 *      → library auto-detected, `library` prop ignored
 *   B) Legacy `name` **kebab** + `library`: name="outline-search" library="md"
 */
const BaseIcon = ({
  name,
  library,          // optional; used only for legacy kebab names
  size = 'md',
  className = '',
  ...rest
}) => {
  const raw = String(name || '').trim();
  const sizeClass = SIZE_CLASS[size] || SIZE_CLASS.md;
  const fallback = <span className={`${sizeClass} ${className || ''}`.trim()} aria-hidden>?</span>;

  if (!raw) {
    if (process.env.NODE_ENV !== 'production') console.warn('BaseIcon: empty name');
    return fallback;
  }

  // A) If looks like PascalCase, try component symbol path first (ignore `library`)
  if (isComponentKey(raw)) {
    const Comp = resolveBySymbol(raw);
    if (Comp) return <Comp className={`${sizeClass} ${className || ''}`.trim()} {...rest} />;
    // If symbol failed, fall through to legacy building as a safety net.
  }

  // B) Legacy path: kebab + library (or default library)
  const libKey = library || 'hi';
  const Mod = LIBS[libKey];
  const exportKey = buildComponentKey(raw, libKey);
  let Comp = Mod && typeof Mod[exportKey] === 'function' ? Mod[exportKey] : null;

  // Legacy cross-fallbacks you already had:
  if (!Comp) {
    // FA5<->FA6
    if (libKey === 'fa' || libKey === 'fa6') {
      const other = libKey === 'fa' ? 'fa6' : 'fa';
      const otherMod = LIBS[other];
      const otherKey = buildComponentKey(raw, other);
      if (otherMod && typeof otherMod[otherKey] === 'function') Comp = otherMod[otherKey];
    }
    // Heroicons v1<->v2
    if (!Comp && (libKey === 'hi' || libKey === 'hi2' || libKey === 'hero')) {
      const other = libKey === 'hi' ? 'hi2' : 'hi';
      const otherMod = LIBS[other];
      const otherKey = buildComponentKey(raw, other);
      if (otherMod && typeof otherMod[otherKey] === 'function') Comp = otherMod[otherKey];
    }
  }

  if (!Comp) {
    if (process.env.NODE_ENV !== 'production') {
      console.warn(`BaseIcon: icon not found -> name="${name}" library="${library || ''}" (exportKey="${exportKey}")`);
    }
    return fallback;
  }

  return <Comp className={`${sizeClass} ${className || ''}`.trim()} {...rest} />;
};

BaseIcon.propTypes = {
  name: PropTypes.string.isRequired,       // "TbArrowRightToArc" OR "outline-search"
  library: PropTypes.string,               // legacy only; ignored when name is PascalCase
  size: PropTypes.oneOf(['xs', 'sm', 'md', 'lg', 'xl']),
  className: PropTypes.string,
};

export default BaseIcon;
