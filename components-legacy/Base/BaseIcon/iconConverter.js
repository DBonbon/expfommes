// components/BaseIcon/iconConverter.js

// Longer prefixes first so "Fa6" matches before "Fa", "Hi2" before "Hi", "Io5" before "Io", etc.
export const PREFIXES = [
  "Fa6", "Hi2", "Io5", "Vsc", "Tfi",
  "Fa", "Hi", "Md", "Ai", "Tb", "Gi", "Io", "Bi", "Bs", "Cg", "Ci", "Di",
  "Fc", "Fi", "Go", "Gr", "Im", "Lia", "Lu", "Pi", "Ri", "Rx", "Si", "Sl", "Ti", "Wi"
];

export const prefixToLib = {
  Fa:  "fa",
  Fa6: "fa6",
  Hi:  "hi",
  Hi2: "hi2",
  Md:  "md",
  Ai:  "ai",
  Tb:  "tb",
  Gi:  "gi",
  Io:  "io",
  Io5: "io5",
  Bi:  "bi",
  Bs:  "bs",
  Cg:  "cg",
  Ci:  "ci",
  Di:  "di",
  Fc:  "fc",
  Fi:  "fi",
  Go:  "go",
  Gr:  "gr",
  Im:  "im",
  Lia: "lia",
  Lu:  "lu",
  Pi:  "pi",
  Ri:  "ri",
  Rx:  "rx",
  Si:  "si",
  Sl:  "sl",
  Tfi: "tfi",
  Ti:  "ti",
  Vsc: "vsc",
  Wi:  "wi",
};

export const isComponentKey = (s) => /^[A-Z][A-Za-z0-9]*$/.test(String(s || ""));

/**
 * Parse a react-icons component symbol like "TbArrowRightToArc"
 * -> { lib: 'tb', key: 'TbArrowRightToArc' }
 * Returns null if it doesn't look like a valid symbol/prefix.
 */
export function parseSymbol(symbol) {
  const raw = String(symbol || "").trim();
  if (!isComponentKey(raw)) return null;
  const prefix = PREFIXES.find((p) => raw.startsWith(p));
  if (!prefix) return null;
  return { lib: prefixToLib[prefix], key: raw };
}
