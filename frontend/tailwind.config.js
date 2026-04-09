// tailwind.config.js
module.exports = {
  content: [
    './pages/**/*.{js,ts,jsx,tsx}',
    './components/**/*.{js,ts,jsx,tsx}',
    './containers/**/*.{js,ts,jsx,tsx}',
    './styles/**/*.css',
  ],

  safelist: [
    'bg-black/10','bg-black/20','bg-black/30','bg-black/40','bg-black/50',
    'bg-black/60','bg-black/70','bg-black/75','bg-black/80','bg-black/90',
    'bg-white/10','bg-white/20','bg-white/30','bg-white/40','bg-white/50',
    'bg-white/60','bg-white/70','bg-white/75','bg-white/80','bg-white/90',

    'max-w-[10%]','max-w-[20%]','max-w-[30%]','max-w-[40%]','max-w-[50%]',
    'max-w-[60%]','max-w-[70%]','max-w-[80%]','max-w-[90%]','max-w-[100%]',
    'md:max-w-[10%]','md:max-w-[20%]','md:max-w-[30%]','md:max-w-[40%]','md:max-w-[50%]',
    'md:max-w-[60%]','md:max-w-[70%]','md:max-w-[80%]','md:max-w-[90%]','md:max-w-[100%]',
  ],

  theme: {
    extend: {

      /* =====================================
         BRAND COLORS
         Usage: primary actions, links, accents
      ===================================== */
      colors: {
        primary:   '#f07636',   // brand orange — CTAs, active states
        secondary: '#4f6fae',   // brand blue — secondary actions
        tertiary:  '#2fbf9f',   // brand teal — highlights, tags
        accent:    '#4F46E5',   // indigo — focus rings, special links
        error:     '#e5484d',   // error states

        /* =====================================
           NEUTRAL SCALE — 12 steps
           Use these for ALL grey/text/bg/border needs.
           Never use hardcoded hex for neutrals.

           0   → pure white (page bg, card bg)
           50  → off-white (body bg)
           100 → very light grey (alt section bg, hover bg light)
           200 → light grey (hover bg strong, subtle dividers)
           300 → border grey (borders, dividers)
           400 → mid-light grey (disabled borders, placeholder outlines)
           500 → mid grey (placeholder text, icons rest)
           600 → medium grey (secondary text, captions)
           700 → dark grey (nav text rest, supporting text)
           800 → near-black (primary text, headings)
           900 → very dark (high contrast headings)
           950 → pure black (max contrast, hover on dark text)
        ===================================== */
        neutral: {
          0:   '#FFFFFF',
          50:  '#FAFAFA',
          100: '#F5F5F5',
          200: '#EBEBEB',
          300: '#E5E7EB',
          400: '#D1D5DB',
          500: '#9CA3AF',
          600: '#6B7280',
          700: '#4B5563',
          800: '#1F2937',
          900: '#111827',
          950: '#000000',
        },
      },


      /* =====================================
         SPACING SYSTEM
         xs=4px  sm=8px  3=12px  md=16px
         lg=24px xl=32px 2xl=48px 3xl=64px
      ===================================== */
      spacing: {
        xs:  '0.25rem',   //  4px
        sm:  '0.5rem',    //  8px
        '3': '0.75rem',   // 12px
        md:  '1rem',      // 16px
        '5': '1.25rem',   // 20px
        lg:  '1.5rem',    // 24px
        xl:  '2rem',      // 32px
        '2xl': '3rem',    // 48px
        '3xl': '4rem',    // 64px
        '4xl': '6rem',    // 96px
        '8xl': '8rem',    // 128px
      },


      /* =====================================
         TYPOGRAPHY — Font sizes with paired line heights
      ===================================== */
      fontSize: {
        xs:     ['0.75rem',  { lineHeight: '1rem' }],
        sm:     ['0.875rem', { lineHeight: '1.25rem' }],
        base:   ['1rem',     { lineHeight: '1.625rem' }],
        lg:     ['1.125rem', { lineHeight: '1.75rem' }],
        xl:     ['1.25rem',  { lineHeight: '1.75rem' }],
        '1.5xl':['1.375rem', { lineHeight: '1.75rem' }],
        '2xl':  ['1.5rem',   { lineHeight: '2rem' }],
        '3xl':  ['1.875rem', { lineHeight: '2.25rem' }],
        '4xl':  ['2.25rem',  { lineHeight: '2.5rem' }],
        '5xl':  ['3rem',     { lineHeight: '1.1' }],
        '6xl':  ['3.75rem',  { lineHeight: '1.08' }],
        '7xl':  ['4.5rem',   { lineHeight: '1.05' }],
      },

      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      },

      /* =====================================
         LINE HEIGHT — explicit tokens
         ui      → buttons, nav, badges (tight)
         heading → section/block titles
         snug    → subheadings
         normal  → default flow
         relaxed → body text
         loose   → lead, intro text
      ===================================== */
      lineHeight: {
        ui:      '1.2',
        heading: '1.3',
        snug:    '1.4',
        normal:  '1.5',
        relaxed: '1.65',
        loose:   '1.8',
      },

      /* =====================================
         LETTER SPACING — explicit tokens
         tighter → large display titles
         tight   → section titles
         normal  → body, UI
         wide    → labels, caps
         wider   → status badges, uppercase
      ===================================== */
      letterSpacing: {
        tighter: '-0.03em',
        tight:   '-0.02em',
        normal:  '0em',
        wide:    '0.02em',
        wider:   '0.05em',
      },


      /* =====================================
         BORDER RADIUS — complete scale
         sm  → tags, badges, tight UI elements
         md  → buttons, inputs (Vercel default)
         lg  → dropdowns, tooltips
         xl  → cards, panels
         2xl → large cards, modals
      ===================================== */
      borderRadius: {
        sm:  '0.25rem',   //  4px
        md:  '0.375rem',  //  6px
        lg:  '0.5rem',    //  8px
        xl:  '0.75rem',   // 12px
        '2xl': '1rem',    // 16px
      },


      /* =====================================
         SHADOWS
      ===================================== */
      boxShadow: {
        subtle:     '0 1px 3px rgba(0,0,0,0.04)',
        card:       '0 4px 6px -1px rgba(0,0,0,0.06)',
        'card-hover': '0 8px 16px -4px rgba(0,0,0,0.12)',
        lg:         '0 10px 15px -3px rgba(0,0,0,0.1), 0 4px 6px -2px rgba(0,0,0,0.05)',
        xl:         '0 20px 25px -5px rgba(0,0,0,0.1), 0 10px 10px -5px rgba(0,0,0,0.04)',
      },


      /* =====================================
         Z-INDEX
      ===================================== */
      zIndex: {
        sidebar:  '30',
        dropdown: '40',
        overlay:  '50',
        header:   '60',
        mobile:   '70',
      },


      /* =====================================
         FRAME DIMENSIONS
      ===================================== */
      height: {
        header: '4rem',     // 64px
      },

      width: {
        sidebar:           '16rem',    // 256px — expanded sidebar
        'sidebar-collapsed': '3.5rem', // 56px  — collapsed sidebar (icons only)
      },


      /* =====================================
         BREAKPOINTS
      ===================================== */
      screens: {
        sm:  '640px',
        md:  '768px',
        lg:  '1024px',
        xl:  '1280px',
        '2xl': '1536px',
      },


      /* =====================================
         MAX WIDTHS — content containers
      ===================================== */
      maxWidth: {
        full:             '100%',
        'content-narrow': '640px',
        'content-default':'768px',
        'content-wide':   '1024px',
        'content-full':   '1280px',
      },


      /* =====================================
         GRID GAPS
      ===================================== */
      gap: {
        'grid-tight':  '1rem',
        'grid-normal': '1.5rem',
        'grid-loose':  '2rem',
      },

    },
  },

  darkMode: 'class',
  plugins: [],
};