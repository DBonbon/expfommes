// tailwind.config.js - FIXED SPACING SYSTEM
module.exports = {
  content: [
    './pages/**/*.{js,ts,jsx,tsx}',
    './components/**/*.{js,ts,jsx,tsx}',
    './containers/**/*.{js,ts,jsx,tsx}',
    './styles/**/*.css', // <-- Add this line
  ],
  safelist: [
    // Background opacity classes for hero component
    'bg-black/10', 'bg-black/20', 'bg-black/30', 'bg-black/40', 'bg-black/50',
    'bg-black/60', 'bg-black/70', 'bg-black/75', 'bg-black/80', 'bg-black/90',
    'bg-white/10', 'bg-white/20', 'bg-white/30', 'bg-white/40', 'bg-white/50',
    'bg-white/60', 'bg-white/70', 'bg-white/75', 'bg-white/80', 'bg-white/90',
    // Explicitly define max width classes for hero text overlays (0-100%)
    'max-w-[10%]', 'max-w-[20%]', 'max-w-[30%]', 'max-w-[40%]', 'max-w-[50%]',
    'max-w-[60%]', 'max-w-[70%]', 'max-w-[80%]', 'max-w-[90%]', 'max-w-[100%]',
    'md:max-w-[10%]', 'md:max-w-[20%]', 'md:max-w-[30%]', 'md:max-w-[40%]', 'md:max-w-[50%]',
    'md:max-w-[60%]', 'md:max-w-[70%]', 'md:max-w-[80%]', 'md:max-w-[90%]', 'md:max-w-[100%]',
  ],
  theme: {
    extend: {
      colors: {
        primary: '#f07636',        // Dark red - brand, menu hover, CTA buttons
        secondary: '#af78b0',      // Light green - logo bg, links, footer bg
        tertiary: '#f89764',       // Light yellow - highlights, accents
        accent: '#f8a4f9',         // Medium green - icon hover, secondary hover
        neutralLight: '#F5F5F5',   // Light grey backgrounds
        neutralDark: '#4A4A4A',    // Dark grey text
        neutralMedium: '#9E9E9E',  // Medium grey for borders, subtle text
      },
      
      // OPTIMAL SPACING SYSTEM - Industry Standard 8px Base
      spacing: {
          // CORE SPACING SCALE - Geometric progression (powers of 2)
          'xs': '0.25rem',    // 4px - half-step for icons/small elements
          'sm': '0.5rem',     // 8px - base unit
          'md': '1rem',       // 16px - 2x base
          'lg': '1.5rem',     // 24px - 3x base
          'xl': '2rem',       // 32px - 4x base
          '2xl': '3rem',      // 48px - 6x base
          '3xl': '4rem',      // 64px - 8x base
          '4xl': '6rem',      // 96px - 12x base
        },

      // RESPONSIVE CONTAINER SYSTEM - Keep as-is (working well)
      container: {
        center: true,
        padding: {
          DEFAULT: '1rem',    
          sm: '1.5rem',       
          md: '2rem',         
          lg: '3rem',         
          xl: '4rem',         
          '2xl': '5rem',      
        },
        screens: {
          sm: '640px',
          md: '768px', 
          lg: '1024px',
          xl: '1280px',
          '2xl': '1536px',
        },
      },

      // TYPOGRAPHY SYSTEM - Keep unchanged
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

      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      },

      boxShadow: {
        lg: '0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05)',
        xl: '0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04)',
      },

      borderRadius: {
        lg: '1rem',
      },

      maxHeight: {
        'screen': '100vh',
        'component-sm': '40vh', 
        'component-md': '50vh',
        'component-lg': '65vh',
        'component-xl': '80vh',
      },
      maxWidth: {
        'full': '100%',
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
    },
  },
  darkMode: 'class',
  plugins: [],
};