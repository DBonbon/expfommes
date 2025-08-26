module.exports = {
  content: [
    './pages/**/*.{js,ts,jsx,tsx}',
    './components/**/*.{js,ts,jsx,tsx}',
    './containers/**/*.{js,ts,jsx,tsx}',
  ],
  safelist: [
    // Background opacity classes for hero component
    'bg-black/10', 'bg-black/20', 'bg-black/30', 'bg-black/40', 'bg-black/50',
    'bg-black/60', 'bg-black/70', 'bg-black/75', 'bg-black/80', 'bg-black/90',
    'bg-white/10', 'bg-white/20', 'bg-white/30', 'bg-white/40', 'bg-white/50',
    'bg-white/60', 'bg-white/70', 'bg-white/75', 'bg-white/80', 'bg-white/90',
  ],
  theme: {
    extend: {
      colors: {
        primary: '#4B0613',        // Dark red - brand, menu hover, CTA buttons
        secondary: '#CBFFC5',      // Light green - logo bg, links, footer bg
        accent: '#9DED94',         // Medium green - icon hover, secondary hover
        neutralLight: '#F5F5F5',   // Light grey backgrounds
        neutralDark: '#4A4A4A',    // Dark grey text
        neutralMedium: '#9E9E9E',  // Medium grey for borders, subtle text
      },
      container: {
        center: true,
        padding: {
          DEFAULT: '1rem',
          sm: '2rem',
          md: '3rem',
          lg: '4rem',
          xl: '5rem',
          '2xl': '6rem',
        },
      },
      spacing: {
        'section-top-bottom': '3rem',
        'datablock-top-bottom': '2rem',
        'subheader-top-bottom': '1rem',
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      },
      fontSize: {
        xs: ['0.75rem', { lineHeight: '1rem' }],
        sm: ['0.875rem', { lineHeight: '1.25rem' }],
        base: ['1rem', { lineHeight: '1.5rem' }],
        lg: ['1.125rem', { lineHeight: '1.75rem' }],
        xl: ['1.25rem', { lineHeight: '1.75rem' }],
        '2xl': ['1.5rem', { lineHeight: '2rem' }],
        '3xl': ['1.875rem', { lineHeight: '2.25rem' }],
        '4xl': ['2.25rem', { lineHeight: '2.5rem' }],
        '5xl': ['3rem', { lineHeight: '1' }],
        '6xl': ['3.75rem', { lineHeight: '1' }],
        '7xl': ['4.5rem', { lineHeight: '1' }],
      },
      screens: {
        sm: '640px',
        md: '768px',
        lg: '1024px',
        xl: '1280px',
        '2xl': '1536px',
      },
      boxShadow: {
        lg: '0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05)',
        xl: '0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04)',
      },
      borderRadius: {
        lg: '1rem',
      },
      objectFit: {
        'cover': 'cover',
        'contain': 'contain',
      },
      objectPosition: {
        'center': 'center',
        'top': 'top',
        'bottom': 'bottom',
        'left': 'left',
        'right': 'right',
      },
      maxHeight: {
        'screen': '100vh',
      },
      maxWidth: {
        'full': '100%',
      },
    },
  },
  darkMode: 'class',
  plugins: [],
};