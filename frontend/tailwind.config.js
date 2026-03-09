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
         COLORS
      ===================================== */
      colors: {
        primary: '#f07636',
        secondary: '#4f6fae',
        tertiary: '#2fbf9f',
        accent: '#4F46E5',
        error: '#e5484d',
        neutralLight: '#FAFAFA',
        neutralDark: '#1F2937',
        neutralMedium: '#6B7280',
        neutralBorder: '#E5E7EB',
        neutralHover: '#F9FAFB',
      },

      /* =====================================
         SPACING SYSTEM
      ===================================== */
      spacing: {
        xs: '0.25rem',
        sm: '0.5rem',
        '3': '0.75rem',
        md: '1rem',
        '5': '1.25rem',
        lg: '1.5rem',
        xl: '2rem',
        '2xl': '3rem',
        '3xl': '4rem',
        '4xl': '6rem',
        '8xl': '8rem',
      },

      /* =====================================
         Z-INDEX SCALE (FRAME TOKENS)
      ===================================== */
      zIndex: {
        sidebar: '30',
        dropdown: '40',
        overlay: '50',
        header: '60',
        mobile: '70',
      },

      /* =====================================
         FRAME DIMENSIONS
      ===================================== */
      height: {
        header: '4rem', // 64px
      },

      width: {
        sidebar: '16rem', // 256px
      },

      /* =====================================
         TYPOGRAPHY
      ===================================== */
      fontSize: {
        xs: ['0.75rem', { lineHeight: '1rem' }],
        sm: ['0.875rem', { lineHeight: '1.25rem' }],
        base: ['1rem', { lineHeight: '1.6rem' }],
        lg: ['1.125rem', { lineHeight: '1.75rem' }],
        xl: ['1.25rem', { lineHeight: '1.75rem' }],
        '1.5xl': ['1.375rem', { lineHeight: '1.75rem' }],
        '2xl': ['1.5rem', { lineHeight: '2rem' }],
        '3xl': ['1.875rem', { lineHeight: '2.25rem' }],
        '4xl': ['2.25rem', { lineHeight: '2.5rem' }],
        '5xl': ['3rem', { lineHeight: '1.1' }],
        '6xl': ['3.75rem', { lineHeight: '1.08' }],
        '7xl': ['4.5rem', { lineHeight: '1.05' }],
      },

      screens: {
        sm: '640px',
        md: '768px',
        lg: '1024px',
        xl: '1280px',
        '2xl': '1536px',
      },

      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      },

      boxShadow: {
        subtle: '0 1px 3px rgba(0,0,0,0.04)',
        card: '0 4px 6px -1px rgba(0,0,0,0.06)',
        'card-hover': '0 8px 16px -4px rgba(0,0,0,0.12)',
        lg: '0 10px 15px -3px rgba(0,0,0,0.1), 0 4px 6px -2px rgba(0,0,0,0.05)',
        xl: '0 20px 25px -5px rgba(0,0,0,0.1), 0 10px 10px -5px rgba(0,0,0,0.04)',
      },

      borderRadius: {
        md: '0.5rem',
        lg: '0.75rem',
      },

      maxWidth: {
        full: '100%',
        'content-narrow': '640px',
        'content-default': '768px',
        'content-wide': '1024px',
        'content-full': '1280px',
      },

      gap: {
        'grid-tight': '1rem',
        'grid-normal': '1.5rem',
        'grid-loose': '2rem',
      },

    },
  },

  darkMode: 'class',
  plugins: [],
};
